---
status: atual
verificado_em: '2026-12-13'
commit: 78a06473198433cc50446c770d11b0cd505ee6f4
fontes: ["Backend/src/main/java/br/com/fooddelivery/", "Backend/src/test/java", "Frontend/src", "Frontend/tests"]
---

# Guia de módulos

[EXECUTADO] Para localizar cada função, use os índices de [Java](Referencia_Backend.md) e [JavaScript](Referencia_Frontend.md). Os testes citados têm escopo específico. Uma associação de área não atesta cobertura de todas as rotas. [Decisão arquitetural](adr/0002-java21-boot4.md).

## admin

**Aprovação e consultas administrativas.** Perfis atendidos — administração. Conta sem papel administrativo recebe recusa. Não confirma transferências bancárias. [LIDO AdminController.java:1](../Backend/src/main/java/br/com/fooddelivery/admin/AdminController.java#L1)

Testes de área: [AdminProfileCpfTest](../Backend/src/test/java/br/com/fooddelivery/admin/AdminProfileCpfTest.java).

## api

**Padronização das respostas HTTP.** Perfis atendidos — clientes da api. Exceções de validação e acesso se traduzem em respostas HTTP. Não calcula preços. [LIDO ApiExceptionHandler.java:1](../Backend/src/main/java/br/com/fooddelivery/api/ApiExceptionHandler.java#L1)

Sem suíte unitária exclusiva desse pacote localizada na pasta de testes. Consulte o [roteiro de jornadas](../scripts/test_jornadas.py).

## catalog

**Loja, catálogo, horário e disponibilidade.** Perfis atendidos — vendedores e compradores. A edição exige propriedade da loja. Não liquida pagamentos. [LIDO CatalogController.java:1](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogController.java#L1)

Testes de área: [CatalogItemTest](../Backend/src/test/java/br/com/fooddelivery/catalog/CatalogItemTest.java), [CatalogOwnershipTest](../Backend/src/test/java/br/com/fooddelivery/catalog/CatalogOwnershipTest.java), [StoreAvailabilityTest](../Backend/src/test/java/br/com/fooddelivery/catalog/StoreAvailabilityTest.java), [StoreCoordinatesTest](../Backend/src/test/java/br/com/fooddelivery/catalog/StoreCoordinatesTest.java), [StoreCoverTest](../Backend/src/test/java/br/com/fooddelivery/catalog/StoreCoverTest.java), [StoreFulfillmentTest](../Backend/src/test/java/br/com/fooddelivery/catalog/StoreFulfillmentTest.java), [StoreHoursChangeServiceTest](../Backend/src/test/java/br/com/fooddelivery/catalog/StoreHoursChangeServiceTest.java), [StoreOperatingHoursTest](../Backend/src/test/java/br/com/fooddelivery/catalog/StoreOperatingHoursTest.java).

## communication

**Conversa associada a pedido ou reserva.** Perfis atendidos — participantes da operação. A API confere quem participa da operação. Não é canal público. [LIDO OperationMessageController.java:1](../Backend/src/main/java/br/com/fooddelivery/communication/OperationMessageController.java#L1)

Testes de área: [OperationMessageControllerTest](../Backend/src/test/java/br/com/fooddelivery/communication/OperationMessageControllerTest.java).

## config

**Validação da sessão e políticas das rotas.** Perfis atendidos — todas as requisições. Credencial revogada perde acesso. Não aprova lojas. [LIDO SecurityConfig.java:1](../Backend/src/main/java/br/com/fooddelivery/config/SecurityConfig.java#L1)

Testes de área: [AuthenticatedAccessManagerTest](../Backend/src/test/java/br/com/fooddelivery/config/AuthenticatedAccessManagerTest.java), [AuthenticationRateLimitFilterTest](../Backend/src/test/java/br/com/fooddelivery/config/AuthenticationRateLimitFilterTest.java), [CookieOrBearerTokenResolverTest](../Backend/src/test/java/br/com/fooddelivery/config/CookieOrBearerTokenResolverTest.java), [DemoEnvironmentTest](../Backend/src/test/java/br/com/fooddelivery/config/DemoEnvironmentTest.java), [ProductionGuardTest](../Backend/src/test/java/br/com/fooddelivery/config/ProductionGuardTest.java), [SessionOriginFilterTest](../Backend/src/test/java/br/com/fooddelivery/config/SessionOriginFilterTest.java).

## delivery

**Oferta, aceite, coleta e conclusão.** Perfis atendidos — vendedor e entregador. Uma oferta só admite um entregador. Não inicia transferência de saldo. [LIDO DeliveryController.java:1](../Backend/src/main/java/br/com/fooddelivery/delivery/DeliveryController.java#L1)

Testes de área: [DeliveryLifecycleTest](../Backend/src/test/java/br/com/fooddelivery/delivery/DeliveryLifecycleTest.java).

## finance

**Crédito por entrega e pedido de repasse.** Perfis atendidos — entregador e administrador. Saldo insuficiente impede solicitação. Não transmite Pix. [LIDO CourierFinanceService.java:1](../Backend/src/main/java/br/com/fooddelivery/finance/CourierFinanceService.java#L1)

Testes de área: [CourierFinanceTest](../Backend/src/test/java/br/com/fooddelivery/finance/CourierFinanceTest.java).

## identity

**Login, recuperação e estado da conta.** Perfis atendidos — todos os perfis. Credenciais inválidas impedem sessão. Não define o catálogo. [LIDO AuthController.java:1](../Backend/src/main/java/br/com/fooddelivery/identity/AuthController.java#L1)

Testes de área: [AuthSessionCookieTest](../Backend/src/test/java/br/com/fooddelivery/identity/AuthSessionCookieTest.java), [CnpjTest](../Backend/src/test/java/br/com/fooddelivery/identity/CnpjTest.java), [ProfilePhoneSecurityTest](../Backend/src/test/java/br/com/fooddelivery/identity/ProfilePhoneSecurityTest.java), [RecoveryCodeTest](../Backend/src/test/java/br/com/fooddelivery/identity/RecoveryCodeTest.java), [TotpTest](../Backend/src/test/java/br/com/fooddelivery/identity/TotpTest.java).

## location

**Busca e interpretação de localização.** Perfis atendidos — comprador e vendedor. Disponibilidade e retorno do geocodificador variam. Não cadastra empresa no Google. [LIDO GeocodingController.java:1](../Backend/src/main/java/br/com/fooddelivery/location/GeocodingController.java#L1)

Sem suíte unitária exclusiva desse pacote localizada na pasta de testes. Consulte o [roteiro de jornadas](../scripts/test_jornadas.py).

## media

**Leitura e escrita de capas no armazenamento.** Perfis atendidos — api do catálogo. Erro do armazenamento impede concluir a operação. Não decide aprovação. [LIDO SupabaseStoreImageStorage.java:1](../Backend/src/main/java/br/com/fooddelivery/media/SupabaseStoreImageStorage.java#L1)

Testes de área: [StoreImageStorageTest](../Backend/src/test/java/br/com/fooddelivery/media/StoreImageStorageTest.java).

## notifications

**Leitura e marcação das notificações da conta.** Perfis atendidos — destinatário do aviso. Consultas usam o titular autenticado. Não confirma recebimento de mensagens externas. [LIDO NotificationController.java:1](../Backend/src/main/java/br/com/fooddelivery/notifications/NotificationController.java#L1)

Sem suíte unitária exclusiva desse pacote localizada na pasta de testes. Consulte o [roteiro de jornadas](../scripts/test_jornadas.py).

## orders

**Reserva estoque e mantém o ciclo do pedido.** Perfis atendidos — clientes e lojistas. Transição e quantidade inválidas são rejeitadas. Não recebe dinheiro no navegador. [LIDO OrderService.java:1](../Backend/src/main/java/br/com/fooddelivery/orders/OrderService.java#L1)

Testes de área: [OrderCancellationRequestTest](../Backend/src/test/java/br/com/fooddelivery/orders/OrderCancellationRequestTest.java).

## payments

**Preferência, confirmação, estorno e conciliação.** Perfis atendidos — clientes, lojas e provedor. Webhook exige validação e referência correspondente. Não comprova por si só a liquidação comercial. [LIDO PaymentService.java:1](../Backend/src/main/java/br/com/fooddelivery/payments/PaymentService.java#L1)

Testes de área: [MercadoPagoCheckoutPreferenceTest](../Backend/src/test/java/br/com/fooddelivery/payments/MercadoPagoCheckoutPreferenceTest.java), [MercadoPagoWebhookTest](../Backend/src/test/java/br/com/fooddelivery/payments/MercadoPagoWebhookTest.java), [PaymentReconciliationTest](../Backend/src/test/java/br/com/fooddelivery/payments/PaymentReconciliationTest.java).

## platform

**Solicitações de acesso, loja e cidade.** Perfis atendidos — visitantes e administração. Uma solicitação precisa de decisão autorizada. Não cria uma identidade diferente por perfil. [LIDO PlatformRequestController.java:1](../Backend/src/main/java/br/com/fooddelivery/platform/PlatformRequestController.java#L1)

Testes de área: [PlatformRequestReviewTest](../Backend/src/test/java/br/com/fooddelivery/platform/PlatformRequestReviewTest.java).

## reservations

**Calcula intervalo, ocupa recurso e confirma horário.** Perfis atendidos — cliente e prestador. Horário ocupado ou fora do expediente é rejeitado. Não aloca dois clientes ao mesmo recurso sobreposto. [LIDO ReservationController.java:1](../Backend/src/main/java/br/com/fooddelivery/reservations/ReservationController.java#L1)

Testes de área: [PayAfterServiceTest](../Backend/src/test/java/br/com/fooddelivery/reservations/PayAfterServiceTest.java), [ReservationCancellationRequestTest](../Backend/src/test/java/br/com/fooddelivery/reservations/ReservationCancellationRequestTest.java).

## settings

**Proteção dos valores de configuração.** Perfis atendidos — administrador e serviços internos. Cifragem exige chave de tamanho válido. Não guarda a chave mestra na configuração cifrada. [LIDO PrivateCipher.java:1](../Backend/src/main/java/br/com/fooddelivery/settings/PrivateCipher.java#L1)

Testes de área: [PrivateCipherTest](../Backend/src/test/java/br/com/fooddelivery/settings/PrivateCipherTest.java).

## support

**Abertura, resposta e acompanhamento de chamados.** Perfis atendidos — cliente e administrador. Acesso à fila depende de papel e titularidade. Não substitui o chat da operação. [LIDO SupportTicketController.java:1](../Backend/src/main/java/br/com/fooddelivery/support/SupportTicketController.java#L1)

Sem suíte unitária exclusiva desse pacote localizada na pasta de testes. Consulte o [roteiro de jornadas](../scripts/test_jornadas.py).

## whatsapp

**Carrinho por comandos e encaminhamento ao checkout.** Perfis atendidos — comprador com telefone vinculado. Confirmação expirada exige nova cotação. Não paga por mensagem. [LIDO WhatsAppCommerce.java:1](../Backend/src/main/java/br/com/fooddelivery/whatsapp/WhatsAppCommerce.java#L1)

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
## Onde alterar uma interação específica

[LIDO main.js:1] A tabela acompanha os módulos que a página combina. O teste na última coluna importa diretamente aquele arquivo. Quando essa importação não existe, a checagem de sintaxe e a leitura das jornadas continuam disponíveis. A coluna evita atribuir a um módulo uma cobertura funcional que o teste não demonstra. [Composição](../Frontend/src/main.js#L1) · [Decisão de documentação](adr/0003-documentacao.md).

| Módulo | Papel no fluxo | Teste com importação direta |
|---|---|---|
| [LIDO accessibility.js:1](../Frontend/src/accessibility.js#L1) | Associa campos e rótulos e organiza foco em diálogos. | Sem importação direta na suíte JS. |
| [LIDO actionGuard.js:1](../Frontend/src/actionGuard.js#L1) | Agrupa cliques repetidos enquanto uma operação está em andamento. | [adminAndSupport.test](../Frontend/tests/adminAndSupport.test.js) |
| [LIDO adminPagination.js:1](../Frontend/src/adminPagination.js#L1) | Solicita e apresenta páginas das listas administrativas. | [adminPagination.test](../Frontend/tests/adminPagination.test.js) |
| [LIDO adminProfile.js:1](../Frontend/src/adminProfile.js#L1) | Monta a alteração de perfil administrativo e aplica a resposta na conta exibida. | [adminAndSupport.test](../Frontend/tests/adminAndSupport.test.js) |
| [LIDO adminSections.js:1](../Frontend/src/adminSections.js#L1) | Relaciona cada área administrativa às rotas e vistas de atendimento. | [adminAndSupport.test](../Frontend/tests/adminAndSupport.test.js) |
| [LIDO adminSecurity.js:1](../Frontend/src/adminSecurity.js#L1) | Monta os formulários de integrações privadas e segundo fator. | Sem importação direta na suíte JS. |
| [LIDO adminStoreEditor.js:1](../Frontend/src/adminStoreEditor.js#L1) | Abre o diálogo administrativo de dados de uma loja. | Sem importação direta na suíte JS. |
| [LIDO api.js:1](../Frontend/src/api.js#L1) | Envia a requisição HTTP com o contexto da sessão e trata respostas e formatos. | [apiSession.test](../Frontend/tests/apiSession.test.js) |
| [LIDO bookingAvailability.js:1](../Frontend/src/bookingAvailability.js#L1) | Consulta a grade de horários e monta as opções por profissional e política da loja. | Sem importação direta na suíte JS. |
| [LIDO catalogBindings.js:1](../Frontend/src/catalogBindings.js#L1) | Conecta os controles de catálogo às ações de alterar e remover. | [adminAndSupport.test](../Frontend/tests/adminAndSupport.test.js) |
| [LIDO catalogPolicy.js:1](../Frontend/src/catalogPolicy.js#L1) | Compara cidade, categoria e tipo do item para montar o catálogo. | [adminAndSupport.test](../Frontend/tests/adminAndSupport.test.js) |
| [LIDO chatSession.js:1](../Frontend/src/chatSession.js#L1) | Coordena o ciclo de atualização da conversa aberta. | [chatSession.test](../Frontend/tests/chatSession.test.js) |
| [LIDO courierFinance.js:1](../Frontend/src/courierFinance.js#L1) | Monta os controles de saldo, verificação e solicitação de repasse. | Sem importação direta na suíte JS. |
| [LIDO deliveryBindings.js:1](../Frontend/src/deliveryBindings.js#L1) | Associa os controles de oferta ao aceite pelo entregador. | [adminAndSupport.test](../Frontend/tests/adminAndSupport.test.js) |
| [LIDO demoInbox.js:1](../Frontend/src/demoInbox.js#L1) | Exibe a caixa de mensagens da demonstração local. | Sem importação direta na suíte JS. |
| [LIDO features/accountActions.js:1](../Frontend/src/features/accountActions.js#L1) | Liga formulários de conta a alterações de perfil e acesso. | Sem importação direta na suíte JS. |
| [LIDO features/adminActions.js:1](../Frontend/src/features/adminActions.js#L1) | Despacha decisões e atualizações iniciadas no painel administrativo. | Sem importação direta na suíte JS. |
| [LIDO features/orderActions.js:1](../Frontend/src/features/orderActions.js#L1) | Liga controles de pedidos e entregas às mudanças de estado. | Sem importação direta na suíte JS. |
| [LIDO features/shoppingViews.js:1](../Frontend/src/features/shoppingViews.js#L1) | Monta sacola, compra e escolha de horário na jornada de consumo. | Sem importação direta na suíte JS. |
| [LIDO features/supportActions.js:1](../Frontend/src/features/supportActions.js#L1) | Coordena a abertura e atualização do atendimento. | Sem importação direta na suíte JS. |
| [LIDO inputMasks.js:1](../Frontend/src/inputMasks.js#L1) | Formata CPF, CNPJ e valores digitados. | [adminAndSupport.test](../Frontend/tests/adminAndSupport.test.js) |
| [LIDO main.js:1](../Frontend/src/main.js#L1) | Coordena o estado da aplicação, a navegação e a montagem dos recursos. | Sem importação direta na suíte JS. |
| [LIDO mobileNavigation.js:1](../Frontend/src/mobileNavigation.js#L1) | Seleciona os destinos visíveis na navegação compacta. | [adminAndSupport.test](../Frontend/tests/adminAndSupport.test.js) |
| [LIDO pageData.js:1](../Frontend/src/pageData.js#L1) | Busca os dados da página selecionada e as listas por loja e papel. | [adminPagination.test](../Frontend/tests/adminPagination.test.js) · [pageLoading.test](../Frontend/tests/pageLoading.test.js) |
| [LIDO pageLoading.js:1](../Frontend/src/pageLoading.js#L1) | Controla a apresentação de carregamento, recuperação e falha. | [pageLoading.test](../Frontend/tests/pageLoading.test.js) |
| [LIDO postalCode.js:1](../Frontend/src/postalCode.js#L1) | Interpreta a resposta de uma consulta de CEP. | [adminAndSupport.test](../Frontend/tests/adminAndSupport.test.js) |
| [LIDO reservationList.js:1](../Frontend/src/reservationList.js#L1) | Agrupa os compromissos exibidos ao cliente. | [adminAndSupport.test](../Frontend/tests/adminAndSupport.test.js) |
| [LIDO sessionState.js:1](../Frontend/src/sessionState.js#L1) | Limpa dados ligados à conta ao trocar de sessão. | [sessionState.test](../Frontend/tests/sessionState.test.js) |
| [LIDO storeCovers.js:1](../Frontend/src/storeCovers.js#L1) | Posiciona a imagem na proporção da capa e monta envio e moderação. | [storeCovers.test](../Frontend/tests/storeCovers.test.js) |
| [LIDO storeHours.js:1](../Frontend/src/storeHours.js#L1) | Mostra o expediente ao comprador e monta o editor de rotina e exceções. | Sem importação direta na suíte JS. |
| [LIDO storeLocation.js:1](../Frontend/src/storeLocation.js#L1) | Interpreta o par de coordenadas e monta o link de mapa. | [adminAndSupport.test](../Frontend/tests/adminAndSupport.test.js) |
| [LIDO storeMaps.js:1](../Frontend/src/storeMaps.js#L1) | Carrega Leaflet, monta seleção de ponto e mapa de lojas e libera instâncias. | Sem importação direta na suíte JS. |
| [LIDO storeOptions.js:1](../Frontend/src/storeOptions.js#L1) | Traduz as modalidades de atendimento em campos, dados enviados e cartões. | [storeOptions.test](../Frontend/tests/storeOptions.test.js) |
| [LIDO storeTime.js:1](../Frontend/src/storeTime.js#L1) | Converte data e hora locais e calcula a apresentação de intervalos e exceções. | [adminAndSupport.test](../Frontend/tests/adminAndSupport.test.js) · [storeHours.test](../Frontend/tests/storeHours.test.js) |
| [LIDO supportComposer.js:1](../Frontend/src/supportComposer.js#L1) | Monta os campos usados para responder a um chamado de atendimento. | [adminAndSupport.test](../Frontend/tests/adminAndSupport.test.js) |
| [LIDO views/accountViews.js:1](../Frontend/src/views/accountViews.js#L1) | Apresenta perfil, dados da conta e definições correspondentes ao papel. | Sem importação direta na suíte JS. |
| [LIDO views/adminViews.js:1](../Frontend/src/views/adminViews.js#L1) | Apresenta filas, decisões e listas da administração. | Sem importação direta na suíte JS. |
| [LIDO views/authViews.js:1](../Frontend/src/views/authViews.js#L1) | Monta os formulários de entrada, cadastro e recuperação. | Sem importação direta na suíte JS. |
| [LIDO views/courierViews.js:1](../Frontend/src/views/courierViews.js#L1) | Apresenta ofertas e tarefas do entregador. | Sem importação direta na suíte JS. |
| [LIDO views/customerViews.js:1](../Frontend/src/views/customerViews.js#L1) | Apresenta as operações da conta compradora. | Sem importação direta na suíte JS. |
| [LIDO views/discoveryViews.js:1](../Frontend/src/views/discoveryViews.js#L1) | Apresenta categorias e estabelecimentos da cidade escolhida. | Sem importação direta na suíte JS. |
| [LIDO views/merchantViews.js:1](../Frontend/src/views/merchantViews.js#L1) | Apresenta dados da loja, catálogo e operações do vendedor. | Sem importação direta na suíte JS. |
| [LIDO views/shellView.js:1](../Frontend/src/views/shellView.js#L1) | Monta o cabeçalho e as navegações de acordo com o papel e o tamanho da tela. | [shellView.test](../Frontend/tests/shellView.test.js) |
