---
status: atual
verificado_em: '2026-12-13'
commit: 78a06473198433cc50446c770d11b0cd505ee6f4
fontes: ["Backend/src/main", "Frontend/src", "deploy/Caddyfile.persistente", "deploy/persistente.py", "render.yaml"]
---

# Arquitetura

[LIDO render.yaml:5] O piloto empacota a interface e a API na mesma origem. O navegador conversa com o proxy Caddy. Ele serve os arquivos públicos e encaminha a API ao processo Java. O processo Java usa PostgreSQL para registros de negócio e um bucket privado para as imagens. [Blueprint](../render.yaml) · [Inicialização](../deploy/persistente.py#L70) · [Proxy](../deploy/Caddyfile.persistente).

## Contexto

```mermaid
flowchart LR
    Cliente --> Site[FoodDelivery]
    Vendedor --> Site
    Entregador --> Site
    Administrador --> Site
    Site --> MP[Mercado Pago]
    Site --> Canais[SMTP e WhatsApp quando configurados]
    MP -->|evento de pagamento| Site
```

## Processos e fronteiras

```mermaid
flowchart LR
    Navegador -->|HTTPS| Caddy
    Caddy -->|arquivos| Front[HTML e módulos JS]
    Caddy -->|API| Java[Spring Boot]
    Java --> Banco[(PostgreSQL)]
    Java --> Imagens[Bucket privado]
    Java --> Provedor[Checkout e notificações externas]
```

[LIDO main.js:640] O cliente pode escolher quantidades e modalidade. O servidor relê os itens e calcula o total antes de reservar estoque. Uma resposta do navegador não decide o estado financeiro. [Criação de pedido](../Backend/src/main/java/br/com/fooddelivery/orders/OrderService.java#L19) · [Confirmação](../Backend/src/main/java/br/com/fooddelivery/payments/PaymentService.java#L17).

[EXECUTADO] Consulte os [grafos de dependências medidos](Grafos.md), o [índice de pacotes e telas](Modulos.md) e o [caminho do clique ao banco](Jornadas.md).
