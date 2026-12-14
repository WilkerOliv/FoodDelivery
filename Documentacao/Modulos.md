# Guia de módulos

[EXECUTADO] Para localizar cada função, use os índices de [Java](Referencia_Backend.md) e [JavaScript](Referencia_Frontend.md). Os testes citados têm escopo específico. Uma associação de área não atesta cobertura de todas as rotas. [Decisão arquitetural](adr/0002-java21-boot4.md).

## admin

**Aprovação e consultas administrativas.** Administração usa essa área. Conta sem papel administrativo recebe recusa. Não confirma transferências bancárias. [LIDO AdminController.java:1](../Backend/src/main/java/br/com/fooddelivery/admin/AdminController.java#L1)

Testes de área: [AdminProfileCpfTest](../Backend/src/test/java/br/com/fooddelivery/admin/AdminProfileCpfTest.java).

## api

**Padronização das respostas HTTP.** Clientes da API usa essa área. Exceções de validação e acesso se traduzem em respostas HTTP. Não calcula preços. [LIDO ApiExceptionHandler.java:1](../Backend/src/main/java/br/com/fooddelivery/api/ApiExceptionHandler.java#L1)

Sem suíte unitária exclusiva desse pacote localizada na pasta de testes. Consulte o [roteiro de jornadas](../scripts/test_jornadas.py).

## catalog

**Loja, catálogo, horário e disponibilidade.** Vendedores e compradores usa essa área. A edição exige propriedade da loja. Não liquida pagamentos. [LIDO CatalogController.java:1](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogController.java#L1)

Testes de área: [CatalogItemTest](../Backend/src/test/java/br/com/fooddelivery/catalog/CatalogItemTest.java), [CatalogOwnershipTest](../Backend/src/test/java/br/com/fooddelivery/catalog/CatalogOwnershipTest.java), [StoreAvailabilityTest](../Backend/src/test/java/br/com/fooddelivery/catalog/StoreAvailabilityTest.java), [StoreCoordinatesTest](../Backend/src/test/java/br/com/fooddelivery/catalog/StoreCoordinatesTest.java), [StoreCoverTest](../Backend/src/test/java/br/com/fooddelivery/catalog/StoreCoverTest.java), [StoreFulfillmentTest](../Backend/src/test/java/br/com/fooddelivery/catalog/StoreFulfillmentTest.java), [StoreHoursChangeServiceTest](../Backend/src/test/java/br/com/fooddelivery/catalog/StoreHoursChangeServiceTest.java), [StoreOperatingHoursTest](../Backend/src/test/java/br/com/fooddelivery/catalog/StoreOperatingHoursTest.java).

## communication

**Conversa associada a pedido ou reserva.** Participantes da operação usa essa área. A API confere quem participa da operação. Não é canal público. [LIDO OperationMessageController.java:1](../Backend/src/main/java/br/com/fooddelivery/communication/OperationMessageController.java#L1)

Testes de área: [OperationMessageControllerTest](../Backend/src/test/java/br/com/fooddelivery/communication/OperationMessageControllerTest.java).

## config

**Validação da sessão e políticas das rotas.** Todas as requisições usa essa área. Credencial revogada perde acesso. Não aprova lojas. [LIDO SecurityConfig.java:1](../Backend/src/main/java/br/com/fooddelivery/config/SecurityConfig.java#L1)

Testes de área: [AuthenticatedAccessManagerTest](../Backend/src/test/java/br/com/fooddelivery/config/AuthenticatedAccessManagerTest.java), [AuthenticationRateLimitFilterTest](../Backend/src/test/java/br/com/fooddelivery/config/AuthenticationRateLimitFilterTest.java), [CookieOrBearerTokenResolverTest](../Backend/src/test/java/br/com/fooddelivery/config/CookieOrBearerTokenResolverTest.java), [DemoEnvironmentTest](../Backend/src/test/java/br/com/fooddelivery/config/DemoEnvironmentTest.java), [ProductionGuardTest](../Backend/src/test/java/br/com/fooddelivery/config/ProductionGuardTest.java), [SessionOriginFilterTest](../Backend/src/test/java/br/com/fooddelivery/config/SessionOriginFilterTest.java).

## delivery

**Oferta, aceite, coleta e conclusão.** Vendedor e entregador usa essa área. Uma oferta só admite um entregador. Não inicia transferência de saldo. [LIDO DeliveryController.java:1](../Backend/src/main/java/br/com/fooddelivery/delivery/DeliveryController.java#L1)

Testes de área: [DeliveryLifecycleTest](../Backend/src/test/java/br/com/fooddelivery/delivery/DeliveryLifecycleTest.java).

## finance

**Crédito por entrega e pedido de repasse.** Entregador e administrador usa essa área. Saldo insuficiente impede solicitação. Não transmite Pix. [LIDO CourierFinanceService.java:1](../Backend/src/main/java/br/com/fooddelivery/finance/CourierFinanceService.java#L1)

Testes de área: [CourierFinanceTest](../Backend/src/test/java/br/com/fooddelivery/finance/CourierFinanceTest.java).

## identity

**Login, recuperação e estado da conta.** Todos os perfis usa essa área. Credenciais inválidas impedem sessão. Não define o catálogo. [LIDO AuthController.java:1](../Backend/src/main/java/br/com/fooddelivery/identity/AuthController.java#L1)

Testes de área: [AuthSessionCookieTest](../Backend/src/test/java/br/com/fooddelivery/identity/AuthSessionCookieTest.java), [CnpjTest](../Backend/src/test/java/br/com/fooddelivery/identity/CnpjTest.java), [ProfilePhoneSecurityTest](../Backend/src/test/java/br/com/fooddelivery/identity/ProfilePhoneSecurityTest.java), [RecoveryCodeTest](../Backend/src/test/java/br/com/fooddelivery/identity/RecoveryCodeTest.java), [TotpTest](../Backend/src/test/java/br/com/fooddelivery/identity/TotpTest.java).

## location

**Busca e interpretação de localização.** Comprador e vendedor usa essa área. Disponibilidade e retorno do geocodificador variam. Não cadastra empresa no Google. [LIDO GeocodingController.java:1](../Backend/src/main/java/br/com/fooddelivery/location/GeocodingController.java#L1)

Sem suíte unitária exclusiva desse pacote localizada na pasta de testes. Consulte o [roteiro de jornadas](../scripts/test_jornadas.py).

## media

**Leitura e escrita de capas no armazenamento.** API do catálogo usa essa área. Erro do armazenamento impede concluir a operação. Não decide aprovação. [LIDO SupabaseStoreImageStorage.java:1](../Backend/src/main/java/br/com/fooddelivery/media/SupabaseStoreImageStorage.java#L1)

Testes de área: [StoreImageStorageTest](../Backend/src/test/java/br/com/fooddelivery/media/StoreImageStorageTest.java).

## notifications

**Leitura e marcação das notificações da conta.** Destinatário do aviso usa essa área. Consultas usam o titular autenticado. Não confirma recebimento de mensagens externas. [LIDO NotificationController.java:1](../Backend/src/main/java/br/com/fooddelivery/notifications/NotificationController.java#L1)

Sem suíte unitária exclusiva desse pacote localizada na pasta de testes. Consulte o [roteiro de jornadas](../scripts/test_jornadas.py).

## orders

**Reserva estoque e mantém o ciclo do pedido.** Clientes e lojistas usa essa área. Transição e quantidade inválidas são rejeitadas. Não recebe dinheiro no navegador. [LIDO OrderService.java:1](../Backend/src/main/java/br/com/fooddelivery/orders/OrderService.java#L1)

Testes de área: [OrderCancellationRequestTest](../Backend/src/test/java/br/com/fooddelivery/orders/OrderCancellationRequestTest.java).

## payments

**Preferência, confirmação, estorno e conciliação.** Clientes, lojas e provedor usa essa área. Webhook exige validação e referência correspondente. Não comprova por si só a liquidação comercial. [LIDO PaymentService.java:1](../Backend/src/main/java/br/com/fooddelivery/payments/PaymentService.java#L1)

Testes de área: [MercadoPagoCheckoutPreferenceTest](../Backend/src/test/java/br/com/fooddelivery/payments/MercadoPagoCheckoutPreferenceTest.java), [MercadoPagoWebhookTest](../Backend/src/test/java/br/com/fooddelivery/payments/MercadoPagoWebhookTest.java), [PaymentReconciliationTest](../Backend/src/test/java/br/com/fooddelivery/payments/PaymentReconciliationTest.java).

## platform

**Solicitações de acesso, loja e cidade.** Visitantes e administração usa essa área. Uma solicitação precisa de decisão autorizada. Não cria uma identidade diferente por perfil. [LIDO PlatformRequestController.java:1](../Backend/src/main/java/br/com/fooddelivery/platform/PlatformRequestController.java#L1)

Testes de área: [PlatformRequestReviewTest](../Backend/src/test/java/br/com/fooddelivery/platform/PlatformRequestReviewTest.java).

## reservations

**Calcula intervalo, ocupa recurso e confirma horário.** Cliente e prestador usa essa área. Horário ocupado ou fora do expediente é rejeitado. Não aloca dois clientes ao mesmo recurso sobreposto. [LIDO ReservationController.java:1](../Backend/src/main/java/br/com/fooddelivery/reservations/ReservationController.java#L1)

Testes de área: [PayAfterServiceTest](../Backend/src/test/java/br/com/fooddelivery/reservations/PayAfterServiceTest.java), [ReservationCancellationRequestTest](../Backend/src/test/java/br/com/fooddelivery/reservations/ReservationCancellationRequestTest.java).

## settings

**Proteção dos valores de configuração.** Administrador e serviços internos usa essa área. Cifragem exige chave de tamanho válido. Não guarda a chave mestra na configuração cifrada. [LIDO PrivateCipher.java:1](../Backend/src/main/java/br/com/fooddelivery/settings/PrivateCipher.java#L1)

Testes de área: [PrivateCipherTest](../Backend/src/test/java/br/com/fooddelivery/settings/PrivateCipherTest.java).

## support

**Abertura, resposta e acompanhamento de chamados.** Cliente e administrador usa essa área. Acesso à fila depende de papel e titularidade. Não substitui o chat da operação. [LIDO SupportTicketController.java:1](../Backend/src/main/java/br/com/fooddelivery/support/SupportTicketController.java#L1)

Sem suíte unitária exclusiva desse pacote localizada na pasta de testes. Consulte o [roteiro de jornadas](../scripts/test_jornadas.py).

## whatsapp

**Carrinho por comandos e encaminhamento ao checkout.** Comprador com telefone vinculado usa essa área. Confirmação expirada exige nova cotação. Não paga por mensagem. [LIDO WhatsAppCommerce.java:1](../Backend/src/main/java/br/com/fooddelivery/whatsapp/WhatsAppCommerce.java#L1)

Testes de área: [WhatsAppSignatureTest](../Backend/src/test/java/br/com/fooddelivery/whatsapp/WhatsAppSignatureTest.java).

## Navegador

| Parte | Quem usa e fluxo | Regras, erros e limite | Fonte e teste |
|---|---|---|---|
| Composição | Todos os perfis entram pela página principal. Ela escolhe a tela e liga botões a eventos. | A API refaz as verificações de permissão. | [LIDO main.js:1](../Frontend/src/main.js#L1) |
| Transporte | Consultas e gravações passam pelo cliente HTTP. | Uma troca de sessão invalida respostas antigas. | [LIDO api.js:1](../Frontend/src/api.js#L1) · [sessionState.test](../Frontend/tests/sessionState.test.js) |
| Leitura | Carregar uma página monta um conjunto de dados antes de apresentá-lo. | Uma falha de rede tem tratamento diferente de uma lista vazia. | [LIDO pageLoading.js:1](../Frontend/src/pageLoading.js#L1) · [pageLoading.test](../Frontend/tests/pageLoading.test.js) |
| Telas | As views recebem os dados e montam a interface específica de cada papel. | Renderizar a ação não autoriza o usuário no servidor. | [LIDO merchantViews.js:1](../Frontend/src/views/merchantViews.js#L1) |
| Ações | Os controladores de eventos enviam mutações e atualizam o estado visível. | Cancelamento pago aguarda a decisão do servidor. | [LIDO orderActions.js:1](../Frontend/src/features/orderActions.js#L1) |
| Acessibilidade | O módulo liga rótulos e organiza foco nos diálogos. | A revisão no aparelho continua necessária. | [LIDO accessibility.js:1](../Frontend/src/accessibility.js#L1) |
