---
status: atual
verificado_em: '2026-12-13'
commit: 78a06473198433cc50446c770d11b0cd505ee6f4
fontes: ["Backend/src/main/java/br/com/fooddelivery/", "Frontend/src", "scripts/docs/grafos.py"]
---

# Dependências internas

[EXECUTADO] Cada seta indica que a origem referencia o destino. O JDK lê o bytecode compilado. Madge lê os imports JavaScript. A chamada HTTP entre processos aparece no diagrama de arquitetura.

## Pacotes Java

```mermaid
flowchart LR
    admin --> catalog
    admin --> identity
    admin --> notifications
    admin --> orders
    admin --> payments
    admin --> platform
    admin --> reservations
    admin --> settings
    admin --> support
    catalog --> admin
    catalog --> identity
    catalog --> media
    catalog --> notifications
    catalog --> orders
    catalog --> payments
    catalog --> platform
    catalog --> reservations
    communication --> catalog
    communication --> delivery
    communication --> identity
    communication --> notifications
    communication --> orders
    communication --> reservations
    config --> catalog
    config --> identity
    config --> orders
    config --> payments
    config --> platform
    config --> reservations
    delivery --> catalog
    delivery --> finance
    delivery --> identity
    delivery --> orders
    finance --> admin
    finance --> delivery
    finance --> identity
    finance --> notifications
    identity --> admin
    identity --> config
    identity --> settings
    notifications --> identity
    orders --> catalog
    orders --> delivery
    orders --> identity
    orders --> notifications
    orders --> payments
    payments --> admin
    payments --> catalog
    payments --> config
    payments --> identity
    payments --> notifications
    payments --> orders
    payments --> reservations
    payments --> settings
    platform --> catalog
    platform --> identity
    platform --> notifications
    reservations --> catalog
    reservations --> identity
    reservations --> notifications
    reservations --> payments
    reservations --> platform
    settings --> admin
    settings --> identity
    support --> admin
    support --> identity
    support --> notifications
    whatsapp --> admin
    whatsapp --> catalog
    whatsapp --> config
    whatsapp --> identity
    whatsapp --> orders
    whatsapp --> payments
    whatsapp --> platform
    whatsapp --> settings
```

## Módulos JavaScript agrupados

```mermaid
flowchart LR
    main --> componentes
    main --> features
    main --> views
    views --> componentes
```
