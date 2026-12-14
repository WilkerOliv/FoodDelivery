---
status: atual
verificado_em: '2026-12-13'
commit: 78a06473198433cc50446c770d11b0cd505ee6f4
fontes: ["Backend/src/main/java/br/com/fooddelivery/orders", "Backend/src/main/java/br/com/fooddelivery/payments", "Backend/src/main/java/br/com/fooddelivery/reservations", "Backend/src/main/java/br/com/fooddelivery/finance", "Backend/pom.xml"]
---

# Glossário e mudanças

| Termo | Significado no projeto | Fonte |
|---|---|---|
| Preferência | Solicitação enviada ao Mercado Pago para abrir o checkout de um pagamento | [LIDO MercadoPagoCheckoutService.java:73](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoCheckoutService.java#L73) |
| Webhook | Chamada recebida do provedor que desencadeia a verificação do pagamento | [LIDO MercadoPagoWebhookController.java:43](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoWebhookController.java#L43) |
| Slot | Registro que ocupa uma faixa de horário para um recurso da loja | [LIDO ReservationController.java:98](../Backend/src/main/java/br/com/fooddelivery/reservations/ReservationController.java#L98) |
| Repasse | Valor que o entregador solicita após ganhar créditos pelas entregas | [LIDO CourierFinanceService.java:37](../Backend/src/main/java/br/com/fooddelivery/finance/CourierFinanceService.java#L37) |

## Marcos por revisão

[EXECUTADO] Em `git log --oneline`, a revisão `ae075de` migra a API para Boot 4 com Java 21. A revisão `c8e240d` adiciona a conferência de domínios e totais do banco. A revisão `381a14b` integra a separação da identidade do comprador no checkout fictício. São marcos de código; a [matriz comercial](Prontidao_Producao.md) acompanha a evidência operacional.
