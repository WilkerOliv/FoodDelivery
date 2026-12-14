---
status: atual
verificado_em: '2026-12-13'
commit: 78a06473198433cc50446c770d11b0cd505ee6f4
fontes: ["Backend/src/main/java/br/com/fooddelivery/config", "Backend/src/main/java/br/com/fooddelivery/payments", "Backend/src/main/java/br/com/fooddelivery/identity", "Backend/src/main/java/br/com/fooddelivery/settings", "deploy"]
---

# O que protege cada fronteira

| Situação | Controle no código | Risco que precisa de verificação operacional |
|---|---|---|
| Conta perde acesso durante uma sessão | A validação do token relê conta ativa, papéis e versão da credencial. [LIDO SecurityConfig.java:93](../Backend/src/main/java/br/com/fooddelivery/config/SecurityConfig.java#L93) | Verificar revogação nos perfis publicados |
| Uma pessoa tenta alterar pedido de outra loja | A transição exige que a conta autenticada seja dona da loja. [LIDO OrderService.java:35](../Backend/src/main/java/br/com/fooddelivery/orders/OrderService.java#L35) | A mesma regra precisa de cobertura por operação |
| Tentativas repetidas de login | Cotas por conta e origem, com endereço selecionado pelo proxy confiável. [LIDO AuthenticationRateLimitFilter.java:111](../Backend/src/main/java/br/com/fooddelivery/config/AuthenticationRateLimitFilter.java#L111) | Medir a separação entre redes no piloto |
| Evento de pagamento incorreto | A API verifica assinatura e dados da transação antes de alterar o pagamento. [LIDO MercadoPagoWebhookController.java:43](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoWebhookController.java#L43) | Homologar aprovação, atraso, repetição e estorno no provedor |
| Perda do banco ou da chave | O pacote de backup usa age. Configurações privadas usam chave distinta em AES-GCM com contexto. [LIDO PrivateCipher.java:17](../Backend/src/main/java/br/com/fooddelivery/settings/PrivateCipher.java#L17) | Restaurar banco, imagens e chaves em destino isolado e medir o tempo |
| Acesso indevido a uma capa pendente | A rota privada verifica o acesso antes de ler o objeto. [LIDO StoreAssetController.java:88](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreAssetController.java#L88) | Conferir o bucket privado e a moderação na publicação |

[EXECUTADO] A [política de comunicação de incidentes](../SECURITY.md) indica o canal de relato. A [matriz de prontidão](Prontidao_Producao.md) reúne as verificações externas pendentes.
