---
status: atual
verificado_em: '2026-12-14'
commit: cc14dc81ae1202ccaa277dee0385fd815fc88ade
fontes: ["package.json", "Backend/pom.xml", "Frontend/src", ".github/workflows/quality.yml"]
---

# FoodDelivery

[LIDO OrderService.java:19] Clientes encontram lojas da cidade, compram para retirada ou entrega e reservam horários. Vendedores gerenciam catálogo e agenda. Entregadores aceitam corridas e pedem repasses. Administradores aprovam lojas e operam as configurações. [Veja os fluxos por perfil](Documentacao/Jornadas.md).

## Experimentar localmente

[LIDO package.json:5] Com Java 21, Maven, Node.js e Python 3 instalados, execute na raiz e abra o endereço indicado pelo supervisor. A primeira execução pode levar mais tempo para baixar dependências. [Inicializador](scripts/homologacao.py)

```sh
npm run start:demo
```

[LIDO application-homologacao.yml:1] A demonstração local usa uma base isolada e mensagens fictícias. O piloto persistente usa outro perfil, PostgreSQL e armazenamento privado. A aprovação de uma compra no simulador não confirma a integração com o provedor. [Configuração da demonstração](Backend/src/main/resources/application-homologacao.yml) · [Configuração do piloto](deploy/persistente.py) · [Prontidão comercial](Documentacao/Prontidao_Producao.md).

**[Comece pela trilha de leitura](Documentacao/00-Indice.md).**
