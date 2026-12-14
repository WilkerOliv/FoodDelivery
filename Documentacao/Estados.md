---
status: atual
verificado_em: '2026-12-13'
commit: 78a06473198433cc50446c770d11b0cd505ee6f4
fontes: ["Backend/src/main/java/br/com/fooddelivery/orders", "Backend/src/main/java/br/com/fooddelivery/payments", "Backend/src/main/java/br/com/fooddelivery/reservations", "Backend/src/main/java/br/com/fooddelivery/delivery", "Backend/src/main/java/br/com/fooddelivery/finance", "scripts/docs/EstadosDocTest.java"]
---

# Como ler os estados

[LIDO Order.java:40] O pedido registra o trabalho da loja, o pagamento registra o dinheiro, e a entrega registra a corrida. O mesmo pedido pode estar cancelado enquanto o estorno continua em processamento. [Pedido](../Backend/src/main/java/br/com/fooddelivery/orders/Order.java#L40) · [Pagamento](../Backend/src/main/java/br/com/fooddelivery/payments/PaymentService.java#L24).

## Pedido

```mermaid
stateDiagram-v2
    AWAITING_PAYMENT --> AWAITING_ACCEPTANCE
    AWAITING_PAYMENT --> CANCELLED
    AWAITING_ACCEPTANCE --> ACCEPTED
    AWAITING_ACCEPTANCE --> REJECTED
    AWAITING_ACCEPTANCE --> CANCELLED
    ACCEPTED --> PREPARING
    ACCEPTED --> CANCELLED
    PREPARING --> READY
    PREPARING --> CANCELLED
    READY --> COMPLETED
    READY --> CANCELLED
```

## Pagamento

[LIDO Payment.java:37] A aprovação tardia depois da falha pode iniciar o estorno ao encontrar o pedido cancelado. [Regras financeiras](../Backend/src/main/java/br/com/fooddelivery/payments/Payment.java#L37).

```mermaid
stateDiagram-v2
    PENDING --> PAID
    PENDING --> FAILED
    FAILED --> PAID
    FAILED --> PENDING
    PAID --> REFUND_PENDING
    REFUND_PENDING --> REFUND_REVIEW
    REFUND_PENDING --> REFUNDED
    REFUND_REVIEW --> REFUNDED
```

## Reserva

[LIDO Reservation.java:53] Reservas com pagamento posterior já nascem confirmadas. [Agendamento](../Backend/src/main/java/br/com/fooddelivery/reservations/Reservation.java#L36).

```mermaid
stateDiagram-v2
    PENDING_PAYMENT --> CONFIRMED
    PENDING_PAYMENT --> CANCELLED
    CONFIRMED --> IN_SERVICE
    CONFIRMED --> NO_SHOW
    CONFIRMED --> CANCELLED
    IN_SERVICE --> COMPLETED
    IN_SERVICE --> CANCELLED
```

## Entrega

[LIDO DeliveryTask.java:27] Depois da coleta, a tarefa sai do fluxo de cancelamento comum. [Entrega](../Backend/src/main/java/br/com/fooddelivery/delivery/DeliveryTask.java#L27).

```mermaid
stateDiagram-v2
    OFFERED --> ASSIGNED
    OFFERED --> CANCELLED
    ASSIGNED --> CANCELLED
    ASSIGNED --> PICKED_UP
    PICKED_UP --> IN_TRANSIT
    IN_TRANSIT --> DELIVERED
```

## Repasse

[LIDO CourierPayout.java:26] A aprovação da administração reserva o valor. O registro do comprovante externo é uma etapa separada. [Repasse](../Backend/src/main/java/br/com/fooddelivery/finance/CourierPayout.java#L26).

```mermaid
stateDiagram-v2
    REQUESTED --> APPROVED
    REQUESTED --> REJECTED
    REQUESTED --> CANCELLED
    APPROVED --> PAID
```
