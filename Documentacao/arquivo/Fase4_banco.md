---
status: histórico
verificado_em: '2026-12-13'
commit: 78a06473198433cc50446c770d11b0cd505ee6f4
fontes: ["scripts/auditar_docs.py"]
---

> Retrato de 30/11/2026. Não descreve o estado atual. Estado atual: [prontidão](../Prontidao_Producao.md).

# Integridade do banco — 30/11/2026

[EXECUTADO] Contagem exata em uma consulta de leitura ao schema fooddelivery da homologação, com COUNT(*) por tabela. Há registros. Sua natureza real ou sintética não pode ser inferida das contagens. Nenhum dado pessoal foi consultado. Última versão aplicada segundo flyway_schema_history: V31.

| Tabela | Linhas |
|---|---:|
| account_notifications | 0 |
| accounts | 1 |
| admin_audit_events | 0 |
| administrator_mfa | 0 |
| catalog_items | 0 |
| courier_compensation | 1 |
| courier_earnings | 0 |
| courier_payouts | 0 |
| customer_addresses | 0 |
| customer_orders | 0 |
| delivery_tasks | 0 |
| flyway_schema_history | 31 |
| marketplace_payment_accounts | 0 |
| operation_messages | 0 |
| order_lines | 0 |
| payment_reconciliations | 0 |
| payments | 0 |
| platform_requests | 0 |
| private_settings | 0 |
| recovery_codes | 0 |
| reservation_slots | 0 |
| reservations | 0 |
| service_cities | 0 |
| store_categories | 0 |
| store_cover_submissions | 0 |
| store_professionals | 0 |
| stores | 0 |
| support_ticket_messages | 0 |
| support_tickets | 0 |
| whatsapp_bindings | 0 |
| whatsapp_events | 0 |
| whatsapp_replies | 0 |
| whatsapp_sessions | 0 |

[EXECUTADO] A consulta por duplicidades encontrou zero grupos de e-mails equivalentes após lower(), zero referências repetidas de pagamento e zero de estorno. As comparações de totais e de valores de pagamentos retornaram zero divergências. As tabelas financeiras estavam vazias.

[LIDO Backend/src/main/java/br/com/fooddelivery/orders/Order.java:30] O total usa a soma exata do subtotal e do frete. OrderService.java:29–31 congela a taxa da loja apenas para entrega. WhatsAppCommerce.java:57 chama o mesmo serviço. Payment.java:27–28 copia o total do pedido ou o valor da reserva. O CHECK cobre o total na linha do pedido. A comparação entre pagamento e alvo requer JOIN.

[LIDO Backend/src/main/java/br/com/fooddelivery/orders/OrderService.java:23] A implementação serializa compras pelo bloqueio da loja e reserva estoque na entidade. CatalogItem.java:60 decrementa o saldo. A concorrência pela última unidade tem teste em PostgresConcurrencyIT. O profissional possui flag active e pode ser reativado; StoreProfessional.java:22. Desativação e exclusão definitiva precisam de semânticas distintas antes de permitir reutilizar nomes.

[EXECUTADO] Advisors de segurança: lista vazia na consulta. Advisors de desempenho: indicações de FK sem cobertura, ausência de chave primária e índices sem uso observado. A consulta direta ao catálogo identificou as FKs abaixo sem índice completo com prefixo adequado.

| Tabela | Coluna |
|---|---|
| admin_audit_events | actor_id |
| courier_payouts | decided_by |
| customer_orders | store_id |
| operation_messages | sender_id |
| order_lines | order_id |
| payment_reconciliations | actor_id |
| platform_requests | reviewed_by |
| platform_requests | store_id |
| reservation_slots | professional_id |
| reservations | catalog_item_id |
| reservations | professional_id |
| support_ticket_messages | sender_id |
| whatsapp_replies | customer_id |
| whatsapp_replies | payment_id |

[EXECUTADO] pg_available_extensions listou btree_gist, pg_stat_statements e pgaudit. Disponibilidade para instalação não prova privilégio do migrador ou ativação.

[LIDO Backend/src/main/resources/db/migration-postgres/V33__order_totals_and_domains.sql:1] O PostgreSQL limita a espera pela trava a três segundos e verifica novas gravações desde a criação dos CHECKs NOT VALID. No H2 de desenvolvimento, a V33 aplica as mesmas expressões sem a implantação em duas etapas. A restrição de repasse já existe em V27. Os checks podem ser removidos individualmente em migração compensatória por nome, preservando dados e o histórico do Flyway.

[NÃO VERIFICADO] Antes de validar na homologação, execute a consulta de invariantes em leitura, corrija cada divergência conforme o histórico do negócio e repita a consulta. Uma validação posterior deve usar ALTER TABLE … VALIDATE CONSTRAINT para cada restrição da V33. A validação e a publicação exigem uma janela própria.

[NÃO VERIFICADO] Ainda faltam prova de compatibilidade N−1, carga representativa e planos antes/depois, restrições de identificação e sobreposição, papéis e RLS, criptografia de dados pessoais, retenção aprovada, históricos e razão financeira. O teste local de restauração não equivale ao ensaio externo da operação.

[EXECUTADO] python3 scripts/test_postgres.py --major 16 e --major 17 aprovaram concorrência, testes de catálogo, backup e restauração em ambas as versões. mvn -B -f Backend/pom.xml clean test registrou 151 testes, zero falhas, erros ou ignorados em 16,289 s no conjunto padrão. A consulta deploy/postgres/check-invariants.sql retornou zero linhas na homologação com o search_path fooddelivery. Alerta operacional ainda pendente.
