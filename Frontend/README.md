---
status: atual
verificado_em: '2026-12-14'
commit: b61ac77ff4bca28f418053954d824e8b6863e70a
fontes: ["package.json", "Backend/pom.xml", "Frontend/src", ".github/workflows/quality.yml", "Backend/src/main/resources/application.yml"]
---

# FoodDelivery — interface web

Frontend responsivo em JavaScript modular, HTML e CSS, sem biblioteca de build ou dependências instaladas. A interface consome o backend Spring Boot em `http://127.0.0.1:8080/api/v1`.

## Executar no notebook

Na raiz do projeto, execute `npm start`. O comando inicia PostgreSQL, API e interface juntos. Abra `http://127.0.0.1:5173`.

[LIDO application.yml:31] A lista de origens do navegador é configurável por FOODDELIVERY_ALLOWED_ORIGINS. [Configuração](../Backend/src/main/resources/application.yml#L31).

## Telas

- Entrar e cadastro progressivo do cliente.
- Descoberta e pesquisa local de lojas/categorias; catálogo de produtos e serviços.
- Seções de restaurantes, mercados, conveniências, lanchonetes, pizzarias, cafeterias, farmácias e serviços.
- Sacola com retirada ou delivery, endereço, taxa fixa de entrega da loja e checkout Mercado Pago.
- Histórico de pedidos, reservas e perfil; observações enviadas no fechamento da compra/reserva.
- Conversas com a loja após a confirmação do pagamento e chat do entregador enquanto ele está a caminho da coleta; o histórico fica disponível após o encerramento.
- Painel de comerciante com criação/edição de loja, catálogo, pedidos e agenda.
- Painel do entregador com ofertas, aceite exclusivo e progresso da entrega.
- Painel administrativo para operadores e aprovação de lojas.
- Administração de contas, suspensão por perfil, redefinição de senha com troca obrigatória e solicitações vinculadas à conta existente.
- Cadastro de vendedores e entregadores sujeito à aprovação administrativa; ferramentas de suspensão e reativação.
- [LIDO storeCovers.js:6] O vendedor envia a foto ou logo e confere o enquadramento. A administração revisa a submissão antes da publicação. [Capa da loja](../Documentacao/Capas_das_lojas.md).
- Central de avisos da interface, mensagens de confirmação, erros e estados vazios.

Notificações importantes de pedidos, reservas, pagamentos e aprovações ficam no histórico da conta. Mensagens de confirmação e falha da interface são temporárias. O checkout usa o Mercado Pago; para iniciar cobranças, a conta da loja e as credenciais do marketplace precisam estar configuradas.
