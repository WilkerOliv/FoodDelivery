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


COLUNAS = {
    'access_token_encrypted': 'Token de acesso cifrado',
    'account_id': 'Conta vinculada',
    'action': 'Ação registrada na auditoria',
    'active': 'Indica se o cadastro está ativo',
    'actor_id': 'Responsável pela ação',
    'address': 'Endereço da loja',
    'address_complement': 'Complemento do endereço',
    'address_line': 'Logradouro e número',
    'amount_cents': 'Valor em centavos',
    'appointment_duration_minutes': 'Duração do atendimento em minutos',
    'approved': 'Aprovação da loja pela administração',
    'attempts': 'Quantidade de tentativas',
    'automatic_cancellation_notice_minutes': 'Antecedência da regra de cancelamento automático, em minutos',
    'body': 'Conteúdo da mensagem',
    'booking_notice_minutes': 'Antecedência mínima para agendar, em minutos',
    'booking_step_minutes': 'Intervalo entre inícios na grade, em minutos',
    'bucket_key': 'Chave do grupo de tentativas',
    'cancellation_request_note': 'Justificativa do pedido de cancelamento',
    'cancellation_request_status': 'Andamento da solicitação de cancelamento',
    'cancellation_requested_at': 'Momento da solicitação de cancelamento',
    'catalog_item_id': 'Item do catálogo vinculado',
    'category': 'Categoria do cadastro',
    'channel': 'Canal de verificação',
    'checkout_url': 'Endereço da página de pagamento',
    'checksum': 'Soma de verificação da migração',
    'city': 'Município',
    'cnpj': 'Cadastro nacional da pessoa jurídica',
    'code_hash': 'Hash para conferir o código',
    'configured': 'Indica se a remuneração foi definida',
    'consumed_at': 'Momento de utilização do código',
    'courier_fee_cents': 'Remuneração da tarefa em centavos',
    'courier_id': 'Entregador vinculado',
    'courier_latitude': 'Latitude informada pelo entregador',
    'courier_longitude': 'Longitude informada pelo entregador',
    'cover_image_url': 'Endereço da capa da loja',
    'cpf': 'Cadastro de pessoa física',
    'created_at': 'Momento da criação',
    'credential_version': 'Versão da credencial da conta',
    'currency': 'Moeda do pedido',
    'customer_id': 'Cliente responsável',
    'customer_note': 'Observação do cliente',
    'decided_at': 'Momento da decisão',
    'decided_by': 'Responsável pela decisão',
    'decision_note': 'Justificativa da decisão',
    'delivery_address': 'Destino da entrega no pedido',
    'delivery_enabled': 'Disponibilidade de entrega',
    'delivery_fee_cents': 'Taxa de entrega cobrada do cliente em centavos',
    'delivery_id': 'Entrega que originou o crédito',
    'delivery_task_id': 'Tarefa de entrega associada',
    'description': 'Descrição do registro',
    'destination_cpf': 'CPF de destino do repasse',
    'email': 'E-mail da conta',
    'emoji': 'Símbolo exibido na categoria',
    'enabled': 'Indica se o recurso está habilitado',
    'encrypted_phone': 'Telefone cifrado',
    'encrypted_secret': 'Segredo do segundo fator cifrado',
    'encrypted_state': 'Estado cifrado da conversa',
    'encrypted_text': 'Texto cifrado da resposta',
    'encrypted_value': 'Valor cifrado da configuração',
    'ends_at': 'Fim do intervalo',
    'execution_time': 'Duração da migração',
    'expires_at': 'Fim da validade',
    'external_reference': 'Referência externa do repasse',
    'failed_attempts': 'Quantidade de tentativas sem êxito',
    'file_name': 'Nome do arquivo da capa',
    'fulfillment_type': 'Modalidade de atendimento do pedido',
    'granted_roles': 'Perfis concedidos à conta',
    'hours_exceptions_json': 'Exceções à rotina de horários por data',
    'id': 'Identificador do registro',
    'in_person_enabled': 'Disponibilidade de atendimento presencial',
    'installed_by': 'Usuário do banco que aplicou a migração',
    'installed_on': 'Momento da aplicação da migração',
    'installed_rank': 'Ordem de aplicação pelo Flyway',
    'is_default': 'Indica o endereço padrão',
    'kind': 'Tipo de aviso',
    'label': 'Apelido do endereço',
    'last_counter': 'Último contador TOTP aceito',
    'last_refund_attempt_at': 'Última tentativa de estorno',
    'latitude': 'Latitude do ponto da loja',
    'lease_id': 'Identificador da reserva de processamento da resposta',
    'location_updated_at': 'Última atualização da posição',
    'locked_until': 'Fim do bloqueio temporário',
    'longitude': 'Longitude do ponto da loja',
    'marketplace_fee_bps': 'Comissão em pontos-base, cem pontos equivalem a 1%',
    'message': 'Texto da mensagem',
    'message_id': 'Identificador da mensagem do canal',
    'mp_user_id': 'Conta vinculada no Mercado Pago',
    'name': 'Nome registrado',
    'neighborhood': 'Bairro',
    'next_allowed_at': 'Próximo instante permitido',
    'next_attempt_at': 'Próxima tentativa programada',
    'oauth_code_verifier_encrypted': 'Verificador cifrado do fluxo OAuth',
    'oauth_state_expires_at': 'Validade do estado de autorização',
    'oauth_state_hash': 'Hash do estado da autorização OAuth',
    'operating_hours_changed_at': 'Última mudança da rotina de funcionamento',
    'operating_hours_enabled': 'Ativação da rotina semanal',
    'operating_hours_notice': 'Aviso sobre o funcionamento',
    'operating_hours_override': 'Estado de funcionamento definido manualmente',
    'operator_application_status': 'Andamento da solicitação de perfil profissional',
    'order_id': 'Pedido associado',
    'owner_id': 'Titular da loja',
    'paid_at': 'Momento do pagamento registrado',
    'password_change_required': 'Indica exigência de troca de senha',
    'password_hash': 'Hash usado para conferir a senha',
    'pay_after_service': 'Permissão para pagar depois do serviço',
    'payment_id': 'Pagamento associado',
    'phone': 'Telefone',
    'phone_hash': 'Hash de busca do telefone',
    'phone_verified': 'Indica verificação do telefone',
    'pickup_enabled': 'Disponibilidade de retirada na loja',
    'postal_code': 'Código de endereçamento postal',
    'price_cents': 'Preço do item em centavos',
    'professional_id': 'Profissional vinculado à agenda',
    'provider_preference_id': 'Preferência de pagamento no provedor',
    'provider_reference': 'Referência da transação no provedor',
    'provider_status': 'Estado informado pelo provedor',
    'purpose': 'Finalidade do código',
    'quantity': 'Unidades do item',
    'read_at': 'Momento da leitura do aviso',
    'recovery_hashes': 'Hashes dos códigos de recuperação',
    'refresh_token_encrypted': 'Token de renovação cifrado',
    'refund_attempts': 'Tentativas de estorno',
    'refund_idempotency_key': 'Chave reutilizada ao repetir o mesmo estorno',
    'refund_last_error': 'Último erro registrado no estorno',
    'refund_provider_reference': 'Identificador externo do estorno',
    'request_key': 'Chave que identifica a repetição de um pedido de repasse',
    'request_type': 'Tipo da solicitação',
    'requested_operator_role': 'Perfil profissional pretendido',
    'requested_role': 'Perfil solicitado',
    'reservation_id': 'Reserva associada',
    'result': 'Resultado da conferência',
    'review_note': 'Observação da análise',
    'reviewed_at': 'Momento da análise',
    'reviewed_by': 'Responsável pela análise',
    'role': 'Perfil principal da conta',
    'script': 'Arquivo da migração',
    'sender_id': 'Autor da mensagem',
    'service_item': 'Indica item de serviço',
    'service_name': 'Nome do serviço reservado',
    'setting_key': 'Nome da configuração privada',
    'slot_key': 'Recurso ocupado na agenda',
    'slug': 'Identificador textual da categoria',
    'starts_at': 'Início do intervalo',
    'state': 'Unidade da Federação',
    'status': 'Estado atual do registro',
    'stock': 'Unidades disponíveis no catálogo',
    'store_id': 'Loja associada',
    'subject': 'Assunto do chamado',
    'subtotal_cents': 'Soma dos itens antes da taxa em centavos',
    'success': 'Resultado da aplicação da migração',
    'summary': 'Resumo da operação',
    'suspended_roles': 'Perfis suspensos na conta',
    'target_id': 'Identificador do objeto de destino',
    'target_type': 'Tipo do objeto de destino',
    'ticket_id': 'Chamado associado',
    'timezone': 'Fuso horário do estabelecimento',
    'title': 'Título do aviso',
    'token_expires_at': 'Validade do token de acesso',
    'total_cents': 'Total do pedido em centavos, com a taxa aplicável',
    'type': 'Tipo de migração',
    'unit_price_cents': 'Preço unitário preservado na compra, em centavos',
    'updated_at': 'Momento da última alteração',
    'version': 'Versão do registro para detectar edições concorrentes',
    'weekly_hours_json': 'Rotina semanal de horários',
    'window_id': 'Janela de contagem das tentativas',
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
    presentes = {c['name'] for t in tables for c in t['columns']}
    if presentes != set(COLUNAS):
        raise ValueError(f'Revisar o dicionário de colunas: {sorted(presentes ^ set(COLUNAS))}')
    if set(FINALIDADES) != {t['name'].split('.')[-1] for t in tables}:
        raise ValueError('Revisar o dicionário de tabelas')
    indices = sum(len(t.get('indexes', [])) for t in tables)
    total = sum(len(t['columns']) for t in tables)
    result = ['# Catálogo PostgreSQL', '', f'[EXECUTADO] {len(tables)} tabelas, {total} colunas e {indices} índices, incluindo o histórico do Flyway. Extração por tbls após aplicar as migrações em banco descartável.', '',
              '[INFERIDO] A finalidade das tabelas e a leitura de cada campo são comentários editoriais. O traço na coluna de valor padrão indica que a extração não informou uma expressão de preenchimento.', '']
    edges = set()
    for table in tables:
        name = table['name']
        edges.update(relacoes(table))
        result += [f'## {name}', '', '[INFERIDO] '+FINALIDADES[name.split('.')[-1]], '', '| Coluna | Tipo | Aceita nulo | Valor padrão | Como ler |', '|---|---|---|---|---|']
        for col in table['columns']:
            meaning = COLUNAS[col['name']]
            if name == 'public.flyway_schema_history' and col['name'] == 'version':
                meaning = 'Versão da migração'
            default = '—' if col.get('default') is None else f"`{col['default']}`".replace('|', '\\|')
            result.append(f"| `{col['name']}` | `{col['type']}` | {'sim' if col.get('nullable') else 'não'} | {default} | {meaning} |")
        result += ['', 'Restrições do banco', '']
        for rule in sorted(table.get('constraints', []), key=lambda x: x['name']):
            rule_text = rule.get('def', '').replace('|', '\\|').replace('\n', ' ')
            result.append(f"- `{rule['name']}` — {rule_text}")
        if table.get('indexes'):
            result += ['', 'Índices', '']
            for index in sorted(table['indexes'], key=lambda item: item['name']):
                result.append('- `' + index['def'].replace('\n', ' ') + '`')
        result.append('')
    result += ['## Relações por chave estrangeira', '', '[EXECUTADO] O nome em cada ligação identifica a coluna da tabela filha. O círculo indica vínculo opcional, a barra indica um e a ponta ramificada indica vários. A cardinalidade vem da nulabilidade e da unicidade no catálogo.', '', '```mermaid', 'erDiagram']
    result.extend(sorted(edges))
    return '\n'.join(result + ['```', ''])


if __name__ == '__main__':
    data, output = map(Path, sys.argv[1:])
    from formato import gravar
    gravar(output/'Catalogo_PostgreSQL.md', render(json.loads(data.read_text())))
