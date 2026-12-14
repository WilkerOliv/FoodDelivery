---
status: atual
verificado_em: '2026-12-13'
commit: 78a06473198433cc50446c770d11b0cd505ee6f4
fontes: ["Backend/src/main/resources/db", "scripts/docs/schema.sh", "scripts/docs/modelo.py"]
---

# Catálogo PostgreSQL

[EXECUTADO] 34 tabelas, incluindo o histórico do Flyway. Extração por tbls após aplicar as migrações em banco descartável.

## public.account_notifications

[LIDO] Avisos destinados a uma conta.

| Coluna | Tipo | Aceita nulo |
|---|---|---|
| `id` | `uuid` | não |
| `account_id` | `uuid` | não |
| `title` | `varchar(120)` | não |
| `message` | `varchar(500)` | não |
| `kind` | `varchar(16)` | não |
| `created_at` | `timestamp with time zone` | não |
| `read_at` | `timestamp with time zone` | sim |
| `target_type` | `varchar(30)` | sim |
| `target_id` | `uuid` | sim |

Restrições do banco

- `account_notifications_account_id_fkey` — FOREIGN KEY (account_id) REFERENCES accounts(id) ON DELETE CASCADE
- `account_notifications_pkey` — PRIMARY KEY (id)

## public.accounts

[LIDO] Identidade e perfis de acesso da pessoa.

| Coluna | Tipo | Aceita nulo |
|---|---|---|
| `id` | `uuid` | não |
| `email` | `varchar(254)` | não |
| `name` | `varchar(120)` | não |
| `password_hash` | `varchar(100)` | não |
| `phone` | `varchar(30)` | sim |
| `address_line` | `varchar(250)` | sim |
| `role` | `varchar(20)` | não |
| `active` | `boolean` | não |
| `created_at` | `timestamp with time zone` | não |
| `address_complement` | `varchar(120)` | sim |
| `neighborhood` | `varchar(120)` | sim |
| `city` | `varchar(100)` | sim |
| `state` | `varchar(2)` | sim |
| `postal_code` | `varchar(9)` | sim |
| `operator_application_status` | `varchar(16)` | sim |
| `cpf` | `varchar(11)` | sim |
| `granted_roles` | `varchar(80)` | não |
| `suspended_roles` | `varchar(80)` | não |
| `requested_operator_role` | `varchar(20)` | sim |
| `password_change_required` | `boolean` | não |
| `credential_version` | `integer` | não |
| `phone_verified` | `boolean` | não |

Restrições do banco

- `accounts_email_key` — UNIQUE (email)
- `accounts_pkey` — PRIMARY KEY (id)
- `ck_accounts_role` — CHECK (((role)::text = ANY ((ARRAY['CUSTOMER'::character varying, 'MERCHANT'::character varying, 'COURIER'::character varying, 'ADMIN'::character varying])::text[]))) NOT VALID
- `ck_operator_application_status` — CHECK (((operator_application_status IS NULL) OR ((operator_application_status)::text = ANY ((ARRAY['PENDING'::character varying, 'APPROVED'::character varying, 'REJECTED'::character varying])::text[]))))
- `ck_requested_operator_role` — CHECK (((requested_operator_role IS NULL) OR ((requested_operator_role)::text = ANY ((ARRAY['MERCHANT'::character varying, 'COURIER'::character varying])::text[]))))

## public.admin_audit_events

[LIDO] Histórico das ações administrativas instrumentadas.

| Coluna | Tipo | Aceita nulo |
|---|---|---|
| `id` | `uuid` | não |
| `actor_id` | `uuid` | sim |
| `action` | `varchar(80)` | não |
| `target_type` | `varchar(40)` | não |
| `target_id` | `varchar(80)` | sim |
| `summary` | `varchar(300)` | não |
| `created_at` | `timestamp with time zone` | não |

Restrições do banco

- `admin_audit_events_actor_id_fkey` — FOREIGN KEY (actor_id) REFERENCES accounts(id) ON DELETE SET NULL
- `admin_audit_events_pkey` — PRIMARY KEY (id)

## public.administrator_mfa

[LIDO] Segundo fator e recuperação do acesso administrativo.

| Coluna | Tipo | Aceita nulo |
|---|---|---|
| `account_id` | `uuid` | não |
| `encrypted_secret` | `text` | não |
| `enabled` | `boolean` | não |
| `last_counter` | `bigint` | não |
| `recovery_hashes` | `text` | não |
| `failed_attempts` | `integer` | não |
| `locked_until` | `timestamp with time zone` | sim |
| `updated_at` | `timestamp with time zone` | não |

Restrições do banco

- `administrator_mfa_account_id_fkey` — FOREIGN KEY (account_id) REFERENCES accounts(id)
- `administrator_mfa_pkey` — PRIMARY KEY (account_id)

## public.authentication_rate_windows

[LIDO] Contadores compartilhados para limites por janela de tempo.

| Coluna | Tipo | Aceita nulo |
|---|---|---|
| `bucket_key` | `character(64)` | não |
| `window_id` | `uuid` | não |
| `expires_at` | `timestamp with time zone` | não |
| `attempts` | `integer` | não |

Restrições do banco

- `authentication_rate_windows_attempts_check` — CHECK ((attempts >= 0))
- `authentication_rate_windows_pkey` — PRIMARY KEY (bucket_key)

## public.catalog_items

[LIDO] Produtos e serviços oferecidos pela loja.

| Coluna | Tipo | Aceita nulo |
|---|---|---|
| `id` | `uuid` | não |
| `store_id` | `uuid` | não |
| `name` | `varchar(140)` | não |
| `description` | `varchar(1000)` | sim |
| `price_cents` | `bigint` | não |
| `stock` | `integer` | não |
| `active` | `boolean` | não |
| `service_item` | `boolean` | não |
| `created_at` | `timestamp with time zone` | não |
| `version` | `bigint` | não |
| `pay_after_service` | `boolean` | não |
| `appointment_duration_minutes` | `integer` | não |

Restrições do banco

- `catalog_items_pkey` — PRIMARY KEY (id)
- `catalog_items_price_cents_check` — CHECK ((price_cents >= 0))
- `catalog_items_stock_check` — CHECK ((stock >= 0))
- `catalog_items_store_id_fkey` — FOREIGN KEY (store_id) REFERENCES stores(id)
- `ck_catalog_service_duration` — CHECK (((appointment_duration_minutes >= 5) AND (appointment_duration_minutes <= 480)))

## public.courier_compensation

[LIDO] Valor configurado para remunerar uma entrega.

| Coluna | Tipo | Aceita nulo |
|---|---|---|
| `id` | `integer` | não |
| `configured` | `boolean` | não |
| `amount_cents` | `bigint` | não |
| `updated_at` | `timestamp with time zone` | não |

Restrições do banco

- `courier_compensation_amount_cents_check` — CHECK ((amount_cents >= 0))
- `courier_compensation_id_check` — CHECK ((id = 1))
- `courier_compensation_pkey` — PRIMARY KEY (id)

## public.courier_earnings

[LIDO] Créditos gerados por entregas concluídas.

| Coluna | Tipo | Aceita nulo |
|---|---|---|
| `id` | `uuid` | não |
| `delivery_id` | `uuid` | não |
| `courier_id` | `uuid` | não |
| `amount_cents` | `bigint` | não |
| `created_at` | `timestamp with time zone` | não |

Restrições do banco

- `courier_earnings_amount_cents_check` — CHECK ((amount_cents > 0))
- `courier_earnings_courier_id_fkey` — FOREIGN KEY (courier_id) REFERENCES accounts(id)
- `courier_earnings_delivery_id_fkey` — FOREIGN KEY (delivery_id) REFERENCES delivery_tasks(id)
- `courier_earnings_delivery_id_key` — UNIQUE (delivery_id)
- `courier_earnings_pkey` — PRIMARY KEY (id)

## public.courier_payouts

[LIDO] Solicitações, decisões e comprovantes de repasse.

| Coluna | Tipo | Aceita nulo |
|---|---|---|
| `id` | `uuid` | não |
| `courier_id` | `uuid` | não |
| `amount_cents` | `bigint` | não |
| `destination_cpf` | `varchar(11)` | não |
| `status` | `varchar(20)` | não |
| `request_key` | `uuid` | não |
| `created_at` | `timestamp with time zone` | não |
| `decided_at` | `timestamp with time zone` | sim |
| `paid_at` | `timestamp with time zone` | sim |
| `decided_by` | `uuid` | sim |
| `external_reference` | `varchar(120)` | sim |
| `decision_note` | `varchar(300)` | sim |
| `version` | `bigint` | não |

Restrições do banco

- `ck_courier_payout_status` — CHECK (((status)::text = ANY ((ARRAY['REQUESTED'::character varying, 'APPROVED'::character varying, 'PAID'::character varying, 'REJECTED'::character varying, 'CANCELLED'::character varying])::text[])))
- `courier_payouts_amount_cents_check` — CHECK ((amount_cents > 0))
- `courier_payouts_courier_id_fkey` — FOREIGN KEY (courier_id) REFERENCES accounts(id)
- `courier_payouts_decided_by_fkey` — FOREIGN KEY (decided_by) REFERENCES accounts(id)
- `courier_payouts_external_reference_key` — UNIQUE (external_reference)
- `courier_payouts_pkey` — PRIMARY KEY (id)
- `uk_courier_payout_key` — UNIQUE (courier_id, request_key)

## public.customer_addresses

[LIDO] Endereços salvos pelo cliente.

| Coluna | Tipo | Aceita nulo |
|---|---|---|
| `id` | `uuid` | não |
| `account_id` | `uuid` | não |
| `label` | `varchar(40)` | não |
| `address_line` | `varchar(250)` | não |
| `address_complement` | `varchar(120)` | sim |
| `neighborhood` | `varchar(120)` | não |
| `city` | `varchar(100)` | não |
| `state` | `varchar(2)` | não |
| `postal_code` | `varchar(9)` | não |
| `is_default` | `boolean` | não |

Restrições do banco

- `customer_addresses_account_id_fkey` — FOREIGN KEY (account_id) REFERENCES accounts(id) ON DELETE CASCADE
- `customer_addresses_pkey` — PRIMARY KEY (id)

## public.customer_orders

[LIDO] Pedido com valores e modalidade fixados na compra.

| Coluna | Tipo | Aceita nulo |
|---|---|---|
| `id` | `uuid` | não |
| `customer_id` | `uuid` | não |
| `store_id` | `uuid` | não |
| `status` | `varchar(24)` | não |
| `fulfillment_type` | `varchar(16)` | não |
| `delivery_address` | `varchar(400)` | sim |
| `total_cents` | `bigint` | não |
| `currency` | `varchar(3)` | não |
| `created_at` | `timestamp with time zone` | não |
| `version` | `bigint` | não |
| `subtotal_cents` | `bigint` | não |
| `delivery_fee_cents` | `bigint` | não |
| `customer_note` | `varchar(500)` | sim |
| `cancellation_requested_at` | `timestamp with time zone` | sim |
| `cancellation_request_status` | `varchar(16)` | não |
| `cancellation_request_note` | `varchar(500)` | sim |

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

## public.delivery_tasks

[LIDO] Oferta, responsável e andamento da entrega.

| Coluna | Tipo | Aceita nulo |
|---|---|---|
| `id` | `uuid` | não |
| `order_id` | `uuid` | não |
| `courier_id` | `uuid` | sim |
| `status` | `varchar(20)` | não |
| `created_at` | `timestamp with time zone` | não |
| `version` | `bigint` | não |
| `courier_latitude` | `double precision` | sim |
| `courier_longitude` | `double precision` | sim |
| `location_updated_at` | `timestamp with time zone` | sim |
| `courier_fee_cents` | `bigint` | sim |

Restrições do banco

- `ck_delivery_tasks_status` — CHECK (((status)::text = ANY ((ARRAY['OFFERED'::character varying, 'ASSIGNED'::character varying, 'PICKED_UP'::character varying, 'IN_TRANSIT'::character varying, 'DELIVERED'::character varying, 'CANCELLED'::character varying])::text[]))) NOT VALID
- `delivery_tasks_courier_fee_cents_check` — CHECK ((courier_fee_cents >= 0))
- `delivery_tasks_courier_id_fkey` — FOREIGN KEY (courier_id) REFERENCES accounts(id)
- `delivery_tasks_order_id_fkey` — FOREIGN KEY (order_id) REFERENCES customer_orders(id)
- `delivery_tasks_order_id_key` — UNIQUE (order_id)
- `delivery_tasks_pkey` — PRIMARY KEY (id)

## public.flyway_schema_history

[LIDO] Controle das migrações aplicadas pelo Flyway.

| Coluna | Tipo | Aceita nulo |
|---|---|---|
| `installed_rank` | `integer` | não |
| `version` | `varchar(50)` | sim |
| `description` | `varchar(200)` | não |
| `type` | `varchar(20)` | não |
| `script` | `varchar(1000)` | não |
| `checksum` | `integer` | sim |
| `installed_by` | `varchar(100)` | não |
| `installed_on` | `timestamp without time zone` | não |
| `execution_time` | `integer` | não |
| `success` | `boolean` | não |

Restrições do banco

- `flyway_schema_history_pk` — PRIMARY KEY (installed_rank)

## public.marketplace_payment_accounts

[LIDO] Vínculo da loja com a conta de recebimento.

| Coluna | Tipo | Aceita nulo |
|---|---|---|
| `id` | `uuid` | não |
| `store_id` | `uuid` | não |
| `mp_user_id` | `varchar(80)` | sim |
| `access_token_encrypted` | `varchar(2048)` | sim |
| `refresh_token_encrypted` | `varchar(2048)` | sim |
| `token_expires_at` | `timestamp with time zone` | sim |
| `oauth_state_hash` | `varchar(128)` | sim |
| `oauth_state_expires_at` | `timestamp with time zone` | sim |
| `oauth_code_verifier_encrypted` | `varchar(256)` | sim |
| `created_at` | `timestamp with time zone` | não |
| `updated_at` | `timestamp with time zone` | não |

Restrições do banco

- `marketplace_payment_accounts_pkey` — PRIMARY KEY (id)
- `marketplace_payment_accounts_store_id_fkey` — FOREIGN KEY (store_id) REFERENCES stores(id) ON DELETE CASCADE
- `marketplace_payment_accounts_store_id_key` — UNIQUE (store_id)

## public.operation_messages

[LIDO] Conversa entre participantes de uma operação.

| Coluna | Tipo | Aceita nulo |
|---|---|---|
| `id` | `uuid` | não |
| `order_id` | `uuid` | sim |
| `reservation_id` | `uuid` | sim |
| `delivery_task_id` | `uuid` | sim |
| `sender_id` | `uuid` | não |
| `body` | `varchar(1000)` | não |
| `created_at` | `timestamp with time zone` | não |

Restrições do banco

- `ck_operation_message_body` — CHECK ((length(TRIM(BOTH FROM body)) > 0))
- `ck_operation_message_single_parent` — CHECK (((( CASE     WHEN (order_id IS NULL) THEN 0     ELSE 1 END + CASE     WHEN (reservation_id IS NULL) THEN 0     ELSE 1 END) + CASE     WHEN (delivery_task_id IS NULL) THEN 0     ELSE 1 END) = 1))
- `operation_messages_delivery_task_id_fkey` — FOREIGN KEY (delivery_task_id) REFERENCES delivery_tasks(id) ON DELETE CASCADE
- `operation_messages_order_id_fkey` — FOREIGN KEY (order_id) REFERENCES customer_orders(id) ON DELETE CASCADE
- `operation_messages_pkey` — PRIMARY KEY (id)
- `operation_messages_reservation_id_fkey` — FOREIGN KEY (reservation_id) REFERENCES reservations(id) ON DELETE CASCADE
- `operation_messages_sender_id_fkey` — FOREIGN KEY (sender_id) REFERENCES accounts(id)

## public.order_lines

[LIDO] Itens e preços preservados no pedido.

| Coluna | Tipo | Aceita nulo |
|---|---|---|
| `order_id` | `uuid` | não |
| `catalog_item_id` | `uuid` | não |
| `name` | `varchar(140)` | não |
| `quantity` | `integer` | não |
| `unit_price_cents` | `bigint` | não |

Restrições do banco

- `order_lines_order_id_fkey` — FOREIGN KEY (order_id) REFERENCES customer_orders(id) ON DELETE CASCADE
- `order_lines_quantity_check` — CHECK ((quantity > 0))
- `order_lines_unit_price_cents_check` — CHECK ((unit_price_cents >= 0))

## public.payment_reconciliations

[LIDO] Resultado da conferência financeira com o provedor.

| Coluna | Tipo | Aceita nulo |
|---|---|---|
| `id` | `uuid` | não |
| `payment_id` | `uuid` | não |
| `actor_id` | `uuid` | não |
| `result` | `varchar(24)` | não |
| `provider_status` | `varchar(40)` | sim |
| `summary` | `varchar(300)` | não |
| `created_at` | `timestamp with time zone` | não |

Restrições do banco

- `payment_reconciliations_actor_id_fkey` — FOREIGN KEY (actor_id) REFERENCES accounts(id)
- `payment_reconciliations_payment_id_fkey` — FOREIGN KEY (payment_id) REFERENCES payments(id)
- `payment_reconciliations_pkey` — PRIMARY KEY (id)

## public.payments

[LIDO] Valor, estado e identificadores financeiros de pedido ou reserva.

| Coluna | Tipo | Aceita nulo |
|---|---|---|
| `id` | `uuid` | não |
| `order_id` | `uuid` | sim |
| `amount_cents` | `bigint` | não |
| `status` | `varchar(20)` | não |
| `provider_reference` | `varchar(120)` | sim |
| `version` | `bigint` | não |
| `reservation_id` | `uuid` | sim |
| `provider_preference_id` | `varchar(120)` | sim |
| `checkout_url` | `varchar(1000)` | sim |
| `refund_idempotency_key` | `uuid` | sim |
| `refund_provider_reference` | `varchar(120)` | sim |
| `refund_attempts` | `integer` | não |
| `last_refund_attempt_at` | `timestamp with time zone` | sim |
| `refund_last_error` | `varchar(300)` | sim |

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

## public.platform_requests

[LIDO] Solicitações sujeitas a decisão administrativa.

| Coluna | Tipo | Aceita nulo |
|---|---|---|
| `id` | `uuid` | não |
| `account_id` | `uuid` | não |
| `request_type` | `varchar(16)` | não |
| `status` | `varchar(16)` | não |
| `requested_role` | `varchar(20)` | sim |
| `city` | `varchar(100)` | sim |
| `state` | `varchar(2)` | sim |
| `postal_code` | `varchar(9)` | sim |
| `store_id` | `uuid` | sim |
| `review_note` | `varchar(500)` | sim |
| `reviewed_by` | `uuid` | sim |
| `created_at` | `timestamp with time zone` | não |
| `reviewed_at` | `timestamp with time zone` | sim |

Restrições do banco

- `platform_requests_account_id_fkey` — FOREIGN KEY (account_id) REFERENCES accounts(id)
- `platform_requests_pkey` — PRIMARY KEY (id)
- `platform_requests_reviewed_by_fkey` — FOREIGN KEY (reviewed_by) REFERENCES accounts(id)
- `platform_requests_store_id_fkey` — FOREIGN KEY (store_id) REFERENCES stores(id)

## public.private_settings

[LIDO] Configurações privadas da plataforma.

| Coluna | Tipo | Aceita nulo |
|---|---|---|
| `setting_key` | `varchar(100)` | não |
| `encrypted_value` | `text` | não |
| `updated_at` | `timestamp with time zone` | não |

Restrições do banco

- `private_settings_pkey` — PRIMARY KEY (setting_key)

## public.recovery_codes

[LIDO] Desafios de verificação com validade e limites de tentativas.

| Coluna | Tipo | Aceita nulo |
|---|---|---|
| `id` | `uuid` | não |
| `account_id` | `uuid` | não |
| `purpose` | `varchar(24)` | não |
| `channel` | `varchar(16)` | não |
| `code_hash` | `varchar(100)` | não |
| `created_at` | `timestamp with time zone` | não |
| `expires_at` | `timestamp with time zone` | não |
| `next_allowed_at` | `timestamp with time zone` | não |
| `attempts` | `integer` | não |
| `consumed_at` | `timestamp with time zone` | sim |

Restrições do banco

- `recovery_codes_account_id_fkey` — FOREIGN KEY (account_id) REFERENCES accounts(id) ON DELETE CASCADE
- `recovery_codes_pkey` — PRIMARY KEY (id)

## public.reservation_slots

[LIDO] Ocupação dos recursos da agenda.

| Coluna | Tipo | Aceita nulo |
|---|---|---|
| `id` | `uuid` | não |
| `store_id` | `uuid` | não |
| `reservation_id` | `uuid` | não |
| `starts_at` | `timestamp with time zone` | não |
| `professional_id` | `uuid` | sim |
| `slot_key` | `uuid` | não |
| `ends_at` | `timestamp with time zone` | não |

Restrições do banco

- `reservation_slots_pkey` — PRIMARY KEY (id)
- `reservation_slots_professional_id_fkey` — FOREIGN KEY (professional_id) REFERENCES store_professionals(id) ON DELETE SET NULL
- `reservation_slots_reservation_id_fkey` — FOREIGN KEY (reservation_id) REFERENCES reservations(id) ON DELETE CASCADE
- `reservation_slots_reservation_id_key` — UNIQUE (reservation_id)
- `reservation_slots_store_id_fkey` — FOREIGN KEY (store_id) REFERENCES stores(id) ON DELETE CASCADE
- `uk_reservation_resource_start` — UNIQUE (store_id, slot_key, starts_at)

## public.reservations

[LIDO] Serviço, intervalo e andamento do atendimento reservado.

| Coluna | Tipo | Aceita nulo |
|---|---|---|
| `id` | `uuid` | não |
| `store_id` | `uuid` | não |
| `customer_id` | `uuid` | não |
| `starts_at` | `timestamp with time zone` | não |
| `service_name` | `varchar(140)` | não |
| `catalog_item_id` | `uuid` | não |
| `amount_cents` | `bigint` | não |
| `status` | `varchar(20)` | não |
| `created_at` | `timestamp with time zone` | não |
| `version` | `bigint` | não |
| `customer_note` | `varchar(500)` | sim |
| `pay_after_service` | `boolean` | não |
| `professional_id` | `uuid` | sim |
| `ends_at` | `timestamp with time zone` | não |
| `cancellation_requested_at` | `timestamp with time zone` | sim |
| `cancellation_request_status` | `varchar(16)` | não |
| `cancellation_request_note` | `varchar(500)` | sim |
| `operating_hours_override` | `boolean` | não |
| `operating_hours_notice` | `varchar(500)` | sim |
| `operating_hours_changed_at` | `timestamp with time zone` | sim |

Restrições do banco

- `ck_reservations_status` — CHECK (((status)::text = ANY ((ARRAY['PENDING_PAYMENT'::character varying, 'CONFIRMED'::character varying, 'IN_SERVICE'::character varying, 'COMPLETED'::character varying, 'CANCELLED'::character varying, 'NO_SHOW'::character varying])::text[]))) NOT VALID
- `reservations_amount_cents_check` — CHECK ((amount_cents > 0))
- `reservations_catalog_item_id_fkey` — FOREIGN KEY (catalog_item_id) REFERENCES catalog_items(id)
- `reservations_customer_id_fkey` — FOREIGN KEY (customer_id) REFERENCES accounts(id)
- `reservations_pkey` — PRIMARY KEY (id)
- `reservations_professional_id_fkey` — FOREIGN KEY (professional_id) REFERENCES store_professionals(id) ON DELETE SET NULL
- `reservations_store_id_fkey` — FOREIGN KEY (store_id) REFERENCES stores(id)

## public.service_cities

[LIDO] Municípios cadastrados para a cobertura do catálogo.

| Coluna | Tipo | Aceita nulo |
|---|---|---|
| `id` | `uuid` | não |
| `city` | `varchar(100)` | não |
| `state` | `varchar(2)` | não |
| `postal_code` | `varchar(9)` | sim |
| `enabled` | `boolean` | não |
| `created_at` | `timestamp with time zone` | não |

Restrições do banco

- `service_cities_city_state_key` — UNIQUE (city, state)
- `service_cities_pkey` — PRIMARY KEY (id)

## public.store_categories

[LIDO] Categorias comerciais cadastradas pela administração.

| Coluna | Tipo | Aceita nulo |
|---|---|---|
| `id` | `uuid` | não |
| `slug` | `varchar(100)` | não |
| `name` | `varchar(60)` | não |
| `emoji` | `varchar(16)` | não |
| `created_at` | `timestamp with time zone` | não |

Restrições do banco

- `store_categories_name_key` — UNIQUE (name)
- `store_categories_pkey` — PRIMARY KEY (id)
- `store_categories_slug_key` — UNIQUE (slug)

## public.store_cover_submissions

[LIDO] Imagens submetidas e decisão de moderação.

| Coluna | Tipo | Aceita nulo |
|---|---|---|
| `id` | `uuid` | não |
| `store_id` | `uuid` | não |
| `file_name` | `varchar(80)` | não |
| `status` | `varchar(16)` | não |
| `review_note` | `varchar(500)` | sim |
| `created_at` | `timestamp with time zone` | não |
| `reviewed_at` | `timestamp with time zone` | sim |
| `reviewed_by` | `uuid` | sim |
| `version` | `bigint` | não |

Restrições do banco

- `ck_store_cover_status` — CHECK (((status)::text = ANY ((ARRAY['PENDING'::character varying, 'APPROVED'::character varying, 'REJECTED'::character varying, 'SUPERSEDED'::character varying])::text[])))
- `store_cover_submissions_file_name_key` — UNIQUE (file_name)
- `store_cover_submissions_pkey` — PRIMARY KEY (id)
- `store_cover_submissions_store_id_fkey` — FOREIGN KEY (store_id) REFERENCES stores(id)

## public.store_professionals

[LIDO] Profissionais que podem receber agendamentos.

| Coluna | Tipo | Aceita nulo |
|---|---|---|
| `id` | `uuid` | não |
| `store_id` | `uuid` | não |
| `name` | `varchar(100)` | não |
| `active` | `boolean` | não |
| `operating_hours_enabled` | `boolean` | não |
| `weekly_hours_json` | `text` | não |
| `hours_exceptions_json` | `text` | não |

Restrições do banco

- `store_professionals_pkey` — PRIMARY KEY (id)
- `store_professionals_store_id_fkey` — FOREIGN KEY (store_id) REFERENCES stores(id) ON DELETE CASCADE
- `uk_store_professional_name` — UNIQUE (store_id, name)

## public.stores

[LIDO] Estabelecimento, titular, publicação e regras de atendimento.

| Coluna | Tipo | Aceita nulo |
|---|---|---|
| `id` | `uuid` | não |
| `owner_id` | `uuid` | não |
| `name` | `varchar(140)` | não |
| `description` | `varchar(1000)` | sim |
| `address` | `varchar(250)` | não |
| `category` | `varchar(60)` | não |
| `active` | `boolean` | não |
| `approved` | `boolean` | não |
| `timezone` | `varchar(80)` | não |
| `created_at` | `timestamp with time zone` | não |
| `marketplace_fee_bps` | `integer` | não |
| `delivery_fee_cents` | `bigint` | não |
| `cover_image_url` | `varchar(255)` | sim |
| `city` | `varchar(100)` | sim |
| `state` | `varchar(2)` | sim |
| `cnpj` | `varchar(14)` | sim |
| `operating_hours_enabled` | `boolean` | não |
| `weekly_hours_json` | `text` | não |
| `hours_exceptions_json` | `text` | não |
| `latitude` | `double precision` | sim |
| `longitude` | `double precision` | sim |
| `delivery_enabled` | `boolean` | não |
| `pickup_enabled` | `boolean` | não |
| `in_person_enabled` | `boolean` | não |
| `booking_notice_minutes` | `integer` | não |
| `booking_step_minutes` | `integer` | não |
| `automatic_cancellation_notice_minutes` | `integer` | não |

Restrições do banco

- `ck_store_fulfillment` — CHECK ((delivery_enabled OR pickup_enabled OR in_person_enabled))
- `stores_delivery_fee_cents_check` — CHECK (((delivery_fee_cents >= 0) AND (delivery_fee_cents <= 100000)))
- `stores_marketplace_fee_bps_check` — CHECK (((marketplace_fee_bps >= 0) AND (marketplace_fee_bps <= 5000)))
- `stores_owner_id_fkey` — FOREIGN KEY (owner_id) REFERENCES accounts(id)
- `stores_pkey` — PRIMARY KEY (id)

## public.support_ticket_messages

[LIDO] Mensagens que compõem um chamado.

| Coluna | Tipo | Aceita nulo |
|---|---|---|
| `id` | `uuid` | não |
| `ticket_id` | `uuid` | não |
| `sender_id` | `uuid` | não |
| `body` | `varchar(2000)` | não |
| `created_at` | `timestamp with time zone` | não |

Restrições do banco

- `support_ticket_messages_pkey` — PRIMARY KEY (id)
- `support_ticket_messages_sender_id_fkey` — FOREIGN KEY (sender_id) REFERENCES accounts(id)
- `support_ticket_messages_ticket_id_fkey` — FOREIGN KEY (ticket_id) REFERENCES support_tickets(id) ON DELETE CASCADE

## public.support_tickets

[LIDO] Chamado, solicitante e estado do atendimento.

| Coluna | Tipo | Aceita nulo |
|---|---|---|
| `id` | `uuid` | não |
| `account_id` | `uuid` | não |
| `subject` | `varchar(140)` | não |
| `category` | `varchar(30)` | não |
| `status` | `varchar(20)` | não |
| `created_at` | `timestamp with time zone` | não |
| `updated_at` | `timestamp with time zone` | não |

Restrições do banco

- `ck_support_tickets_status` — CHECK (((status)::text = ANY ((ARRAY['OPEN'::character varying, 'IN_PROGRESS'::character varying, 'CLOSED'::character varying])::text[]))) NOT VALID
- `support_tickets_account_id_fkey` — FOREIGN KEY (account_id) REFERENCES accounts(id)
- `support_tickets_pkey` — PRIMARY KEY (id)

## public.whatsapp_bindings

[LIDO] Vínculo de uma identidade do WhatsApp a uma conta.

| Coluna | Tipo | Aceita nulo |
|---|---|---|
| `phone_hash` | `varchar(64)` | não |
| `account_id` | `uuid` | não |
| `credential_version` | `integer` | não |
| `created_at` | `timestamp with time zone` | não |

Restrições do banco

- `whatsapp_bindings_account_id_fkey` — FOREIGN KEY (account_id) REFERENCES accounts(id)
- `whatsapp_bindings_account_id_key` — UNIQUE (account_id)
- `whatsapp_bindings_pkey` — PRIMARY KEY (phone_hash)

## public.whatsapp_events

[LIDO] Eventos recebidos para processamento e deduplicação.

| Coluna | Tipo | Aceita nulo |
|---|---|---|
| `message_id` | `varchar(200)` | não |
| `phone_hash` | `varchar(64)` | não |
| `encrypted_phone` | `text` | não |
| `encrypted_text` | `text` | não |
| `created_at` | `timestamp with time zone` | não |
| `status` | `varchar(20)` | não |
| `attempts` | `integer` | não |

Restrições do banco

- `whatsapp_events_pkey` — PRIMARY KEY (message_id)

## public.whatsapp_replies

[LIDO] Fila de respostas ao canal.

| Coluna | Tipo | Aceita nulo |
|---|---|---|
| `id` | `uuid` | não |
| `message_id` | `varchar(200)` | não |
| `encrypted_phone` | `text` | não |
| `encrypted_text` | `text` | não |
| `payment_id` | `uuid` | sim |
| `customer_id` | `uuid` | sim |
| `status` | `varchar(20)` | não |
| `attempts` | `integer` | não |
| `next_attempt_at` | `timestamp with time zone` | não |
| `lease_id` | `uuid` | sim |
| `created_at` | `timestamp with time zone` | não |

Restrições do banco

- `whatsapp_replies_customer_id_fkey` — FOREIGN KEY (customer_id) REFERENCES accounts(id)
- `whatsapp_replies_message_id_fkey` — FOREIGN KEY (message_id) REFERENCES whatsapp_events(message_id)
- `whatsapp_replies_message_id_key` — UNIQUE (message_id)
- `whatsapp_replies_payment_id_fkey` — FOREIGN KEY (payment_id) REFERENCES payments(id)
- `whatsapp_replies_pkey` — PRIMARY KEY (id)

## public.whatsapp_sessions

[LIDO] Estado persistido da conversa comercial.

| Coluna | Tipo | Aceita nulo |
|---|---|---|
| `phone_hash` | `varchar(64)` | não |
| `encrypted_state` | `text` | não |
| `updated_at` | `timestamp with time zone` | não |

Restrições do banco

- `whatsapp_sessions_pkey` — PRIMARY KEY (phone_hash)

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
