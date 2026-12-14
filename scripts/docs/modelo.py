"""Transforma o catálogo do tbls em documentação estável, sem a URL da conexão."""
import json
import re
import sys
from pathlib import Path


# Vocabulário escrito para a pessoa que opera a plataforma. Os nomes são confrontados com o banco.
FINALIDADES = {
    'accounts':'Identidade e perfis de acesso da pessoa.',
    'account_notifications':'Avisos destinados a uma conta.',
    'admin_audit_events':'Histórico das ações administrativas instrumentadas.',
    'administrator_mfa':'Segundo fator e recuperação do acesso administrativo.',
    'authentication_rate_windows':'Contadores compartilhados para limites por janela de tempo.',
    'catalog_items':'Produtos e serviços oferecidos pela loja.',
    'courier_compensation':'Valor configurado para remunerar uma entrega.',
    'courier_earnings':'Créditos gerados por entregas concluídas.',
    'courier_payouts':'Solicitações, decisões e comprovantes de repasse.',
    'customer_addresses':'Endereços salvos pelo cliente.',
    'customer_orders':'Pedido com valores e modalidade fixados na compra.',
    'delivery_tasks':'Oferta, responsável e andamento da entrega.',
    'flyway_schema_history':'Controle das migrações aplicadas pelo Flyway.',
    'marketplace_payment_accounts':'Vínculo da loja com a conta de recebimento.',
    'operation_messages':'Conversa entre participantes de uma operação.',
    'order_lines':'Itens e preços preservados no pedido.',
    'payment_reconciliations':'Resultado da conferência financeira com o provedor.',
    'payments':'Valor, estado e identificadores financeiros de pedido ou reserva.',
    'platform_requests':'Solicitações sujeitas a decisão administrativa.',
    'private_settings':'Configurações privadas da plataforma.',
    'recovery_codes':'Desafios de verificação com validade e limites de tentativas.',
    'reservation_slots':'Ocupação dos recursos da agenda.',
    'reservations':'Serviço, intervalo e andamento do atendimento reservado.',
    'service_cities':'Municípios cadastrados para a cobertura do catálogo.',
    'store_categories':'Categorias comerciais cadastradas pela administração.',
    'store_cover_submissions':'Imagens submetidas e decisão de moderação.',
    'store_professionals':'Profissionais que podem receber agendamentos.',
    'stores':'Estabelecimento, titular, publicação e regras de atendimento.',
    'support_ticket_messages':'Mensagens que compõem um chamado.',
    'support_tickets':'Chamado, solicitante e estado do atendimento.',
    'whatsapp_bindings':'Vínculo de uma identidade do WhatsApp a uma conta.',
    'whatsapp_events':'Eventos recebidos para processamento e deduplicação.',
    'whatsapp_replies':'Fila de respostas ao canal.',
    'whatsapp_sessions':'Estado persistido da conversa comercial.',
}


def relacoes(table):
    name = table['name'].split('.')[-1]
    columns = {c['name']:c for c in table['columns']}
    definitions = [c.get('def','') for c in table.get('constraints',[])]
    unicas = {tuple(v.split(', ')) for d in definitions for v in
              re.findall(r'(?:PRIMARY KEY|UNIQUE) \(([^)]+)\)',d)}
    # Restrições de unicidade também podem estar em índices, inclusive parciais:
    # a unicidade parcial não é uma garantia para todas as linhas.
    for idx in table.get('indexes',[]):
        expression=idx.get('def','')
        if 'CREATE UNIQUE INDEX' in expression and ' WHERE ' not in expression:
            matched=re.search(r'\(([\w, ]+)\)\s*$',expression)
            if matched:
                unicas.add(tuple(matched[1].split(', ')))
    for definition in definitions:
        fk = re.search(r'FOREIGN KEY \(([^)]+)\) REFERENCES ([\w.]+)\(',definition)
        if not fk:
            continue
        fields = tuple(fk[1].split(', '))
        parent = fk[2].split('.')[-1]
        parent_end = '|o' if any(columns[c].get('nullable') for c in fields) else '||'
        child_end = 'o|' if any(set(u)<=set(fields) for u in unicas) else 'o{'
        yield f'    {parent} {parent_end}--{child_end} {name} : "{fk[1]}"'


def render(schema):
    tables = sorted(schema['tables'], key=lambda t: t['name'])
    result = ['# Catálogo PostgreSQL', '', f'[EXECUTADO] {len(tables)} tabelas, incluindo o histórico do Flyway. Extração por tbls após aplicar as migrações em banco descartável.', '']
    edges = set()
    for table in tables:
        name = table['name']
        edges.update(relacoes(table))
        result += [f'## {name}', '', '[LIDO] '+FINALIDADES[name.split('.')[-1]], '', '| Coluna | Tipo | Aceita nulo |', '|---|---|---|']
        for col in table['columns']:
            result.append(f"| `{col['name']}` | `{col['type']}` | {'sim' if col.get('nullable') else 'não'} |")
        result += ['', 'Restrições do banco', '']
        for rule in sorted(table.get('constraints', []), key=lambda x: x['name']):
            rule_text = rule.get('def', '').replace('|', '\\|').replace('\n', ' ')
            result.append(f"- `{rule['name']}` — {rule_text}")
        result.append('')
    result += ['## Relações por chave estrangeira', '', '[EXECUTADO] O nome em cada ligação identifica a coluna da tabela filha. O círculo indica vínculo opcional, a barra indica um e a ponta ramificada indica vários. A cardinalidade vem da nulabilidade e da unicidade no catálogo.', '', '```mermaid', 'erDiagram']
    result.extend(sorted(edges))
    return '\n'.join(result + ['```', ''])


if __name__ == '__main__':
    data, output = map(Path, sys.argv[1:])
    from formato import gravar
    gravar(output/'Catalogo_PostgreSQL.md', render(json.loads(data.read_text())))
