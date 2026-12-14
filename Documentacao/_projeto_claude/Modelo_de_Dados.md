---
status: atual
verificado_em: '2026-12-14'
commit: b61ac77ff4bca28f418053954d824e8b6863e70a
fontes: ["scripts/docs/claude.py", "Documentacao/Modelo_de_Dados.md", "Documentacao/Catalogo_PostgreSQL.md"]
---

# Modelo de dados

[EXECUTADO] O [catálogo PostgreSQL](../Catalogo_PostgreSQL.md) foi extraído com tbls de um banco descartável após a aplicação das migrações pelo Flyway. Para cada campo, leia o tipo, a possibilidade de ficar vazio, o valor padrão e o significado no sistema. Cada tabela mostra as restrições e os índices. As contagens incluem o controle de migrações do Flyway. Consulte também as [migrações por variante](../Inventario_Interfaces_e_Dados.md#migrações-por-variante).

## Regras de negócio e integridade

- E-mail de conta é único; a busca de identidade não diferencia maiúsculas de minúsculas.
- CPF é validado e armazenado em coluna única, separado do UUID da conta; é obrigatório para cadastro de clientes e perfis profissionais, mas opcional para `ADMIN`. CPF permanece reservado mesmo quando a conta ou um perfil é suspenso; o cadastro nunca cria uma nova identidade para outro tipo de acesso.
- Perfis de cliente, vendedor e entregador pertencem à mesma conta. A solicitação de perfil é revisada pelo administrador; cada decisão aprovada adiciona o perfil à conta sem criar outro usuário.
- A liberação de uma cidade e o cadastro de cada loja são solicitações independentes com histórico de revisão administrativa.
- O administrador também pode cadastrar cidades diretamente em **Definições > Cidades**; cidade suspensa continua registrada e pode ser reativada.
- O CNPJ da loja é opcional. Quando informado, deve ser válido e único; o vendedor não o troca depois de vinculado. O administrador pode corrigir ou remover o documento em **Lojas > Editar dados da loja**, com evento de auditoria. Lojas adicionais passam pela aprovação individual.
- Valores monetários são inteiros em centavos (BRL), sem aritmética de ponto flutuante.
- Cada loja configura sua própria **taxa fixa de entrega**, cobrada somente em pedidos de delivery. Ela é copiada para o pedido no checkout; uma edição futura do perfil da loja não altera pedidos existentes. O valor permitido atualmente vai de R$ 0,00 a R$ 1.000,00.
- [LIDO AdminController.java:297] A [administração](../../Backend/src/main/java/br/com/fooddelivery/admin/AdminController.java#L297) configura a comissão por loja. A loja armazena a taxa em [pontos-base](../../Backend/src/main/java/br/com/fooddelivery/catalog/Store.java#L82), entre 0% e 50%. A comissão e a taxa de entrega são conceitos separados.
- Pedidos guardam snapshots de subtotal, taxa, total e linhas; reservas guardam snapshot do valor do serviço.
- Reservas de serviços só podem ser pagas diretamente à loja após o atendimento quando cidade e UF persistidas do cliente correspondem às da loja. Fora da cidade, o backend exige pagamento antecipado, ainda que a configuração do serviço aceite pagamento posterior.
- Pagamento pertence exclusivamente a um pedido ou a uma reserva; uma constraint impede ambos (ou nenhum) e há no máximo um pagamento por alvo.
- O funcionamento semanal e as exceções da loja ficam em `operating_hours_enabled`, `weekly_hours_json` e `hours_exceptions_json` (migração V19); o fuso é o IANA configurado na própria loja. A regra semanal começa desativada para manter lojas legadas compatíveis. Observações de exceções são privadas e removidas da resposta pública.
- Uma reserva ocupa o intervalo completo definido pela duração congelada do serviço. [LIDO ReservationController.java:85] A API verifica vagas sob bloqueio da loja. Sem escolha explícita, tenta o primeiro profissional ativo que esteja livre e em expediente. Só usa o recurso da loja na [ausência de profissionais ativos](../../Backend/src/main/java/br/com/fooddelivery/reservations/ReservationController.java#L85-L97). A chave `slot_key` não nula e a constraint única também protegem horários idênticos; slots cancelados/expirados são liberados transacionalmente.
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

Três booleanos persistidos (`delivery_enabled`, `pickup_enabled`, `in_person_enabled`) definem entrega, retirada e agendamento presencial. Ao menos um precisa estar ativo (CHECK). O padrão true mantém compatibilidade com lojas existentes. Coordenadas continuam em V22 e podem ser removidas sem remover a loja. [Fluxo e regras](../Mapa_e_atendimento_das_lojas.md).

## Expediente e reservas — V26

O JSON semanal aceita listas de até seis turnos por dia e lê objetos legados. `reservations` acrescenta `operating_hours_override`, `operating_hours_notice` e `operating_hours_changed_at`, com índice para futuras reservas ativas. A exceção permite manter o compromisso após alteração de expediente; não é parâmetro aceito na criação pelo cliente. Prévia, locks, avisos e cancelamento são descritos em [Funcionamento e reservas](../Funcionamento_e_reservas.md).

## Financeiro, configuração e agenda — V27 a V31

- **V27:** `courier_compensation` define tarifa; `delivery_tasks.courier_fee_cents` congela a remuneração. `courier_earnings` exige entrega única; `courier_payouts` registra solicitação idempotente por entregador, decisão, referência externa única e versão otimista. Não executa transferência bancária.
- **V28:** `payment_reconciliations` registra comparação de estado com o provedor, ator e resultado; não é um livro contábil de liquidação.
- **V29:** `private_settings` guarda valores cifrados; `administrator_mfa` guarda segredo cifrado, códigos de recuperação com hash, contador e bloqueio. A chave de criptografia fica fora do banco.
- **V30:** profissionais possuem rotina semanal e exceções. A loja configura antecedência, passo da grade e política de cancelamento automático.
- **V31:** vínculo de WhatsApp por identificador protegido e versão de credencial, estado de conversa cifrado, eventos deduplicados por mensagem e fila de respostas. Sua persistência não comprova entrega pela Meta.

As migrações anteriores continuam necessárias para criar e atualizar bancos. Não são arquivos obsoletos a excluir.

## Limites compartilhados e totais

[LIDO V32__shared_rate_limits.sql:1] A variante PostgreSQL acrescenta a persistência das janelas de limite. [Migração](../../Backend/src/main/resources/db/migration-postgres/V32__shared_rate_limits.sql#L1).

[LIDO V33__order_totals_and_domains.sql:1] A V33 acrescenta verificações dos domínios e dos totais. O ensaio compara estados do banco às enumerações e tenta gravar valores inválidos. [PostgreSQL](../../Backend/src/main/resources/db/migration-postgres/V33__order_totals_and_domains.sql#L1) · [Teste](../../Backend/src/test/java/br/com/fooddelivery/DatabaseDomainsIT.java#L17).

## Como ler as colunas que afetam dinheiro e agenda

| Coluna | Por que é importante | Onde conferir |
|---|---|---|
| `customer_orders.delivery_fee_cents` | Taxa em centavos copiada na criação do pedido. Na retirada o valor é zero. | [LIDO OrderService.java:28](../../Backend/src/main/java/br/com/fooddelivery/orders/OrderService.java#L28) |
| `order_lines.unit_price_cents` | Conserva o preço unitário usado na compra, mesmo depois de uma mudança de catálogo. | [LIDO OrderService.java:29](../../Backend/src/main/java/br/com/fooddelivery/orders/OrderService.java#L29) |
| `payments.refund_idempotency_key` | Identifica a mesma solicitação de estorno nas retentativas ao provedor. | [LIDO MercadoPagoRefundService.java:65](../../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoRefundService.java#L65) |
| `delivery_tasks.courier_fee_cents` | Remuneração fixada na tarefa. Uma tarefa legada sem valor válido não gera crédito retroativo. | [LIDO CourierFinanceService.java:33](../../Backend/src/main/java/br/com/fooddelivery/finance/CourierFinanceService.java#L33) |
| `reservation_slots.slot_key` | Identifica o recurso cujo intervalo o agendamento ocupa. A duração participa da busca por sobreposição. | [LIDO ReservationSlot.java:6](../../Backend/src/main/java/br/com/fooddelivery/reservations/ReservationSlot.java#L6) |

# Catálogo PostgreSQL

[EXECUTADO] 34 tabelas, 318 colunas e 92 índices, incluindo o histórico do Flyway. Extração por tbls após aplicar as migrações em banco descartável.

[INFERIDO] A finalidade das tabelas e a leitura de cada campo são comentários editoriais. O traço na coluna de valor padrão indica que a extração não informou uma expressão de preenchimento.

## public.account_notifications

[INFERIDO] Avisos destinados a uma conta.

| Coluna | Tipo | Aceita nulo | Valor padrão | Como ler |
|---|---|---|---|---|
| `id` | `uuid` | não | — | Identificador do registro |
| `account_id` | `uuid` | não | — | Conta vinculada |
| `title` | `varchar(120)` | não | — | Título do aviso |
| `message` | `varchar(500)` | não | — | Texto da mensagem |
| `kind` | `varchar(16)` | não | — | Tipo de aviso |
| `created_at` | `timestamp with time zone` | não | — | Momento da criação |
| `read_at` | `timestamp with time zone` | sim | — | Momento da leitura do aviso |
| `target_type` | `varchar(30)` | sim | — | Tipo do objeto de destino |
| `target_id` | `uuid` | sim | — | Identificador do objeto de destino |

Restrições do banco

- `account_notifications_account_id_fkey` — FOREIGN KEY (account_id) REFERENCES accounts(id) ON DELETE CASCADE
- `account_notifications_pkey` — PRIMARY KEY (id)

Índices

- `CREATE UNIQUE INDEX account_notifications_pkey ON public.account_notifications USING btree (id)`
- `CREATE INDEX idx_notifications_account_created ON public.account_notifications USING btree (account_id, created_at DESC)`
- `CREATE INDEX idx_notifications_target ON public.account_notifications USING btree (target_type, target_id)`

## public.accounts

[INFERIDO] Identidade e perfis de acesso da pessoa.

| Coluna | Tipo | Aceita nulo | Valor padrão | Como ler |
|---|---|---|---|---|
| `id` | `uuid` | não | — | Identificador do registro |
| `email` | `varchar(254)` | não | — | E-mail da conta |
| `name` | `varchar(120)` | não | — | Nome registrado |
| `password_hash` | `varchar(100)` | não | — | Hash usado para conferir a senha |
| `phone` | `varchar(30)` | sim | — | Telefone |
| `address_line` | `varchar(250)` | sim | — | Logradouro e número |
| `role` | `varchar(20)` | não | — | Perfil principal da conta |
| `active` | `boolean` | não | — | Indica se o cadastro está ativo |
| `created_at` | `timestamp with time zone` | não | — | Momento da criação |
| `address_complement` | `varchar(120)` | sim | — | Complemento do endereço |
| `neighborhood` | `varchar(120)` | sim | — | Bairro |
| `city` | `varchar(100)` | sim | — | Município |
| `state` | `varchar(2)` | sim | — | Unidade da Federação |
| `postal_code` | `varchar(9)` | sim | — | Código de endereçamento postal |
| `operator_application_status` | `varchar(16)` | sim | — | Andamento da solicitação de perfil profissional |
| `cpf` | `varchar(11)` | sim | — | Cadastro de pessoa física |
| `granted_roles` | `varchar(80)` | não | `'CUSTOMER'::character varying` | Perfis concedidos à conta |
| `suspended_roles` | `varchar(80)` | não | `''::character varying` | Perfis suspensos na conta |
| `requested_operator_role` | `varchar(20)` | sim | — | Perfil profissional pretendido |
| `password_change_required` | `boolean` | não | `false` | Indica exigência de troca de senha |
| `credential_version` | `integer` | não | `0` | Versão da credencial da conta |
| `phone_verified` | `boolean` | não | `false` | Indica verificação do telefone |

Restrições do banco

- `accounts_email_key` — UNIQUE (email)
- `accounts_pkey` — PRIMARY KEY (id)
- `ck_accounts_role` — CHECK (((role)::text = ANY ((ARRAY['CUSTOMER'::character varying, 'MERCHANT'::character varying, 'COURIER'::character varying, 'ADMIN'::character varying])::text[]))) NOT VALID
- `ck_operator_application_status` — CHECK (((operator_application_status IS NULL) OR ((operator_application_status)::text = ANY ((ARRAY['PENDING'::character varying, 'APPROVED'::character varying, 'REJECTED'::character varying])::text[]))))
- `ck_requested_operator_role` — CHECK (((requested_operator_role IS NULL) OR ((requested_operator_role)::text = ANY ((ARRAY['MERCHANT'::character varying, 'COURIER'::character varying])::text[]))))

Índices

- `CREATE UNIQUE INDEX accounts_email_key ON public.accounts USING btree (email)`
- `CREATE UNIQUE INDEX accounts_pkey ON public.accounts USING btree (id)`
- `CREATE INDEX idx_accounts_operator_applications ON public.accounts USING btree (operator_application_status, created_at)`
- `CREATE UNIQUE INDEX uk_accounts_cpf ON public.accounts USING btree (cpf) WHERE (cpf IS NOT NULL)`

## public.admin_audit_events

[INFERIDO] Histórico das ações administrativas instrumentadas.

| Coluna | Tipo | Aceita nulo | Valor padrão | Como ler |
|---|---|---|---|---|
| `id` | `uuid` | não | — | Identificador do registro |
| `actor_id` | `uuid` | sim | — | Responsável pela ação |
| `action` | `varchar(80)` | não | — | Ação registrada na auditoria |
| `target_type` | `varchar(40)` | não | — | Tipo do objeto de destino |
| `target_id` | `varchar(80)` | sim | — | Identificador do objeto de destino |
| `summary` | `varchar(300)` | não | — | Resumo da operação |
| `created_at` | `timestamp with time zone` | não | `CURRENT_TIMESTAMP` | Momento da criação |

Restrições do banco

- `admin_audit_events_actor_id_fkey` — FOREIGN KEY (actor_id) REFERENCES accounts(id) ON DELETE SET NULL
- `admin_audit_events_pkey` — PRIMARY KEY (id)

Índices

- `CREATE UNIQUE INDEX admin_audit_events_pkey ON public.admin_audit_events USING btree (id)`
- `CREATE INDEX idx_admin_audit_created ON public.admin_audit_events USING btree (created_at DESC)`
- `CREATE INDEX idx_admin_audit_target ON public.admin_audit_events USING btree (target_type, target_id, created_at DESC)`

## public.administrator_mfa

[INFERIDO] Segundo fator e recuperação do acesso administrativo.

| Coluna | Tipo | Aceita nulo | Valor padrão | Como ler |
|---|---|---|---|---|
| `account_id` | `uuid` | não | — | Conta vinculada |
| `encrypted_secret` | `text` | não | — | Segredo do segundo fator cifrado |
| `enabled` | `boolean` | não | `false` | Indica se o recurso está habilitado |
| `last_counter` | `bigint` | não | `'-1'::integer` | Último contador TOTP aceito |
| `recovery_hashes` | `text` | não | `'[]'::text` | Hashes dos códigos de recuperação |
| `failed_attempts` | `integer` | não | `0` | Quantidade de tentativas sem êxito |
| `locked_until` | `timestamp with time zone` | sim | — | Fim do bloqueio temporário |
| `updated_at` | `timestamp with time zone` | não | — | Momento da última alteração |

Restrições do banco

- `administrator_mfa_account_id_fkey` — FOREIGN KEY (account_id) REFERENCES accounts(id)
- `administrator_mfa_pkey` — PRIMARY KEY (account_id)

Índices

- `CREATE UNIQUE INDEX administrator_mfa_pkey ON public.administrator_mfa USING btree (account_id)`

## public.authentication_rate_windows

[INFERIDO] Contadores compartilhados para limites por janela de tempo.

| Coluna | Tipo | Aceita nulo | Valor padrão | Como ler |
|---|---|---|---|---|
| `bucket_key` | `character(64)` | não | — | Chave do grupo de tentativas |
| `window_id` | `uuid` | não | `gen_random_uuid()` | Janela de contagem das tentativas |
| `expires_at` | `timestamp with time zone` | não | — | Fim da validade |
| `attempts` | `integer` | não | — | Quantidade de tentativas |

Restrições do banco

- `authentication_rate_windows_attempts_check` — CHECK ((attempts >= 0))
- `authentication_rate_windows_pkey` — PRIMARY KEY (bucket_key)

Índices

- `CREATE UNIQUE INDEX authentication_rate_windows_pkey ON public.authentication_rate_windows USING btree (bucket_key)`
- `CREATE INDEX idx_authentication_rate_expiry ON public.authentication_rate_windows USING btree (expires_at)`

## public.catalog_items

[INFERIDO] Produtos e serviços oferecidos pela loja.

| Coluna | Tipo | Aceita nulo | Valor padrão | Como ler |
|---|---|---|---|---|
| `id` | `uuid` | não | — | Identificador do registro |
| `store_id` | `uuid` | não | — | Loja associada |
| `name` | `varchar(140)` | não | — | Nome registrado |
| `description` | `varchar(1000)` | sim | — | Descrição do registro |
| `price_cents` | `bigint` | não | — | Preço do item em centavos |
| `stock` | `integer` | não | — | Unidades disponíveis no catálogo |
| `active` | `boolean` | não | — | Indica se o cadastro está ativo |
| `service_item` | `boolean` | não | — | Indica item de serviço |
| `created_at` | `timestamp with time zone` | não | — | Momento da criação |
| `version` | `bigint` | não | `0` | Versão do registro para detectar edições concorrentes |
| `pay_after_service` | `boolean` | não | `false` | Permissão para pagar depois do serviço |
| `appointment_duration_minutes` | `integer` | não | `30` | Duração do atendimento em minutos |

Restrições do banco

- `catalog_items_pkey` — PRIMARY KEY (id)
- `catalog_items_price_cents_check` — CHECK ((price_cents >= 0))
- `catalog_items_stock_check` — CHECK ((stock >= 0))
- `catalog_items_store_id_fkey` — FOREIGN KEY (store_id) REFERENCES stores(id)
- `ck_catalog_service_duration` — CHECK (((appointment_duration_minutes >= 5) AND (appointment_duration_minutes <= 480)))

Índices

- `CREATE UNIQUE INDEX catalog_items_pkey ON public.catalog_items USING btree (id)`
- `CREATE INDEX idx_catalog_items_store ON public.catalog_items USING btree (store_id)`

## public.courier_compensation

[INFERIDO] Valor configurado para remunerar uma entrega.

| Coluna | Tipo | Aceita nulo | Valor padrão | Como ler |
|---|---|---|---|---|
| `id` | `integer` | não | — | Identificador do registro |
| `configured` | `boolean` | não | `false` | Indica se a remuneração foi definida |
| `amount_cents` | `bigint` | não | `0` | Valor em centavos |
| `updated_at` | `timestamp with time zone` | não | — | Momento da última alteração |

Restrições do banco

- `courier_compensation_amount_cents_check` — CHECK ((amount_cents >= 0))
- `courier_compensation_id_check` — CHECK ((id = 1))
- `courier_compensation_pkey` — PRIMARY KEY (id)

Índices

- `CREATE UNIQUE INDEX courier_compensation_pkey ON public.courier_compensation USING btree (id)`

## public.courier_earnings

[INFERIDO] Créditos gerados por entregas concluídas.

| Coluna | Tipo | Aceita nulo | Valor padrão | Como ler |
|---|---|---|---|---|
| `id` | `uuid` | não | — | Identificador do registro |
| `delivery_id` | `uuid` | não | — | Entrega que originou o crédito |
| `courier_id` | `uuid` | não | — | Entregador vinculado |
| `amount_cents` | `bigint` | não | — | Valor em centavos |
| `created_at` | `timestamp with time zone` | não | — | Momento da criação |

Restrições do banco

- `courier_earnings_amount_cents_check` — CHECK ((amount_cents > 0))
- `courier_earnings_courier_id_fkey` — FOREIGN KEY (courier_id) REFERENCES accounts(id)
- `courier_earnings_delivery_id_fkey` — FOREIGN KEY (delivery_id) REFERENCES delivery_tasks(id)
- `courier_earnings_delivery_id_key` — UNIQUE (delivery_id)
- `courier_earnings_pkey` — PRIMARY KEY (id)

Índices

- `CREATE UNIQUE INDEX courier_earnings_delivery_id_key ON public.courier_earnings USING btree (delivery_id)`
- `CREATE UNIQUE INDEX courier_earnings_pkey ON public.courier_earnings USING btree (id)`
- `CREATE INDEX idx_courier_earnings_account ON public.courier_earnings USING btree (courier_id, created_at)`

## public.courier_payouts

[INFERIDO] Solicitações, decisões e comprovantes de repasse.

| Coluna | Tipo | Aceita nulo | Valor padrão | Como ler |
|---|---|---|---|---|
| `id` | `uuid` | não | — | Identificador do registro |
| `courier_id` | `uuid` | não | — | Entregador vinculado |
| `amount_cents` | `bigint` | não | — | Valor em centavos |
| `destination_cpf` | `varchar(11)` | não | — | CPF de destino do repasse |
| `status` | `varchar(20)` | não | — | Estado atual do registro |
| `request_key` | `uuid` | não | — | Chave que identifica a repetição de um pedido de repasse |
| `created_at` | `timestamp with time zone` | não | — | Momento da criação |
| `decided_at` | `timestamp with time zone` | sim | — | Momento da decisão |
| `paid_at` | `timestamp with time zone` | sim | — | Momento do pagamento registrado |
| `decided_by` | `uuid` | sim | — | Responsável pela decisão |
| `external_reference` | `varchar(120)` | sim | — | Referência externa do repasse |
| `decision_note` | `varchar(300)` | sim | — | Justificativa da decisão |
| `version` | `bigint` | não | `0` | Versão do registro para detectar edições concorrentes |

Restrições do banco

- `ck_courier_payout_status` — CHECK (((status)::text = ANY ((ARRAY['REQUESTED'::character varying, 'APPROVED'::character varying, 'PAID'::character varying, 'REJECTED'::character varying, 'CANCELLED'::character varying])::text[])))
- `courier_payouts_amount_cents_check` — CHECK ((amount_cents > 0))
- `courier_payouts_courier_id_fkey` — FOREIGN KEY (courier_id) REFERENCES accounts(id)
- `courier_payouts_decided_by_fkey` — FOREIGN KEY (decided_by) REFERENCES accounts(id)
- `courier_payouts_external_reference_key` — UNIQUE (external_reference)
- `courier_payouts_pkey` — PRIMARY KEY (id)
- `uk_courier_payout_key` — UNIQUE (courier_id, request_key)

Índices

- `CREATE UNIQUE INDEX courier_payouts_external_reference_key ON public.courier_payouts USING btree (external_reference)`
- `CREATE UNIQUE INDEX courier_payouts_pkey ON public.courier_payouts USING btree (id)`
- `CREATE INDEX idx_courier_payout_account ON public.courier_payouts USING btree (courier_id, created_at)`
- `CREATE UNIQUE INDEX uk_courier_payout_key ON public.courier_payouts USING btree (courier_id, request_key)`

## public.customer_addresses

[INFERIDO] Endereços salvos pelo cliente.

| Coluna | Tipo | Aceita nulo | Valor padrão | Como ler |
|---|---|---|---|---|
| `id` | `uuid` | não | — | Identificador do registro |
| `account_id` | `uuid` | não | — | Conta vinculada |
| `label` | `varchar(40)` | não | — | Apelido do endereço |
| `address_line` | `varchar(250)` | não | — | Logradouro e número |
| `address_complement` | `varchar(120)` | sim | — | Complemento do endereço |
| `neighborhood` | `varchar(120)` | não | — | Bairro |
| `city` | `varchar(100)` | não | — | Município |
| `state` | `varchar(2)` | não | — | Unidade da Federação |
| `postal_code` | `varchar(9)` | não | — | Código de endereçamento postal |
| `is_default` | `boolean` | não | `false` | Indica o endereço padrão |

Restrições do banco

- `customer_addresses_account_id_fkey` — FOREIGN KEY (account_id) REFERENCES accounts(id) ON DELETE CASCADE
- `customer_addresses_pkey` — PRIMARY KEY (id)

Índices

- `CREATE UNIQUE INDEX customer_addresses_pkey ON public.customer_addresses USING btree (id)`
- `CREATE INDEX idx_customer_address_owner ON public.customer_addresses USING btree (account_id)`

## public.customer_orders

[INFERIDO] Pedido com valores e modalidade fixados na compra.

| Coluna | Tipo | Aceita nulo | Valor padrão | Como ler |
|---|---|---|---|---|
| `id` | `uuid` | não | — | Identificador do registro |
| `customer_id` | `uuid` | não | — | Cliente responsável |
| `store_id` | `uuid` | não | — | Loja associada |
| `status` | `varchar(24)` | não | — | Estado atual do registro |
| `fulfillment_type` | `varchar(16)` | não | — | Modalidade de atendimento do pedido |
| `delivery_address` | `varchar(400)` | sim | — | Destino da entrega no pedido |
| `total_cents` | `bigint` | não | — | Total do pedido em centavos, com a taxa aplicável |
| `currency` | `varchar(3)` | não | — | Moeda do pedido |
| `created_at` | `timestamp with time zone` | não | — | Momento da criação |
| `version` | `bigint` | não | `0` | Versão do registro para detectar edições concorrentes |
| `subtotal_cents` | `bigint` | não | — | Soma dos itens antes da taxa em centavos |
| `delivery_fee_cents` | `bigint` | não | `0` | Taxa de entrega cobrada do cliente em centavos |
| `customer_note` | `varchar(500)` | sim | — | Observação do cliente |
| `cancellation_requested_at` | `timestamp with time zone` | sim | — | Momento da solicitação de cancelamento |
| `cancellation_request_status` | `varchar(16)` | não | `'NONE'::character varying` | Andamento da solicitação de cancelamento |
| `cancellation_request_note` | `varchar(500)` | sim | — | Justificativa do pedido de cancelamento |

Restrições do banco

- `ck_customer_orders_currency` — CHECK (((currency)::text = 'BRL'::text)) NOT VALID
- `ck_customer_orders_fulfillment_type` — CHECK (((fulfillment_type)::text = ANY ((ARRAY['PICKUP'::character varying, 'DELIVERY'::character varying])::text[]))) NOT VALID
- `ck_customer_orders_status` — CHECK (((status)::text = ANY ((ARRAY['AWAITING_PAYMENT'::character varying, 'AWAITING_ACCEPTANCE'::character varying, 'ACCEPTED'::character varying, 'PREPARING'::character varying, 'READY'::character varying, 'COMPLETED'::character varying, 'REJECTED'::character varying, 'CANCELLED'::character varying])::text[]))) NOT VALID
- `ck_customer_orders_total` — CHECK (((total_cents)::numeric(20,0) = ((subtotal_cents)::numeric(20,0) + (delivery_fee_cents)::numeric))) NOT VALID
- `customer_orders_customer_id_fkey` — FOREIGN KEY (customer_id) REFERENCES accounts(id)
- `customer_orders_delivery_fee_cents_check` — CHECK ((delivery_fee_cents >= 0))
- `customer_orders_pkey` — PRIMARY KEY (id)
- `customer_orders_store_id_fkey` — FOREIGN KEY (store_id) REFERENCES stores(id)
- `customer_orders_total_cents_check` — CHECK ((total_cents >= 0))

Índices

- `CREATE UNIQUE INDEX customer_orders_pkey ON public.customer_orders USING btree (id)`
- `CREATE INDEX idx_order_customer_created ON public.customer_orders USING btree (customer_id, created_at)`
- `CREATE INDEX idx_orders_cancellation_request ON public.customer_orders USING btree (cancellation_requested_at)`

## public.delivery_tasks

[INFERIDO] Oferta, responsável e andamento da entrega.

| Coluna | Tipo | Aceita nulo | Valor padrão | Como ler |
|---|---|---|---|---|
| `id` | `uuid` | não | — | Identificador do registro |
| `order_id` | `uuid` | não | — | Pedido associado |
| `courier_id` | `uuid` | sim | — | Entregador vinculado |
| `status` | `varchar(20)` | não | — | Estado atual do registro |
| `created_at` | `timestamp with time zone` | não | — | Momento da criação |
| `version` | `bigint` | não | `0` | Versão do registro para detectar edições concorrentes |
| `courier_latitude` | `double precision` | sim | — | Latitude informada pelo entregador |
| `courier_longitude` | `double precision` | sim | — | Longitude informada pelo entregador |
| `location_updated_at` | `timestamp with time zone` | sim | — | Última atualização da posição |
| `courier_fee_cents` | `bigint` | sim | — | Remuneração da tarefa em centavos |

Restrições do banco

- `ck_delivery_tasks_status` — CHECK (((status)::text = ANY ((ARRAY['OFFERED'::character varying, 'ASSIGNED'::character varying, 'PICKED_UP'::character varying, 'IN_TRANSIT'::character varying, 'DELIVERED'::character varying, 'CANCELLED'::character varying])::text[]))) NOT VALID
- `delivery_tasks_courier_fee_cents_check` — CHECK ((courier_fee_cents >= 0))
- `delivery_tasks_courier_id_fkey` — FOREIGN KEY (courier_id) REFERENCES accounts(id)
- `delivery_tasks_order_id_fkey` — FOREIGN KEY (order_id) REFERENCES customer_orders(id)
- `delivery_tasks_order_id_key` — UNIQUE (order_id)
- `delivery_tasks_pkey` — PRIMARY KEY (id)

Índices

- `CREATE UNIQUE INDEX delivery_tasks_order_id_key ON public.delivery_tasks USING btree (order_id)`
- `CREATE UNIQUE INDEX delivery_tasks_pkey ON public.delivery_tasks USING btree (id)`
- `CREATE INDEX idx_delivery_courier_created ON public.delivery_tasks USING btree (courier_id, created_at)`

## public.flyway_schema_history

[INFERIDO] Controle das migrações aplicadas pelo Flyway.

| Coluna | Tipo | Aceita nulo | Valor padrão | Como ler |
|---|---|---|---|---|
| `installed_rank` | `integer` | não | — | Ordem de aplicação pelo Flyway |
| `version` | `varchar(50)` | sim | — | Versão da migração |
| `description` | `varchar(200)` | não | — | Descrição do registro |
| `type` | `varchar(20)` | não | — | Tipo de migração |
| `script` | `varchar(1000)` | não | — | Arquivo da migração |
| `checksum` | `integer` | sim | — | Soma de verificação da migração |
| `installed_by` | `varchar(100)` | não | — | Usuário do banco que aplicou a migração |
| `installed_on` | `timestamp without time zone` | não | `now()` | Momento da aplicação da migração |
| `execution_time` | `integer` | não | — | Duração da migração |
| `success` | `boolean` | não | — | Resultado da aplicação da migração |

Restrições do banco

- `flyway_schema_history_pk` — PRIMARY KEY (installed_rank)

Índices

- `CREATE UNIQUE INDEX flyway_schema_history_pk ON public.flyway_schema_history USING btree (installed_rank)`
- `CREATE INDEX flyway_schema_history_s_idx ON public.flyway_schema_history USING btree (success)`

## public.marketplace_payment_accounts

[INFERIDO] Vínculo da loja com a conta de recebimento.

| Coluna | Tipo | Aceita nulo | Valor padrão | Como ler |
|---|---|---|---|---|
| `id` | `uuid` | não | — | Identificador do registro |
| `store_id` | `uuid` | não | — | Loja associada |
| `mp_user_id` | `varchar(80)` | sim | — | Conta vinculada no Mercado Pago |
| `access_token_encrypted` | `varchar(2048)` | sim | — | Token de acesso cifrado |
| `refresh_token_encrypted` | `varchar(2048)` | sim | — | Token de renovação cifrado |
| `token_expires_at` | `timestamp with time zone` | sim | — | Validade do token de acesso |
| `oauth_state_hash` | `varchar(128)` | sim | — | Hash do estado da autorização OAuth |
| `oauth_state_expires_at` | `timestamp with time zone` | sim | — | Validade do estado de autorização |
| `oauth_code_verifier_encrypted` | `varchar(256)` | sim | — | Verificador cifrado do fluxo OAuth |
| `created_at` | `timestamp with time zone` | não | — | Momento da criação |
| `updated_at` | `timestamp with time zone` | não | — | Momento da última alteração |

Restrições do banco

- `marketplace_payment_accounts_pkey` — PRIMARY KEY (id)
- `marketplace_payment_accounts_store_id_fkey` — FOREIGN KEY (store_id) REFERENCES stores(id) ON DELETE CASCADE
- `marketplace_payment_accounts_store_id_key` — UNIQUE (store_id)

Índices

- `CREATE INDEX idx_marketplace_oauth_state ON public.marketplace_payment_accounts USING btree (oauth_state_hash)`
- `CREATE UNIQUE INDEX marketplace_payment_accounts_pkey ON public.marketplace_payment_accounts USING btree (id)`
- `CREATE UNIQUE INDEX marketplace_payment_accounts_store_id_key ON public.marketplace_payment_accounts USING btree (store_id)`

## public.operation_messages

[INFERIDO] Conversa entre participantes de uma operação.

| Coluna | Tipo | Aceita nulo | Valor padrão | Como ler |
|---|---|---|---|---|
| `id` | `uuid` | não | — | Identificador do registro |
| `order_id` | `uuid` | sim | — | Pedido associado |
| `reservation_id` | `uuid` | sim | — | Reserva associada |
| `delivery_task_id` | `uuid` | sim | — | Tarefa de entrega associada |
| `sender_id` | `uuid` | não | — | Autor da mensagem |
| `body` | `varchar(1000)` | não | — | Conteúdo da mensagem |
| `created_at` | `timestamp with time zone` | não | — | Momento da criação |

Restrições do banco

- `ck_operation_message_body` — CHECK ((length(TRIM(BOTH FROM body)) > 0))
- `ck_operation_message_single_parent` — CHECK (((( CASE     WHEN (order_id IS NULL) THEN 0     ELSE 1 END + CASE     WHEN (reservation_id IS NULL) THEN 0     ELSE 1 END) + CASE     WHEN (delivery_task_id IS NULL) THEN 0     ELSE 1 END) = 1))
- `operation_messages_delivery_task_id_fkey` — FOREIGN KEY (delivery_task_id) REFERENCES delivery_tasks(id) ON DELETE CASCADE
- `operation_messages_order_id_fkey` — FOREIGN KEY (order_id) REFERENCES customer_orders(id) ON DELETE CASCADE
- `operation_messages_pkey` — PRIMARY KEY (id)
- `operation_messages_reservation_id_fkey` — FOREIGN KEY (reservation_id) REFERENCES reservations(id) ON DELETE CASCADE
- `operation_messages_sender_id_fkey` — FOREIGN KEY (sender_id) REFERENCES accounts(id)

Índices

- `CREATE INDEX idx_operation_message_delivery ON public.operation_messages USING btree (delivery_task_id, created_at)`
- `CREATE INDEX idx_operation_message_order ON public.operation_messages USING btree (order_id, created_at)`
- `CREATE INDEX idx_operation_message_reservation ON public.operation_messages USING btree (reservation_id, created_at)`
- `CREATE UNIQUE INDEX operation_messages_pkey ON public.operation_messages USING btree (id)`

## public.order_lines

[INFERIDO] Itens e preços preservados no pedido.

| Coluna | Tipo | Aceita nulo | Valor padrão | Como ler |
|---|---|---|---|---|
| `order_id` | `uuid` | não | — | Pedido associado |
| `catalog_item_id` | `uuid` | não | — | Item do catálogo vinculado |
| `name` | `varchar(140)` | não | — | Nome registrado |
| `quantity` | `integer` | não | — | Unidades do item |
| `unit_price_cents` | `bigint` | não | — | Preço unitário preservado na compra, em centavos |

Restrições do banco

- `order_lines_order_id_fkey` — FOREIGN KEY (order_id) REFERENCES customer_orders(id) ON DELETE CASCADE
- `order_lines_quantity_check` — CHECK ((quantity > 0))
- `order_lines_unit_price_cents_check` — CHECK ((unit_price_cents >= 0))

## public.payment_reconciliations

[INFERIDO] Resultado da conferência financeira com o provedor.

| Coluna | Tipo | Aceita nulo | Valor padrão | Como ler |
|---|---|---|---|---|
| `id` | `uuid` | não | — | Identificador do registro |
| `payment_id` | `uuid` | não | — | Pagamento associado |
| `actor_id` | `uuid` | não | — | Responsável pela ação |
| `result` | `varchar(24)` | não | — | Resultado da conferência |
| `provider_status` | `varchar(40)` | sim | — | Estado informado pelo provedor |
| `summary` | `varchar(300)` | não | — | Resumo da operação |
| `created_at` | `timestamp with time zone` | não | — | Momento da criação |

Restrições do banco

- `payment_reconciliations_actor_id_fkey` — FOREIGN KEY (actor_id) REFERENCES accounts(id)
- `payment_reconciliations_payment_id_fkey` — FOREIGN KEY (payment_id) REFERENCES payments(id)
- `payment_reconciliations_pkey` — PRIMARY KEY (id)

Índices

- `CREATE INDEX idx_payment_reconciliation_payment ON public.payment_reconciliations USING btree (payment_id, created_at)`
- `CREATE UNIQUE INDEX payment_reconciliations_pkey ON public.payment_reconciliations USING btree (id)`

## public.payments

[INFERIDO] Valor, estado e identificadores financeiros de pedido ou reserva.

| Coluna | Tipo | Aceita nulo | Valor padrão | Como ler |
|---|---|---|---|---|
| `id` | `uuid` | não | — | Identificador do registro |
| `order_id` | `uuid` | sim | — | Pedido associado |
| `amount_cents` | `bigint` | não | — | Valor em centavos |
| `status` | `varchar(20)` | não | — | Estado atual do registro |
| `provider_reference` | `varchar(120)` | sim | — | Referência da transação no provedor |
| `version` | `bigint` | não | `0` | Versão do registro para detectar edições concorrentes |
| `reservation_id` | `uuid` | sim | — | Reserva associada |
| `provider_preference_id` | `varchar(120)` | sim | — | Preferência de pagamento no provedor |
| `checkout_url` | `varchar(1000)` | sim | — | Endereço da página de pagamento |
| `refund_idempotency_key` | `uuid` | sim | — | Chave reutilizada ao repetir o mesmo estorno |
| `refund_provider_reference` | `varchar(120)` | sim | — | Identificador externo do estorno |
| `refund_attempts` | `integer` | não | `0` | Tentativas de estorno |
| `last_refund_attempt_at` | `timestamp with time zone` | sim | — | Última tentativa de estorno |
| `refund_last_error` | `varchar(300)` | sim | — | Último erro registrado no estorno |

Restrições do banco

- `ck_payment_target` — CHECK ((((order_id IS NOT NULL) AND (reservation_id IS NULL)) OR ((order_id IS NULL) AND (reservation_id IS NOT NULL))))
- `ck_payments_status` — CHECK (((status)::text = ANY ((ARRAY['PENDING'::character varying, 'PAID'::character varying, 'FAILED'::character varying, 'REFUND_PENDING'::character varying, 'REFUNDED'::character varying, 'REFUND_REVIEW'::character varying])::text[]))) NOT VALID
- `payments_amount_cents_check` — CHECK ((amount_cents >= 0))
- `payments_order_id_fkey` — FOREIGN KEY (order_id) REFERENCES customer_orders(id)
- `payments_order_id_key` — UNIQUE (order_id)
- `payments_pkey` — PRIMARY KEY (id)
- `payments_refund_attempts_check` — CHECK ((refund_attempts >= 0))
- `payments_reservation_id_fkey` — FOREIGN KEY (reservation_id) REFERENCES reservations(id)
- `payments_reservation_id_key` — UNIQUE (reservation_id)

Índices

- `CREATE UNIQUE INDEX payments_order_id_key ON public.payments USING btree (order_id)`
- `CREATE UNIQUE INDEX payments_pkey ON public.payments USING btree (id)`
- `CREATE UNIQUE INDEX payments_reservation_id_key ON public.payments USING btree (reservation_id)`

## public.platform_requests

[INFERIDO] Solicitações sujeitas a decisão administrativa.

| Coluna | Tipo | Aceita nulo | Valor padrão | Como ler |
|---|---|---|---|---|
| `id` | `uuid` | não | — | Identificador do registro |
| `account_id` | `uuid` | não | — | Conta vinculada |
| `request_type` | `varchar(16)` | não | — | Tipo da solicitação |
| `status` | `varchar(16)` | não | — | Estado atual do registro |
| `requested_role` | `varchar(20)` | sim | — | Perfil solicitado |
| `city` | `varchar(100)` | sim | — | Município |
| `state` | `varchar(2)` | sim | — | Unidade da Federação |
| `postal_code` | `varchar(9)` | sim | — | Código de endereçamento postal |
| `store_id` | `uuid` | sim | — | Loja associada |
| `review_note` | `varchar(500)` | sim | — | Observação da análise |
| `reviewed_by` | `uuid` | sim | — | Responsável pela análise |
| `created_at` | `timestamp with time zone` | não | — | Momento da criação |
| `reviewed_at` | `timestamp with time zone` | sim | — | Momento da análise |

Restrições do banco

- `platform_requests_account_id_fkey` — FOREIGN KEY (account_id) REFERENCES accounts(id)
- `platform_requests_pkey` — PRIMARY KEY (id)
- `platform_requests_reviewed_by_fkey` — FOREIGN KEY (reviewed_by) REFERENCES accounts(id)
- `platform_requests_store_id_fkey` — FOREIGN KEY (store_id) REFERENCES stores(id)

Índices

- `CREATE INDEX idx_platform_requests_account_created ON public.platform_requests USING btree (account_id, created_at)`
- `CREATE INDEX idx_platform_requests_status_created ON public.platform_requests USING btree (status, created_at)`
- `CREATE UNIQUE INDEX platform_requests_pkey ON public.platform_requests USING btree (id)`

## public.private_settings

[INFERIDO] Configurações privadas da plataforma.

| Coluna | Tipo | Aceita nulo | Valor padrão | Como ler |
|---|---|---|---|---|
| `setting_key` | `varchar(100)` | não | — | Nome da configuração privada |
| `encrypted_value` | `text` | não | — | Valor cifrado da configuração |
| `updated_at` | `timestamp with time zone` | não | — | Momento da última alteração |

Restrições do banco

- `private_settings_pkey` — PRIMARY KEY (setting_key)

Índices

- `CREATE UNIQUE INDEX private_settings_pkey ON public.private_settings USING btree (setting_key)`

## public.recovery_codes

[INFERIDO] Desafios de verificação com validade e limites de tentativas.

| Coluna | Tipo | Aceita nulo | Valor padrão | Como ler |
|---|---|---|---|---|
| `id` | `uuid` | não | — | Identificador do registro |
| `account_id` | `uuid` | não | — | Conta vinculada |
| `purpose` | `varchar(24)` | não | — | Finalidade do código |
| `channel` | `varchar(16)` | não | — | Canal de verificação |
| `code_hash` | `varchar(100)` | não | — | Hash para conferir o código |
| `created_at` | `timestamp with time zone` | não | — | Momento da criação |
| `expires_at` | `timestamp with time zone` | não | — | Fim da validade |
| `next_allowed_at` | `timestamp with time zone` | não | — | Próximo instante permitido |
| `attempts` | `integer` | não | `0` | Quantidade de tentativas |
| `consumed_at` | `timestamp with time zone` | sim | — | Momento de utilização do código |

Restrições do banco

- `recovery_codes_account_id_fkey` — FOREIGN KEY (account_id) REFERENCES accounts(id) ON DELETE CASCADE
- `recovery_codes_pkey` — PRIMARY KEY (id)

Índices

- `CREATE INDEX idx_recovery_account_purpose ON public.recovery_codes USING btree (account_id, purpose, created_at DESC)`
- `CREATE UNIQUE INDEX recovery_codes_pkey ON public.recovery_codes USING btree (id)`

## public.reservation_slots

[INFERIDO] Ocupação dos recursos da agenda.

| Coluna | Tipo | Aceita nulo | Valor padrão | Como ler |
|---|---|---|---|---|
| `id` | `uuid` | não | — | Identificador do registro |
| `store_id` | `uuid` | não | — | Loja associada |
| `reservation_id` | `uuid` | não | — | Reserva associada |
| `starts_at` | `timestamp with time zone` | não | — | Início do intervalo |
| `professional_id` | `uuid` | sim | — | Profissional vinculado à agenda |
| `slot_key` | `uuid` | não | — | Recurso ocupado na agenda |
| `ends_at` | `timestamp with time zone` | não | — | Fim do intervalo |

Restrições do banco

- `reservation_slots_pkey` — PRIMARY KEY (id)
- `reservation_slots_professional_id_fkey` — FOREIGN KEY (professional_id) REFERENCES store_professionals(id) ON DELETE SET NULL
- `reservation_slots_reservation_id_fkey` — FOREIGN KEY (reservation_id) REFERENCES reservations(id) ON DELETE CASCADE
- `reservation_slots_reservation_id_key` — UNIQUE (reservation_id)
- `reservation_slots_store_id_fkey` — FOREIGN KEY (store_id) REFERENCES stores(id) ON DELETE CASCADE
- `uk_reservation_resource_start` — UNIQUE (store_id, slot_key, starts_at)

Índices

- `CREATE INDEX idx_reservation_slots_interval ON public.reservation_slots USING btree (store_id, starts_at, ends_at)`
- `CREATE INDEX idx_reservation_slots_start ON public.reservation_slots USING btree (starts_at)`
- `CREATE UNIQUE INDEX reservation_slots_pkey ON public.reservation_slots USING btree (id)`
- `CREATE UNIQUE INDEX reservation_slots_reservation_id_key ON public.reservation_slots USING btree (reservation_id)`
- `CREATE UNIQUE INDEX uk_reservation_resource_start ON public.reservation_slots USING btree (store_id, slot_key, starts_at)`

## public.reservations

[INFERIDO] Serviço, intervalo e andamento do atendimento reservado.

| Coluna | Tipo | Aceita nulo | Valor padrão | Como ler |
|---|---|---|---|---|
| `id` | `uuid` | não | — | Identificador do registro |
| `store_id` | `uuid` | não | — | Loja associada |
| `customer_id` | `uuid` | não | — | Cliente responsável |
| `starts_at` | `timestamp with time zone` | não | — | Início do intervalo |
| `service_name` | `varchar(140)` | não | — | Nome do serviço reservado |
| `catalog_item_id` | `uuid` | não | — | Item do catálogo vinculado |
| `amount_cents` | `bigint` | não | — | Valor em centavos |
| `status` | `varchar(20)` | não | — | Estado atual do registro |
| `created_at` | `timestamp with time zone` | não | — | Momento da criação |
| `version` | `bigint` | não | `0` | Versão do registro para detectar edições concorrentes |
| `customer_note` | `varchar(500)` | sim | — | Observação do cliente |
| `pay_after_service` | `boolean` | não | `false` | Permissão para pagar depois do serviço |
| `professional_id` | `uuid` | sim | — | Profissional vinculado à agenda |
| `ends_at` | `timestamp with time zone` | não | — | Fim do intervalo |
| `cancellation_requested_at` | `timestamp with time zone` | sim | — | Momento da solicitação de cancelamento |
| `cancellation_request_status` | `varchar(16)` | não | `'NONE'::character varying` | Andamento da solicitação de cancelamento |
| `cancellation_request_note` | `varchar(500)` | sim | — | Justificativa do pedido de cancelamento |
| `operating_hours_override` | `boolean` | não | `false` | Estado de funcionamento definido manualmente |
| `operating_hours_notice` | `varchar(500)` | sim | — | Aviso sobre o funcionamento |
| `operating_hours_changed_at` | `timestamp with time zone` | sim | — | Última mudança da rotina de funcionamento |

Restrições do banco

- `ck_reservations_status` — CHECK (((status)::text = ANY ((ARRAY['PENDING_PAYMENT'::character varying, 'CONFIRMED'::character varying, 'IN_SERVICE'::character varying, 'COMPLETED'::character varying, 'CANCELLED'::character varying, 'NO_SHOW'::character varying])::text[]))) NOT VALID
- `reservations_amount_cents_check` — CHECK ((amount_cents > 0))
- `reservations_catalog_item_id_fkey` — FOREIGN KEY (catalog_item_id) REFERENCES catalog_items(id)
- `reservations_customer_id_fkey` — FOREIGN KEY (customer_id) REFERENCES accounts(id)
- `reservations_pkey` — PRIMARY KEY (id)
- `reservations_professional_id_fkey` — FOREIGN KEY (professional_id) REFERENCES store_professionals(id) ON DELETE SET NULL
- `reservations_store_id_fkey` — FOREIGN KEY (store_id) REFERENCES stores(id)

Índices

- `CREATE INDEX idx_reservation_customer_start ON public.reservations USING btree (customer_id, starts_at)`
- `CREATE INDEX idx_reservation_store_hours ON public.reservations USING btree (store_id, status, ends_at)`
- `CREATE INDEX idx_reservations_cancellation_request ON public.reservations USING btree (cancellation_requested_at)`
- `CREATE INDEX idx_reservations_store_interval ON public.reservations USING btree (store_id, starts_at, ends_at)`
- `CREATE UNIQUE INDEX reservations_pkey ON public.reservations USING btree (id)`

## public.service_cities

[INFERIDO] Municípios cadastrados para a cobertura do catálogo.

| Coluna | Tipo | Aceita nulo | Valor padrão | Como ler |
|---|---|---|---|---|
| `id` | `uuid` | não | — | Identificador do registro |
| `city` | `varchar(100)` | não | — | Município |
| `state` | `varchar(2)` | não | — | Unidade da Federação |
| `postal_code` | `varchar(9)` | sim | — | Código de endereçamento postal |
| `enabled` | `boolean` | não | — | Indica se o recurso está habilitado |
| `created_at` | `timestamp with time zone` | não | — | Momento da criação |

Restrições do banco

- `service_cities_city_state_key` — UNIQUE (city, state)
- `service_cities_pkey` — PRIMARY KEY (id)

Índices

- `CREATE UNIQUE INDEX service_cities_city_state_key ON public.service_cities USING btree (city, state)`
- `CREATE UNIQUE INDEX service_cities_pkey ON public.service_cities USING btree (id)`

## public.store_categories

[INFERIDO] Categorias comerciais cadastradas pela administração.

| Coluna | Tipo | Aceita nulo | Valor padrão | Como ler |
|---|---|---|---|---|
| `id` | `uuid` | não | — | Identificador do registro |
| `slug` | `varchar(100)` | não | — | Identificador textual da categoria |
| `name` | `varchar(60)` | não | — | Nome registrado |
| `emoji` | `varchar(16)` | não | — | Símbolo exibido na categoria |
| `created_at` | `timestamp with time zone` | não | — | Momento da criação |

Restrições do banco

- `store_categories_name_key` — UNIQUE (name)
- `store_categories_pkey` — PRIMARY KEY (id)
- `store_categories_slug_key` — UNIQUE (slug)

Índices

- `CREATE INDEX idx_store_categories_name ON public.store_categories USING btree (name)`
- `CREATE UNIQUE INDEX store_categories_name_key ON public.store_categories USING btree (name)`
- `CREATE UNIQUE INDEX store_categories_pkey ON public.store_categories USING btree (id)`
- `CREATE UNIQUE INDEX store_categories_slug_key ON public.store_categories USING btree (slug)`

## public.store_cover_submissions

[INFERIDO] Imagens submetidas e decisão de moderação.

| Coluna | Tipo | Aceita nulo | Valor padrão | Como ler |
|---|---|---|---|---|
| `id` | `uuid` | não | — | Identificador do registro |
| `store_id` | `uuid` | não | — | Loja associada |
| `file_name` | `varchar(80)` | não | — | Nome do arquivo da capa |
| `status` | `varchar(16)` | não | — | Estado atual do registro |
| `review_note` | `varchar(500)` | sim | — | Observação da análise |
| `created_at` | `timestamp with time zone` | não | — | Momento da criação |
| `reviewed_at` | `timestamp with time zone` | sim | — | Momento da análise |
| `reviewed_by` | `uuid` | sim | — | Responsável pela análise |
| `version` | `bigint` | não | `0` | Versão do registro para detectar edições concorrentes |

Restrições do banco

- `ck_store_cover_status` — CHECK (((status)::text = ANY ((ARRAY['PENDING'::character varying, 'APPROVED'::character varying, 'REJECTED'::character varying, 'SUPERSEDED'::character varying])::text[])))
- `store_cover_submissions_file_name_key` — UNIQUE (file_name)
- `store_cover_submissions_pkey` — PRIMARY KEY (id)
- `store_cover_submissions_store_id_fkey` — FOREIGN KEY (store_id) REFERENCES stores(id)

Índices

- `CREATE INDEX idx_cover_submission_status ON public.store_cover_submissions USING btree (status, created_at)`
- `CREATE INDEX idx_cover_submission_store ON public.store_cover_submissions USING btree (store_id, created_at)`
- `CREATE UNIQUE INDEX store_cover_submissions_file_name_key ON public.store_cover_submissions USING btree (file_name)`
- `CREATE UNIQUE INDEX store_cover_submissions_pkey ON public.store_cover_submissions USING btree (id)`

## public.store_professionals

[INFERIDO] Profissionais que podem receber agendamentos.

| Coluna | Tipo | Aceita nulo | Valor padrão | Como ler |
|---|---|---|---|---|
| `id` | `uuid` | não | — | Identificador do registro |
| `store_id` | `uuid` | não | — | Loja associada |
| `name` | `varchar(100)` | não | — | Nome registrado |
| `active` | `boolean` | não | `true` | Indica se o cadastro está ativo |
| `operating_hours_enabled` | `boolean` | não | `false` | Ativação da rotina semanal |
| `weekly_hours_json` | `text` | não | `'{}'::text` | Rotina semanal de horários |
| `hours_exceptions_json` | `text` | não | `'[]'::text` | Exceções à rotina de horários por data |

Restrições do banco

- `store_professionals_pkey` — PRIMARY KEY (id)
- `store_professionals_store_id_fkey` — FOREIGN KEY (store_id) REFERENCES stores(id) ON DELETE CASCADE
- `uk_store_professional_name` — UNIQUE (store_id, name)

Índices

- `CREATE INDEX idx_store_professionals_store ON public.store_professionals USING btree (store_id, active)`
- `CREATE UNIQUE INDEX store_professionals_pkey ON public.store_professionals USING btree (id)`
- `CREATE UNIQUE INDEX uk_store_professional_name ON public.store_professionals USING btree (store_id, name)`

## public.stores

[INFERIDO] Estabelecimento, titular, publicação e regras de atendimento.

| Coluna | Tipo | Aceita nulo | Valor padrão | Como ler |
|---|---|---|---|---|
| `id` | `uuid` | não | — | Identificador do registro |
| `owner_id` | `uuid` | não | — | Titular da loja |
| `name` | `varchar(140)` | não | — | Nome registrado |
| `description` | `varchar(1000)` | sim | — | Descrição do registro |
| `address` | `varchar(250)` | não | — | Endereço da loja |
| `category` | `varchar(60)` | não | — | Categoria do cadastro |
| `active` | `boolean` | não | — | Indica se o cadastro está ativo |
| `approved` | `boolean` | não | — | Aprovação da loja pela administração |
| `timezone` | `varchar(80)` | não | — | Fuso horário do estabelecimento |
| `created_at` | `timestamp with time zone` | não | — | Momento da criação |
| `marketplace_fee_bps` | `integer` | não | `0` | Comissão em pontos-base, cem pontos equivalem a 1% |
| `delivery_fee_cents` | `bigint` | não | `0` | Taxa de entrega cobrada do cliente em centavos |
| `cover_image_url` | `varchar(255)` | sim | — | Endereço da capa da loja |
| `city` | `varchar(100)` | sim | — | Município |
| `state` | `varchar(2)` | sim | — | Unidade da Federação |
| `cnpj` | `varchar(14)` | sim | — | Cadastro nacional da pessoa jurídica |
| `operating_hours_enabled` | `boolean` | não | `false` | Ativação da rotina semanal |
| `weekly_hours_json` | `text` | não | `'{}'::text` | Rotina semanal de horários |
| `hours_exceptions_json` | `text` | não | `'[]'::text` | Exceções à rotina de horários por data |
| `latitude` | `double precision` | sim | — | Latitude do ponto da loja |
| `longitude` | `double precision` | sim | — | Longitude do ponto da loja |
| `delivery_enabled` | `boolean` | não | `true` | Disponibilidade de entrega |
| `pickup_enabled` | `boolean` | não | `true` | Disponibilidade de retirada na loja |
| `in_person_enabled` | `boolean` | não | `true` | Disponibilidade de atendimento presencial |
| `booking_notice_minutes` | `integer` | não | `30` | Antecedência mínima para agendar, em minutos |
| `booking_step_minutes` | `integer` | não | `15` | Intervalo entre inícios na grade, em minutos |
| `automatic_cancellation_notice_minutes` | `integer` | não | `'-1'::integer` | Antecedência da regra de cancelamento automático, em minutos |

Restrições do banco

- `ck_store_fulfillment` — CHECK ((delivery_enabled OR pickup_enabled OR in_person_enabled))
- `stores_delivery_fee_cents_check` — CHECK (((delivery_fee_cents >= 0) AND (delivery_fee_cents <= 100000)))
- `stores_marketplace_fee_bps_check` — CHECK (((marketplace_fee_bps >= 0) AND (marketplace_fee_bps <= 5000)))
- `stores_owner_id_fkey` — FOREIGN KEY (owner_id) REFERENCES accounts(id)
- `stores_pkey` — PRIMARY KEY (id)

Índices

- `CREATE INDEX idx_stores_city_state_public ON public.stores USING btree (city, state, active, approved)`
- `CREATE INDEX idx_stores_owner ON public.stores USING btree (owner_id)`
- `CREATE UNIQUE INDEX stores_pkey ON public.stores USING btree (id)`
- `CREATE UNIQUE INDEX ux_stores_cnpj ON public.stores USING btree (cnpj)`

## public.support_ticket_messages

[INFERIDO] Mensagens que compõem um chamado.

| Coluna | Tipo | Aceita nulo | Valor padrão | Como ler |
|---|---|---|---|---|
| `id` | `uuid` | não | — | Identificador do registro |
| `ticket_id` | `uuid` | não | — | Chamado associado |
| `sender_id` | `uuid` | não | — | Autor da mensagem |
| `body` | `varchar(2000)` | não | — | Conteúdo da mensagem |
| `created_at` | `timestamp with time zone` | não | — | Momento da criação |

Restrições do banco

- `support_ticket_messages_pkey` — PRIMARY KEY (id)
- `support_ticket_messages_sender_id_fkey` — FOREIGN KEY (sender_id) REFERENCES accounts(id)
- `support_ticket_messages_ticket_id_fkey` — FOREIGN KEY (ticket_id) REFERENCES support_tickets(id) ON DELETE CASCADE

Índices

- `CREATE INDEX idx_support_ticket_messages_ticket_created ON public.support_ticket_messages USING btree (ticket_id, created_at)`
- `CREATE UNIQUE INDEX support_ticket_messages_pkey ON public.support_ticket_messages USING btree (id)`

## public.support_tickets

[INFERIDO] Chamado, solicitante e estado do atendimento.

| Coluna | Tipo | Aceita nulo | Valor padrão | Como ler |
|---|---|---|---|---|
| `id` | `uuid` | não | — | Identificador do registro |
| `account_id` | `uuid` | não | — | Conta vinculada |
| `subject` | `varchar(140)` | não | — | Assunto do chamado |
| `category` | `varchar(30)` | não | — | Categoria do cadastro |
| `status` | `varchar(20)` | não | — | Estado atual do registro |
| `created_at` | `timestamp with time zone` | não | — | Momento da criação |
| `updated_at` | `timestamp with time zone` | não | — | Momento da última alteração |

Restrições do banco

- `ck_support_tickets_status` — CHECK (((status)::text = ANY ((ARRAY['OPEN'::character varying, 'IN_PROGRESS'::character varying, 'CLOSED'::character varying])::text[]))) NOT VALID
- `support_tickets_account_id_fkey` — FOREIGN KEY (account_id) REFERENCES accounts(id)
- `support_tickets_pkey` — PRIMARY KEY (id)

Índices

- `CREATE INDEX idx_support_tickets_account_updated ON public.support_tickets USING btree (account_id, updated_at)`
- `CREATE INDEX idx_support_tickets_status_updated ON public.support_tickets USING btree (status, updated_at)`
- `CREATE UNIQUE INDEX support_tickets_pkey ON public.support_tickets USING btree (id)`

## public.whatsapp_bindings

[INFERIDO] Vínculo de uma identidade do WhatsApp a uma conta.

| Coluna | Tipo | Aceita nulo | Valor padrão | Como ler |
|---|---|---|---|---|
| `phone_hash` | `varchar(64)` | não | — | Hash de busca do telefone |
| `account_id` | `uuid` | não | — | Conta vinculada |
| `credential_version` | `integer` | não | — | Versão da credencial da conta |
| `created_at` | `timestamp with time zone` | não | — | Momento da criação |

Restrições do banco

- `whatsapp_bindings_account_id_fkey` — FOREIGN KEY (account_id) REFERENCES accounts(id)
- `whatsapp_bindings_account_id_key` — UNIQUE (account_id)
- `whatsapp_bindings_pkey` — PRIMARY KEY (phone_hash)

Índices

- `CREATE UNIQUE INDEX whatsapp_bindings_account_id_key ON public.whatsapp_bindings USING btree (account_id)`
- `CREATE UNIQUE INDEX whatsapp_bindings_pkey ON public.whatsapp_bindings USING btree (phone_hash)`

## public.whatsapp_events

[INFERIDO] Eventos recebidos para processamento e deduplicação.

| Coluna | Tipo | Aceita nulo | Valor padrão | Como ler |
|---|---|---|---|---|
| `message_id` | `varchar(200)` | não | — | Identificador da mensagem do canal |
| `phone_hash` | `varchar(64)` | não | — | Hash de busca do telefone |
| `encrypted_phone` | `text` | não | — | Telefone cifrado |
| `encrypted_text` | `text` | não | — | Texto cifrado da resposta |
| `created_at` | `timestamp with time zone` | não | — | Momento da criação |
| `status` | `varchar(20)` | não | — | Estado atual do registro |
| `attempts` | `integer` | não | `0` | Quantidade de tentativas |

Restrições do banco

- `whatsapp_events_pkey` — PRIMARY KEY (message_id)

Índices

- `CREATE INDEX idx_whatsapp_event_rate ON public.whatsapp_events USING btree (phone_hash, created_at)`
- `CREATE INDEX idx_whatsapp_event_work ON public.whatsapp_events USING btree (status, created_at)`
- `CREATE UNIQUE INDEX whatsapp_events_pkey ON public.whatsapp_events USING btree (message_id)`

## public.whatsapp_replies

[INFERIDO] Fila de respostas ao canal.

| Coluna | Tipo | Aceita nulo | Valor padrão | Como ler |
|---|---|---|---|---|
| `id` | `uuid` | não | — | Identificador do registro |
| `message_id` | `varchar(200)` | não | — | Identificador da mensagem do canal |
| `encrypted_phone` | `text` | não | — | Telefone cifrado |
| `encrypted_text` | `text` | não | — | Texto cifrado da resposta |
| `payment_id` | `uuid` | sim | — | Pagamento associado |
| `customer_id` | `uuid` | sim | — | Cliente responsável |
| `status` | `varchar(20)` | não | — | Estado atual do registro |
| `attempts` | `integer` | não | `0` | Quantidade de tentativas |
| `next_attempt_at` | `timestamp with time zone` | não | — | Próxima tentativa programada |
| `lease_id` | `uuid` | sim | — | Identificador da reserva de processamento da resposta |
| `created_at` | `timestamp with time zone` | não | — | Momento da criação |

Restrições do banco

- `whatsapp_replies_customer_id_fkey` — FOREIGN KEY (customer_id) REFERENCES accounts(id)
- `whatsapp_replies_message_id_fkey` — FOREIGN KEY (message_id) REFERENCES whatsapp_events(message_id)
- `whatsapp_replies_message_id_key` — UNIQUE (message_id)
- `whatsapp_replies_payment_id_fkey` — FOREIGN KEY (payment_id) REFERENCES payments(id)
- `whatsapp_replies_pkey` — PRIMARY KEY (id)

Índices

- `CREATE INDEX idx_whatsapp_reply_work ON public.whatsapp_replies USING btree (status, next_attempt_at)`
- `CREATE UNIQUE INDEX whatsapp_replies_message_id_key ON public.whatsapp_replies USING btree (message_id)`
- `CREATE UNIQUE INDEX whatsapp_replies_pkey ON public.whatsapp_replies USING btree (id)`

## public.whatsapp_sessions

[INFERIDO] Estado persistido da conversa comercial.

| Coluna | Tipo | Aceita nulo | Valor padrão | Como ler |
|---|---|---|---|---|
| `phone_hash` | `varchar(64)` | não | — | Hash de busca do telefone |
| `encrypted_state` | `text` | não | — | Estado cifrado da conversa |
| `updated_at` | `timestamp with time zone` | não | — | Momento da última alteração |

Restrições do banco

- `whatsapp_sessions_pkey` — PRIMARY KEY (phone_hash)

Índices

- `CREATE UNIQUE INDEX whatsapp_sessions_pkey ON public.whatsapp_sessions USING btree (phone_hash)`

## Relações por chave estrangeira

[EXECUTADO] O nome em cada ligação identifica a coluna da tabela filha. O círculo indica vínculo opcional, a barra indica um e a ponta ramificada indica vários. A cardinalidade vem da nulabilidade e da unicidade no catálogo.

```mermaid
erDiagram
    accounts |o--o{ admin_audit_events : "actor_id"
    accounts |o--o{ courier_payouts : "decided_by"
    accounts |o--o{ delivery_tasks : "courier_id"
    accounts |o--o{ platform_requests : "reviewed_by"
    accounts |o--o{ whatsapp_replies : "customer_id"
    accounts ||--o{ account_notifications : "account_id"
    accounts ||--o{ courier_earnings : "courier_id"
    accounts ||--o{ courier_payouts : "courier_id"
    accounts ||--o{ customer_addresses : "account_id"
    accounts ||--o{ customer_orders : "customer_id"
    accounts ||--o{ operation_messages : "sender_id"
    accounts ||--o{ payment_reconciliations : "actor_id"
    accounts ||--o{ platform_requests : "account_id"
    accounts ||--o{ recovery_codes : "account_id"
    accounts ||--o{ reservations : "customer_id"
    accounts ||--o{ stores : "owner_id"
    accounts ||--o{ support_ticket_messages : "sender_id"
    accounts ||--o{ support_tickets : "account_id"
    accounts ||--o| administrator_mfa : "account_id"
    accounts ||--o| whatsapp_bindings : "account_id"
    catalog_items ||--o{ reservations : "catalog_item_id"
    customer_orders |o--o{ operation_messages : "order_id"
    customer_orders |o--o| payments : "order_id"
    customer_orders ||--o{ order_lines : "order_id"
    customer_orders ||--o| delivery_tasks : "order_id"
    delivery_tasks |o--o{ operation_messages : "delivery_task_id"
    delivery_tasks ||--o| courier_earnings : "delivery_id"
    payments |o--o{ whatsapp_replies : "payment_id"
    payments ||--o{ payment_reconciliations : "payment_id"
    reservations |o--o{ operation_messages : "reservation_id"
    reservations |o--o| payments : "reservation_id"
    reservations ||--o| reservation_slots : "reservation_id"
    store_professionals |o--o{ reservation_slots : "professional_id"
    store_professionals |o--o{ reservations : "professional_id"
    stores |o--o{ platform_requests : "store_id"
    stores ||--o{ catalog_items : "store_id"
    stores ||--o{ customer_orders : "store_id"
    stores ||--o{ reservation_slots : "store_id"
    stores ||--o{ reservations : "store_id"
    stores ||--o{ store_cover_submissions : "store_id"
    stores ||--o{ store_professionals : "store_id"
    stores ||--o| marketplace_payment_accounts : "store_id"
    support_tickets ||--o{ support_ticket_messages : "ticket_id"
    whatsapp_events ||--o| whatsapp_replies : "message_id"
```
