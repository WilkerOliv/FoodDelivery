---
status: atual
verificado_em: '2026-12-14'
commit: b61ac77ff4bca28f418053954d824e8b6863e70a
fontes: ["Backend/src/main/resources/db", "Backend/src/main/java/br/com/fooddelivery/"]
---

# Modelo de dados

[EXECUTADO] O [catálogo PostgreSQL](Catalogo_PostgreSQL.md) foi extraído com tbls de um banco descartável após a aplicação das migrações pelo Flyway. Para cada campo, leia o tipo, a possibilidade de ficar vazio, o valor padrão e o significado no sistema. Cada tabela mostra as restrições e os índices. As contagens incluem o controle de migrações do Flyway. Consulte também as [migrações por variante](Inventario_Interfaces_e_Dados.md#migrações-por-variante).

## Regras de negócio e integridade

- E-mail de conta é único; a busca de identidade não diferencia maiúsculas de minúsculas.
- CPF é validado e armazenado em coluna única, separado do UUID da conta; é obrigatório para cadastro de clientes e perfis profissionais, mas opcional para `ADMIN`. CPF permanece reservado mesmo quando a conta ou um perfil é suspenso; o cadastro nunca cria uma nova identidade para outro tipo de acesso.
- Perfis de cliente, vendedor e entregador pertencem à mesma conta. A solicitação de perfil é revisada pelo administrador; cada decisão aprovada adiciona o perfil à conta sem criar outro usuário.
- A liberação de uma cidade e o cadastro de cada loja são solicitações independentes com histórico de revisão administrativa.
- O administrador também pode cadastrar cidades diretamente em **Definições > Cidades**; cidade suspensa continua registrada e pode ser reativada.
- O CNPJ da loja é opcional. Quando informado, deve ser válido e único; o vendedor não o troca depois de vinculado. O administrador pode corrigir ou remover o documento em **Lojas > Editar dados da loja**, com evento de auditoria. Lojas adicionais passam pela aprovação individual.
- Valores monetários são inteiros em centavos (BRL), sem aritmética de ponto flutuante.
- Cada loja configura sua própria **taxa fixa de entrega**, cobrada somente em pedidos de delivery. Ela é copiada para o pedido no checkout; uma edição futura do perfil da loja não altera pedidos existentes. O valor permitido atualmente vai de R$ 0,00 a R$ 1.000,00.
- [LIDO AdminController.java:297] A [administração](../Backend/src/main/java/br/com/fooddelivery/admin/AdminController.java#L297) configura a comissão por loja. A loja armazena a taxa em [pontos-base](../Backend/src/main/java/br/com/fooddelivery/catalog/Store.java#L82), entre 0% e 50%. A comissão e a taxa de entrega são conceitos separados.
- Pedidos guardam snapshots de subtotal, taxa, total e linhas; reservas guardam snapshot do valor do serviço.
- Reservas de serviços só podem ser pagas diretamente à loja após o atendimento quando cidade e UF persistidas do cliente correspondem às da loja. Fora da cidade, o backend exige pagamento antecipado, ainda que a configuração do serviço aceite pagamento posterior.
- Pagamento pertence exclusivamente a um pedido ou a uma reserva; uma constraint impede ambos (ou nenhum) e há no máximo um pagamento por alvo.
- O funcionamento semanal e as exceções da loja ficam em `operating_hours_enabled`, `weekly_hours_json` e `hours_exceptions_json` (migração V19); o fuso é o IANA configurado na própria loja. A regra semanal começa desativada para manter lojas legadas compatíveis. Observações de exceções são privadas e removidas da resposta pública.
- Uma reserva ocupa o intervalo completo definido pela duração congelada do serviço. [LIDO ReservationController.java:85] A API verifica vagas sob bloqueio da loja. Sem escolha explícita, tenta o primeiro profissional ativo que esteja livre e em expediente. Só usa o recurso da loja na [ausência de profissionais ativos](../Backend/src/main/java/br/com/fooddelivery/reservations/ReservationController.java#L85-L97). A chave `slot_key` não nula e a constraint única também protegem horários idênticos; slots cancelados/expirados são liberados transacionalmente.
- Notificações são associadas a `account_id`; endpoints autenticados consultam apenas a conta da sessão.
- Solicitações de vendedores e entregadores ficam pendentes até a aprovação administrativa; a conta continua ativa como cliente e `operator_application_status` registra o resultado.
- Solicitações novas de perfil e cidade são serializadas por bloqueio da conta durante a verificação e gravação, reduzindo duplicatas concorrentes da mesma pessoa. Dados de uma loja não podem ser editados enquanto a solicitação estiver pendente.
- Uma loja só é considerada disponível quando está ativa e aprovada e sua conta proprietária está ativa com o perfil de vendedor liberado. Suspender a conta ou o perfil de vendedor também desativa e retira a aprovação das lojas; reativar a conta não republica automaticamente as lojas.
- Cada requisição autenticada valida assinatura, emissor e validade do JWT e consulta se a conta do titular continua ativa; a suspensão administrativa revoga imediatamente o acesso do token existente.
- A atribuição de entregador é feita por atualização condicional atômica: só uma requisição consegue atribuir uma tarefa ofertada e ainda sem entregador.
- Mutações do pedido usam bloqueio da linha do pedido. Ofertar entrega é idempotente; cancelamento permitido cancela também a tarefa. Depois de coletar, o cancelamento comum é recusado e exige atendimento. A conclusão pelo entregador conclui o pedido; o vendedor não pode concluir um delivery antecipadamente. Endereço e observação deixam de compor a resposta das tarefas encerradas.
- Alterações do livro de endereços bloqueiam a conta antes de escolher o endereço padrão, serializando mudanças concorrentes dessa pessoa.
- Alterar telefone ou corrigir o e-mail administrativamente invalida códigos de verificação e recuperação pendentes. Um código emitido para o contato anterior não comprova o novo contato.
- Estados de pedido, reserva, pagamento e entrega têm transições controladas no domínio. Pagamentos não confirmam pedidos cancelados sem iniciar o fluxo de estorno.
- Estoque é reservado ao criar pedido; é liberado quando o checkout expira e reposto quando a loja rejeita/cancela o pedido. Itens de serviço não usam estoque.
- O cliente pode cancelar pedido ou reserva antes da aprovação do pagamento; a ação falha/encerra o checkout, libera estoque/horário e avisa a loja. Depois do pagamento, o cliente pode solicitar cancelamento e a loja aceita ou recusa. Aceitar pedido pago repõe estoque e inicia estorno integral; aceitar reserva libera o intervalo e inicia estorno se houve pagamento online. O estado de estorno só é concluído após confirmação do provedor.
- Cada loja pode guardar latitude/longitude opcionais. Valores precisam ser informados em par e estar dentro dos limites geográficos. O link de mapa é calculado na interface; não há publicação automática no Google Business Profile.
- Colunas `version` dão suporte a controle otimista de concorrência em catálogo, pedido, pagamento, reserva e entrega.
- Chaves estrangeiras protegem relações com clientes, lojas, serviços, pagamentos e tarefas.
- Webhooks do Mercado Pago validam assinatura; a rota é publicamente acessível para permitir chamadas do provedor, mas requisições sem assinatura válida não podem atualizar pagamentos.

## Evoluções das migrações V7 a V23

- **V7:** `customer_addresses`.
- **V8:** `delivery_tasks` ganha latitude, longitude e data da localização do entregador.
- **V9:** `accounts` ganha `cpf`, `granted_roles`, `suspended_roles`, `requested_operator_role` e `password_change_required`; `stores` ganha `city` e `state`. Há scripts equivalentes para PostgreSQL e H2, mantendo a mesma versão e os checksums já aplicados no PostgreSQL.
- **V10:** `accounts.credential_version` invalida tokens quando a senha muda.
- **V11:** `customer_note` em pedidos e reservas e a tabela `operation_messages`.
- **V12:** `support_tickets` e `support_ticket_messages`, com vínculo à conta proprietária, estado e autoria de cada mensagem.
- **V13:** coluna única `stores.cnpj`, tabelas `platform_requests` e `service_cities`, com índices por conta/data e estado/data para análise e histórico.
- **V14:** `accounts.phone_verified` e tabela `recovery_codes`. O código em texto puro nunca é persistido; a expiração é de 10 minutos, a contagem de tentativas é limitada e o consumo é registrado.
- **V15:** `catalog_items.pay_after_service` e `reservations.pay_after_service`. A escolha do vendedor é copiada à reserva; pagamento após serviço só é permitido em itens de serviço e reservas assim são confirmadas sem criar um pagamento online.
- **V16:** tabela `store_categories` para seções adicionais criadas pela administração. Categorias padrão continuam no código e não são modificáveis por esta tabela. Seções personalizadas têm slug único e só podem ser removidas quando não houver loja usando a categoria.
- **V17:** profissionais vinculados às lojas e exclusão lógica de itens do catálogo.
- **V18:** `account_notifications.target_type` e `target_id`, destino interno controlado por enum para tornar alguns avisos clicáveis sem armazenar URLs arbitrárias.
- **V19:** rotina semanal, fuso/ativação e exceções de funcionamento por loja.
- **V20:** duração dos serviços, `ends_at` de reserva/slot e chave não nula de recurso para bloquear intervalos concorrentes inclusive quando não há profissional escolhido.
- **V21:** estado, data e motivo da solicitação de cancelamento pelo cliente em pedido e reserva.
- **V22:** latitude e longitude opcionais da loja.
- **V23:** tabela `admin_audit_events`, com ator opcional (preservando o evento se a conta for removida), ação, alvo e resumo seguro. O endpoint de leitura fica restrito ao administrador. A cobertura atual inclui mutações administrativas instrumentadas, mas não é uma trilha completa/imodificável de conformidade.

Contas de operador pendentes continuam ativas como cliente até a aprovação; o acesso profissional só é concedido pelo administrador.

## Estornos

Cancelamento/recusa pela loja de pedido ou reserva já pago gera pedido de estorno integral. A chave de idempotência persistida é reutilizada em tentativas após falha ambígua; tentativas e referência do provedor são registradas em `payments`. Confirmações assíncronas chegam por webhook. Casos que excedem as tentativas ou exigem intervenção entram em `REFUND_REVIEW` para acompanhamento administrativo. O estado do pagamento fica separado do estado do pedido/reserva.

## Limites conhecidos

- A agenda bloqueia o intervalo completo do serviço e impede sobreposição por profissional/recurso. A disponibilidade semanal individual e as exceções por profissional estão modeladas; a grade consulta horários livres. Não há capacidade maior que um por recurso.
- `order_lines.catalog_item_id` e `reservations.catalog_item_id` preservam o identificador do item como snapshot, conforme as restrições de cada tabela no catálogo gerado.
- O estorno automático precisa de homologação com credenciais reais/de teste do Mercado Pago. Em Marketplace Split 1:1, saldo insuficiente na conta do vendedor pode exigir ação manual no provedor.
- Há conciliação de estados de pagamentos; isso não equivale a conciliação contábil de liquidação. Chargebacks e transferência Pix iniciada pela plataforma não estão implementados. Cancelamentos pós-pagamento iniciados pelo cliente seguem solicitação com decisão da loja.
- Capas são gravadas em armazenamento de arquivos configurável; o banco mantém a referência publicada e as submissões de moderação.

## Moderação de capas — V24

`store_cover_submissions` referencia a loja e guarda arquivo aleatório único, status, motivo, data de criação, data/administrador da decisão e versão otimista. Estados: PENDING, APPROVED, REJECTED, SUPERSEDED. Índices por loja/data e status/data atendem cota e fila. Aprovação troca `stores.cover_image_url` dentro da mesma transação de auditoria/notificação. Arquivos são persistidos separadamente e precisam acompanhar o backup do banco. Rejeitados/substituídos ficam privados; não há purga automática de histórico.

## Modalidades da loja — V25

Três booleanos persistidos (`delivery_enabled`, `pickup_enabled`, `in_person_enabled`) definem entrega, retirada e agendamento presencial. Ao menos um precisa estar ativo (CHECK). O padrão true mantém compatibilidade com lojas existentes. Coordenadas continuam em V22 e podem ser removidas sem remover a loja. [Fluxo e regras](Mapa_e_atendimento_das_lojas.md).

## Expediente e reservas — V26

O JSON semanal aceita listas de até seis turnos por dia e lê objetos legados. `reservations` acrescenta `operating_hours_override`, `operating_hours_notice` e `operating_hours_changed_at`, com índice para futuras reservas ativas. A exceção permite manter o compromisso após alteração de expediente; não é parâmetro aceito na criação pelo cliente. Prévia, locks, avisos e cancelamento são descritos em [Funcionamento e reservas](Funcionamento_e_reservas.md).

## Financeiro, configuração e agenda — V27 a V31

- **V27:** `courier_compensation` define tarifa; `delivery_tasks.courier_fee_cents` congela a remuneração. `courier_earnings` exige entrega única; `courier_payouts` registra solicitação idempotente por entregador, decisão, referência externa única e versão otimista. Não executa transferência bancária.
- **V28:** `payment_reconciliations` registra comparação de estado com o provedor, ator e resultado; não é um livro contábil de liquidação.
- **V29:** `private_settings` guarda valores cifrados; `administrator_mfa` guarda segredo cifrado, códigos de recuperação com hash, contador e bloqueio. A chave de criptografia fica fora do banco.
- **V30:** profissionais possuem rotina semanal e exceções. A loja configura antecedência, passo da grade e política de cancelamento automático.
- **V31:** vínculo de WhatsApp por identificador protegido e versão de credencial, estado de conversa cifrado, eventos deduplicados por mensagem e fila de respostas. Sua persistência não comprova entrega pela Meta.

As migrações anteriores continuam necessárias para criar e atualizar bancos. Não são arquivos obsoletos a excluir.

## Limites compartilhados e totais

[LIDO V32__shared_rate_limits.sql:1] A variante PostgreSQL acrescenta a persistência das janelas de limite. [Migração](../Backend/src/main/resources/db/migration-postgres/V32__shared_rate_limits.sql#L1).

[LIDO V33__order_totals_and_domains.sql:1] A V33 acrescenta verificações dos domínios e dos totais. O ensaio compara estados do banco às enumerações e tenta gravar valores inválidos. [PostgreSQL](../Backend/src/main/resources/db/migration-postgres/V33__order_totals_and_domains.sql#L1) · [Teste](../Backend/src/test/java/br/com/fooddelivery/DatabaseDomainsIT.java#L17).

## Como ler as colunas que afetam dinheiro e agenda

| Coluna | Por que é importante | Onde conferir |
|---|---|---|
| `customer_orders.delivery_fee_cents` | Taxa em centavos copiada na criação do pedido. Na retirada o valor é zero. | [LIDO OrderService.java:28](../Backend/src/main/java/br/com/fooddelivery/orders/OrderService.java#L28) |
| `order_lines.unit_price_cents` | Conserva o preço unitário usado na compra, mesmo depois de uma mudança de catálogo. | [LIDO OrderService.java:29](../Backend/src/main/java/br/com/fooddelivery/orders/OrderService.java#L29) |
| `payments.refund_idempotency_key` | Identifica a mesma solicitação de estorno nas retentativas ao provedor. | [LIDO MercadoPagoRefundService.java:65](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoRefundService.java#L65) |
| `delivery_tasks.courier_fee_cents` | Remuneração fixada na tarefa. Uma tarefa legada sem valor válido não gera crédito retroativo. | [LIDO CourierFinanceService.java:33](../Backend/src/main/java/br/com/fooddelivery/finance/CourierFinanceService.java#L33) |
| `reservation_slots.slot_key` | Identifica o recurso cujo intervalo o agendamento ocupa. A duração participa da busca por sobreposição. | [LIDO ReservationSlot.java:6](../Backend/src/main/java/br/com/fooddelivery/reservations/ReservationSlot.java#L6) |
