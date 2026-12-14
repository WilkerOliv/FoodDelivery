---
status: atual
verificado_em: '2026-12-14'
commit: b61ac77ff4bca28f418053954d824e8b6863e70a
fontes: ["scripts/generate_reference.py", "scripts", "Frontend/scripts", "Backend/scripts", ".github/workflows", "Backend/src/main/resources/db", "Frontend/src", "Backend/src/main/java/br/com/fooddelivery/", "deploy", "render.yaml"]
---

# Inventário de interfaces e operação

[EXECUTADO] Lista derivada das declarações versionadas. O contrato OpenAPI detalhado é exportado no job de documentação.

## Rotas por controlador

| Identificador | Fonte |
|---|---|
| `DELETE /api/v1/account/addresses/{id}` | [LIDO CustomerAddressController.java:66](../Backend/src/main/java/br/com/fooddelivery/identity/CustomerAddressController.java#L66) |
| `DELETE /api/v1/account/notifications` | [LIDO NotificationController.java:25](../Backend/src/main/java/br/com/fooddelivery/notifications/NotificationController.java#L25) |
| `DELETE /api/v1/account/whatsapp-link` | [LIDO WhatsAppController.java:23](../Backend/src/main/java/br/com/fooddelivery/whatsapp/WhatsAppController.java#L23) |
| `DELETE /api/v1/admin/store-categories/{id}` | [LIDO AdminCategoryController.java:52](../Backend/src/main/java/br/com/fooddelivery/admin/AdminCategoryController.java#L52) |
| `DELETE /api/v1/merchant/items/{id}` | [LIDO CatalogController.java:144](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogController.java#L144) |
| `GET /api/v1/account/addresses` | [LIDO CustomerAddressController.java:26](../Backend/src/main/java/br/com/fooddelivery/identity/CustomerAddressController.java#L26) |
| `GET /api/v1/account/me` | [LIDO ProfileController.java:18](../Backend/src/main/java/br/com/fooddelivery/identity/ProfileController.java#L18) |
| `GET /api/v1/account/notifications` | [LIDO NotificationController.java:17](../Backend/src/main/java/br/com/fooddelivery/notifications/NotificationController.java#L17) |
| `GET /api/v1/account/platform-requests` | [LIDO PlatformRequestController.java:24](../Backend/src/main/java/br/com/fooddelivery/platform/PlatformRequestController.java#L24) |
| `GET /api/v1/account/whatsapp-link` | [LIDO WhatsAppController.java:21](../Backend/src/main/java/br/com/fooddelivery/whatsapp/WhatsAppController.java#L21) |
| `GET /api/v1/admin/accounts` | [LIDO AdminController.java:124](../Backend/src/main/java/br/com/fooddelivery/admin/AdminController.java#L124) |
| `GET /api/v1/admin/accounts/page` | [LIDO AdminController.java:135](../Backend/src/main/java/br/com/fooddelivery/admin/AdminController.java#L135) |
| `GET /api/v1/admin/audit-events` | [LIDO AdminController.java:303](../Backend/src/main/java/br/com/fooddelivery/admin/AdminController.java#L303) |
| `GET /api/v1/admin/courier-finance` | [LIDO CourierFinanceController.java:20](../Backend/src/main/java/br/com/fooddelivery/finance/CourierFinanceController.java#L20) |
| `GET /api/v1/admin/integration-settings` | [LIDO IntegrationSettingsController.java:13](../Backend/src/main/java/br/com/fooddelivery/admin/IntegrationSettingsController.java#L13) |
| `GET /api/v1/admin/integrations` | [LIDO AdminIntegrationStatusController.java:26](../Backend/src/main/java/br/com/fooddelivery/admin/AdminIntegrationStatusController.java#L26) |
| `GET /api/v1/admin/list-summary` | [LIDO AdminListSummaryController.java:22](../Backend/src/main/java/br/com/fooddelivery/admin/AdminListSummaryController.java#L22) |
| `GET /api/v1/admin/mfa` | [LIDO AdminMfaController.java:16](../Backend/src/main/java/br/com/fooddelivery/admin/AdminMfaController.java#L16) |
| `GET /api/v1/admin/operator-applications` | [LIDO AdminController.java:200](../Backend/src/main/java/br/com/fooddelivery/admin/AdminController.java#L200) |
| `GET /api/v1/admin/operators` | [LIDO AdminController.java:119](../Backend/src/main/java/br/com/fooddelivery/admin/AdminController.java#L119) |
| `GET /api/v1/admin/operators/page` | [LIDO AdminController.java:129](../Backend/src/main/java/br/com/fooddelivery/admin/AdminController.java#L129) |
| `GET /api/v1/admin/payment-reconciliations` | [LIDO ReconciliationController.java:15](../Backend/src/main/java/br/com/fooddelivery/admin/ReconciliationController.java#L15) |
| `GET /api/v1/admin/platform-requests` | [LIDO PlatformRequestController.java:45](../Backend/src/main/java/br/com/fooddelivery/platform/PlatformRequestController.java#L45) |
| `GET /api/v1/admin/proxy-diagnostic` | [LIDO ProxyDiagnostic.java:36](../Backend/src/main/java/br/com/fooddelivery/config/ProxyDiagnostic.java#L36) |
| `GET /api/v1/admin/refunds` | [LIDO RefundAdminController.java:25](../Backend/src/main/java/br/com/fooddelivery/admin/RefundAdminController.java#L25) |
| `GET /api/v1/admin/service-cities` | [LIDO AdminCoverageController.java:24](../Backend/src/main/java/br/com/fooddelivery/admin/AdminCoverageController.java#L24) |
| `GET /api/v1/admin/store-categories` | [LIDO AdminCategoryController.java:27](../Backend/src/main/java/br/com/fooddelivery/admin/AdminCategoryController.java#L27) |
| `GET /api/v1/admin/store-covers` | [LIDO StoreAssetController.java:68](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreAssetController.java#L68) |
| `GET /api/v1/admin/stores` | [LIDO AdminController.java:258](../Backend/src/main/java/br/com/fooddelivery/admin/AdminController.java#L258) |
| `GET /api/v1/admin/stores/page` | [LIDO AdminController.java:141](../Backend/src/main/java/br/com/fooddelivery/admin/AdminController.java#L141) |
| `GET /api/v1/admin/stores/{id}/booking-policy` | [LIDO BookingAvailabilityController.java:27](../Backend/src/main/java/br/com/fooddelivery/catalog/BookingAvailabilityController.java#L27) |
| `GET /api/v1/admin/stores/{id}/hours` | [LIDO CatalogController.java:86](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogController.java#L86) |
| `GET /api/v1/admin/stores/{id}/professionals` | [LIDO BookingAvailabilityController.java:33](../Backend/src/main/java/br/com/fooddelivery/catalog/BookingAvailabilityController.java#L33) |
| `GET /api/v1/admin/stores/{id}/professionals/{pid}/availability` | [LIDO BookingAvailabilityController.java:34](../Backend/src/main/java/br/com/fooddelivery/catalog/BookingAvailabilityController.java#L34) |
| `GET /api/v1/admin/support-tickets` | [LIDO SupportTicketController.java:70](../Backend/src/main/java/br/com/fooddelivery/support/SupportTicketController.java#L70) |
| `GET /api/v1/admin/support-tickets/page` | [LIDO SupportTicketController.java:75](../Backend/src/main/java/br/com/fooddelivery/support/SupportTicketController.java#L75) |
| `GET /api/v1/admin/support-tickets/{id}` | [LIDO SupportTicketController.java:86](../Backend/src/main/java/br/com/fooddelivery/support/SupportTicketController.java#L86) |
| `GET /api/v1/admin/whatsapp-status` | [LIDO WhatsAppController.java:28](../Backend/src/main/java/br/com/fooddelivery/whatsapp/WhatsAppController.java#L28) |
| `GET /api/v1/courier/deliveries` | [LIDO DeliveryController.java:21](../Backend/src/main/java/br/com/fooddelivery/delivery/DeliveryController.java#L21) |
| `GET /api/v1/courier/finance` | [LIDO CourierFinanceController.java:16](../Backend/src/main/java/br/com/fooddelivery/finance/CourierFinanceController.java#L16) |
| `GET /api/v1/courier/offers` | [LIDO DeliveryController.java:20](../Backend/src/main/java/br/com/fooddelivery/delivery/DeliveryController.java#L20) |
| `GET /api/v1/deliveries/{id}/messages` | [LIDO OperationMessageController.java:110](../Backend/src/main/java/br/com/fooddelivery/communication/OperationMessageController.java#L110) |
| `GET /api/v1/demo/messages` | [LIDO DemoController.java:25](../Backend/src/main/java/br/com/fooddelivery/config/DemoController.java#L25) |
| `GET /api/v1/demo/status` | [LIDO DemoController.java:24](../Backend/src/main/java/br/com/fooddelivery/config/DemoController.java#L24) |
| `GET /api/v1/dev/payments/{id}` | [LIDO DevelopmentPaymentController.java:14](../Backend/src/main/java/br/com/fooddelivery/payments/DevelopmentPaymentController.java#L14) |
| `GET /api/v1/geography/reverse` | [LIDO DemoGeocodingController.java:21](../Backend/src/main/java/br/com/fooddelivery/location/DemoGeocodingController.java#L21) |
| `GET /api/v1/geography/reverse` | [LIDO GeocodingController.java:57](../Backend/src/main/java/br/com/fooddelivery/location/GeocodingController.java#L57) |
| `GET /api/v1/geography/search` | [LIDO DemoGeocodingController.java:15](../Backend/src/main/java/br/com/fooddelivery/location/DemoGeocodingController.java#L15) |
| `GET /api/v1/geography/search` | [LIDO GeocodingController.java:40](../Backend/src/main/java/br/com/fooddelivery/location/GeocodingController.java#L40) |
| `GET /api/v1/merchant/orders` | [LIDO OrderController.java:67](../Backend/src/main/java/br/com/fooddelivery/orders/OrderController.java#L67) |
| `GET /api/v1/merchant/reservations` | [LIDO ReservationController.java:121](../Backend/src/main/java/br/com/fooddelivery/reservations/ReservationController.java#L121) |
| `GET /api/v1/merchant/stores/mine` | [LIDO CatalogController.java:67](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogController.java#L67) |
| `GET /api/v1/merchant/stores/{id}/booking-policy` | [LIDO BookingAvailabilityController.java:25](../Backend/src/main/java/br/com/fooddelivery/catalog/BookingAvailabilityController.java#L25) |
| `GET /api/v1/merchant/stores/{id}/cover-submission` | [LIDO StoreAssetController.java:55](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreAssetController.java#L55) |
| `GET /api/v1/merchant/stores/{id}/hours` | [LIDO CatalogController.java:80](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogController.java#L80) |
| `GET /api/v1/merchant/stores/{id}/items` | [LIDO CatalogController.java:108](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogController.java#L108) |
| `GET /api/v1/merchant/stores/{id}/professionals` | [LIDO CatalogController.java:119](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogController.java#L119) |
| `GET /api/v1/merchant/stores/{id}/professionals/{pid}/availability` | [LIDO BookingAvailabilityController.java:30](../Backend/src/main/java/br/com/fooddelivery/catalog/BookingAvailabilityController.java#L30) |
| `GET /api/v1/merchant/stores/{id}/published-cover` | [LIDO StoreAssetController.java:61](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreAssetController.java#L61) |
| `GET /api/v1/merchant/stores/{storeId}/mercadopago/status` | [LIDO MercadoPagoAccountController.java:24](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoAccountController.java#L24) |
| `GET /api/v1/orders/mine` | [LIDO OrderController.java:57](../Backend/src/main/java/br/com/fooddelivery/orders/OrderController.java#L57) |
| `GET /api/v1/orders/{id}/messages` | [LIDO OperationMessageController.java:50](../Backend/src/main/java/br/com/fooddelivery/communication/OperationMessageController.java#L50) |
| `GET /api/v1/payments/mercadopago/callback` | [LIDO MercadoPagoAccountController.java:28](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoAccountController.java#L28) |
| `GET /api/v1/payments/{id}` | [LIDO PaymentController.java:22](../Backend/src/main/java/br/com/fooddelivery/payments/PaymentController.java#L22) |
| `GET /api/v1/reservations/mine` | [LIDO ReservationController.java:111](../Backend/src/main/java/br/com/fooddelivery/reservations/ReservationController.java#L111) |
| `GET /api/v1/reservations/{id}/messages` | [LIDO OperationMessageController.java:80](../Backend/src/main/java/br/com/fooddelivery/communication/OperationMessageController.java#L80) |
| `GET /api/v1/status` | [LIDO HealthController.java:11](../Backend/src/main/java/br/com/fooddelivery/api/HealthController.java#L11) |
| `GET /api/v1/store-assets/{fileName}` | [LIDO StoreAssetController.java:94](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreAssetController.java#L94) |
| `GET /api/v1/store-categories` | [LIDO CatalogController.java:32](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogController.java#L32) |
| `GET /api/v1/store-cover-submissions/{id}/image` | [LIDO StoreAssetController.java:87](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreAssetController.java#L87) |
| `GET /api/v1/store-locations` | [LIDO CatalogController.java:38](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogController.java#L38) |
| `GET /api/v1/stores` | [LIDO CatalogController.java:47](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogController.java#L47) |
| `GET /api/v1/stores/{id}/availability` | [LIDO BookingAvailabilityController.java:38](../Backend/src/main/java/br/com/fooddelivery/catalog/BookingAvailabilityController.java#L38) |
| `GET /api/v1/stores/{id}/booking-policy` | [LIDO BookingAvailabilityController.java:24](../Backend/src/main/java/br/com/fooddelivery/catalog/BookingAvailabilityController.java#L24) |
| `GET /api/v1/stores/{id}/hours` | [LIDO CatalogController.java:92](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogController.java#L92) |
| `GET /api/v1/stores/{id}/items` | [LIDO CatalogController.java:54](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogController.java#L54) |
| `GET /api/v1/stores/{id}/professionals` | [LIDO CatalogController.java:114](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogController.java#L114) |
| `GET /api/v1/support/tickets/mine` | [LIDO SupportTicketController.java:31](../Backend/src/main/java/br/com/fooddelivery/support/SupportTicketController.java#L31) |
| `GET /api/v1/support/tickets/{id}` | [LIDO SupportTicketController.java:54](../Backend/src/main/java/br/com/fooddelivery/support/SupportTicketController.java#L54) |
| `GET /api/v1/webhooks/whatsapp` | [LIDO WhatsAppController.java:25](../Backend/src/main/java/br/com/fooddelivery/whatsapp/WhatsAppController.java#L25) |
| `PATCH /api/v1/account/addresses/{id}/default` | [LIDO CustomerAddressController.java:57](../Backend/src/main/java/br/com/fooddelivery/identity/CustomerAddressController.java#L57) |
| `PATCH /api/v1/account/notifications/{id}/read` | [LIDO NotificationController.java:20](../Backend/src/main/java/br/com/fooddelivery/notifications/NotificationController.java#L20) |
| `PATCH /api/v1/admin/accounts/{id}/active` | [LIDO AdminController.java:156](../Backend/src/main/java/br/com/fooddelivery/admin/AdminController.java#L156) |
| `PATCH /api/v1/admin/accounts/{id}/roles/{role}` | [LIDO AdminController.java:172](../Backend/src/main/java/br/com/fooddelivery/admin/AdminController.java#L172) |
| `PATCH /api/v1/admin/operator-applications/{id}/approve` | [LIDO AdminController.java:205](../Backend/src/main/java/br/com/fooddelivery/admin/AdminController.java#L205) |
| `PATCH /api/v1/admin/operator-applications/{id}/reject` | [LIDO AdminController.java:216](../Backend/src/main/java/br/com/fooddelivery/admin/AdminController.java#L216) |
| `PATCH /api/v1/admin/operators/{id}/activate` | [LIDO AdminController.java:245](../Backend/src/main/java/br/com/fooddelivery/admin/AdminController.java#L245) |
| `PATCH /api/v1/admin/operators/{id}/deactivate` | [LIDO AdminController.java:227](../Backend/src/main/java/br/com/fooddelivery/admin/AdminController.java#L227) |
| `PATCH /api/v1/admin/platform-requests/{id}/review` | [LIDO PlatformRequestController.java:48](../Backend/src/main/java/br/com/fooddelivery/platform/PlatformRequestController.java#L48) |
| `PATCH /api/v1/admin/store-covers/{id}/review` | [LIDO StoreAssetController.java:71](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreAssetController.java#L71) |
| `PATCH /api/v1/admin/stores/{id}/active` | [LIDO AdminController.java:282](../Backend/src/main/java/br/com/fooddelivery/admin/AdminController.java#L282) |
| `PATCH /api/v1/admin/stores/{id}/approval` | [LIDO AdminController.java:269](../Backend/src/main/java/br/com/fooddelivery/admin/AdminController.java#L269) |
| `PATCH /api/v1/admin/stores/{id}/commission` | [LIDO AdminController.java:293](../Backend/src/main/java/br/com/fooddelivery/admin/AdminController.java#L293) |
| `PATCH /api/v1/admin/support-tickets/{id}/status` | [LIDO SupportTicketController.java:102](../Backend/src/main/java/br/com/fooddelivery/support/SupportTicketController.java#L102) |
| `PATCH /api/v1/courier/deliveries/{id}` | [LIDO DeliveryController.java:24](../Backend/src/main/java/br/com/fooddelivery/delivery/DeliveryController.java#L24) |
| `PATCH /api/v1/courier/deliveries/{id}/location` | [LIDO DeliveryController.java:26](../Backend/src/main/java/br/com/fooddelivery/delivery/DeliveryController.java#L26) |
| `PATCH /api/v1/merchant/orders/{id}/cancellation-request` | [LIDO OrderController.java:92](../Backend/src/main/java/br/com/fooddelivery/orders/OrderController.java#L92) |
| `PATCH /api/v1/merchant/orders/{id}/status` | [LIDO OrderController.java:100](../Backend/src/main/java/br/com/fooddelivery/orders/OrderController.java#L100) |
| `PATCH /api/v1/merchant/professionals/{id}/active` | [LIDO CatalogController.java:133](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogController.java#L133) |
| `PATCH /api/v1/merchant/reservations/{id}` | [LIDO ReservationController.java:191](../Backend/src/main/java/br/com/fooddelivery/reservations/ReservationController.java#L191) |
| `PATCH /api/v1/merchant/reservations/{id}/cancellation-request` | [LIDO ReservationController.java:176](../Backend/src/main/java/br/com/fooddelivery/reservations/ReservationController.java#L176) |
| `POST /api/v1/account/addresses` | [LIDO CustomerAddressController.java:32](../Backend/src/main/java/br/com/fooddelivery/identity/CustomerAddressController.java#L32) |
| `POST /api/v1/account/operator-applications` | [LIDO ProfileController.java:20](../Backend/src/main/java/br/com/fooddelivery/identity/ProfileController.java#L20) |
| `POST /api/v1/account/password` | [LIDO ProfileController.java:21](../Backend/src/main/java/br/com/fooddelivery/identity/ProfileController.java#L21) |
| `POST /api/v1/account/phone-verification` | [LIDO ProfileController.java:22](../Backend/src/main/java/br/com/fooddelivery/identity/ProfileController.java#L22) |
| `POST /api/v1/account/phone-verification/confirm` | [LIDO ProfileController.java:23](../Backend/src/main/java/br/com/fooddelivery/identity/ProfileController.java#L23) |
| `POST /api/v1/account/platform-requests/cities` | [LIDO PlatformRequestController.java:36](../Backend/src/main/java/br/com/fooddelivery/platform/PlatformRequestController.java#L36) |
| `POST /api/v1/account/platform-requests/roles` | [LIDO PlatformRequestController.java:26](../Backend/src/main/java/br/com/fooddelivery/platform/PlatformRequestController.java#L26) |
| `POST /api/v1/account/whatsapp-link` | [LIDO WhatsAppController.java:22](../Backend/src/main/java/br/com/fooddelivery/whatsapp/WhatsAppController.java#L22) |
| `POST /api/v1/admin/accounts/{id}/password-reset` | [LIDO AdminController.java:188](../Backend/src/main/java/br/com/fooddelivery/admin/AdminController.java#L188) |
| `POST /api/v1/admin/courier-finance/payouts/{id}/decision` | [LIDO CourierFinanceController.java:22](../Backend/src/main/java/br/com/fooddelivery/finance/CourierFinanceController.java#L22) |
| `POST /api/v1/admin/courier-finance/payouts/{id}/paid` | [LIDO CourierFinanceController.java:23](../Backend/src/main/java/br/com/fooddelivery/finance/CourierFinanceController.java#L23) |
| `POST /api/v1/admin/courier-finance/policy` | [LIDO CourierFinanceController.java:21](../Backend/src/main/java/br/com/fooddelivery/finance/CourierFinanceController.java#L21) |
| `POST /api/v1/admin/mfa/begin` | [LIDO AdminMfaController.java:17](../Backend/src/main/java/br/com/fooddelivery/admin/AdminMfaController.java#L17) |
| `POST /api/v1/admin/mfa/disable` | [LIDO AdminMfaController.java:19](../Backend/src/main/java/br/com/fooddelivery/admin/AdminMfaController.java#L19) |
| `POST /api/v1/admin/mfa/enable` | [LIDO AdminMfaController.java:18](../Backend/src/main/java/br/com/fooddelivery/admin/AdminMfaController.java#L18) |
| `POST /api/v1/admin/operators` | [LIDO AdminController.java:97](../Backend/src/main/java/br/com/fooddelivery/admin/AdminController.java#L97) |
| `POST /api/v1/admin/payment-reconciliations/{paymentId}` | [LIDO ReconciliationController.java:16](../Backend/src/main/java/br/com/fooddelivery/admin/ReconciliationController.java#L16) |
| `POST /api/v1/admin/service-cities` | [LIDO AdminCoverageController.java:29](../Backend/src/main/java/br/com/fooddelivery/admin/AdminCoverageController.java#L29) |
| `POST /api/v1/admin/store-categories` | [LIDO AdminCategoryController.java:37](../Backend/src/main/java/br/com/fooddelivery/admin/AdminCategoryController.java#L37) |
| `POST /api/v1/admin/stores/{id}/hours/preview` | [LIDO CatalogController.java:88](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogController.java#L88) |
| `POST /api/v1/admin/stores/{id}/professionals/{pid}/availability/preview` | [LIDO BookingAvailabilityController.java:35](../Backend/src/main/java/br/com/fooddelivery/catalog/BookingAvailabilityController.java#L35) |
| `POST /api/v1/admin/support-tickets/{id}/messages` | [LIDO SupportTicketController.java:91](../Backend/src/main/java/br/com/fooddelivery/support/SupportTicketController.java#L91) |
| `POST /api/v1/auth/login` | [LIDO AuthController.java:47](../Backend/src/main/java/br/com/fooddelivery/identity/AuthController.java#L47) |
| `POST /api/v1/auth/logout` | [LIDO AuthController.java:52](../Backend/src/main/java/br/com/fooddelivery/identity/AuthController.java#L52) |
| `POST /api/v1/auth/operator-applications` | [LIDO AuthController.java:41](../Backend/src/main/java/br/com/fooddelivery/identity/AuthController.java#L41) |
| `POST /api/v1/auth/password-recovery` | [LIDO AuthController.java:57](../Backend/src/main/java/br/com/fooddelivery/identity/AuthController.java#L57) |
| `POST /api/v1/auth/password-recovery/reset` | [LIDO AuthController.java:64](../Backend/src/main/java/br/com/fooddelivery/identity/AuthController.java#L64) |
| `POST /api/v1/auth/register` | [LIDO AuthController.java:34](../Backend/src/main/java/br/com/fooddelivery/identity/AuthController.java#L34) |
| `POST /api/v1/courier/offers/{id}/accept` | [LIDO DeliveryController.java:22](../Backend/src/main/java/br/com/fooddelivery/delivery/DeliveryController.java#L22) |
| `POST /api/v1/courier/payout-code` | [LIDO CourierFinanceController.java:17](../Backend/src/main/java/br/com/fooddelivery/finance/CourierFinanceController.java#L17) |
| `POST /api/v1/courier/payouts` | [LIDO CourierFinanceController.java:18](../Backend/src/main/java/br/com/fooddelivery/finance/CourierFinanceController.java#L18) |
| `POST /api/v1/courier/payouts/{id}/cancel` | [LIDO CourierFinanceController.java:19](../Backend/src/main/java/br/com/fooddelivery/finance/CourierFinanceController.java#L19) |
| `POST /api/v1/deliveries/{id}/messages` | [LIDO OperationMessageController.java:121](../Backend/src/main/java/br/com/fooddelivery/communication/OperationMessageController.java#L121) |
| `POST /api/v1/demo/payments/{id}/{outcome}` | [LIDO DemoController.java:28](../Backend/src/main/java/br/com/fooddelivery/config/DemoController.java#L28) |
| `POST /api/v1/demo/whatsapp` | [LIDO DemoWhatsAppController.java:11](../Backend/src/main/java/br/com/fooddelivery/whatsapp/DemoWhatsAppController.java#L11) |
| `POST /api/v1/dev/payments/{id}/approve` | [LIDO DevelopmentPaymentController.java:15](../Backend/src/main/java/br/com/fooddelivery/payments/DevelopmentPaymentController.java#L15) |
| `POST /api/v1/dev/reservations/{id}/approve-payment` | [LIDO DevelopmentReservationPaymentController.java:17](../Backend/src/main/java/br/com/fooddelivery/reservations/DevelopmentReservationPaymentController.java#L17) |
| `POST /api/v1/merchant/orders/{orderId}/delivery` | [LIDO DeliveryController.java:17](../Backend/src/main/java/br/com/fooddelivery/delivery/DeliveryController.java#L17) |
| `POST /api/v1/merchant/stores` | [LIDO CatalogController.java:59](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogController.java#L59) |
| `POST /api/v1/merchant/stores/{id}/cover` | [LIDO StoreAssetController.java:38](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreAssetController.java#L38) |
| `POST /api/v1/merchant/stores/{id}/hours/preview` | [LIDO CatalogController.java:82](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogController.java#L82) |
| `POST /api/v1/merchant/stores/{id}/items` | [LIDO CatalogController.java:102](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogController.java#L102) |
| `POST /api/v1/merchant/stores/{id}/professionals` | [LIDO CatalogController.java:123](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogController.java#L123) |
| `POST /api/v1/merchant/stores/{id}/professionals/{pid}/availability/preview` | [LIDO BookingAvailabilityController.java:31](../Backend/src/main/java/br/com/fooddelivery/catalog/BookingAvailabilityController.java#L31) |
| `POST /api/v1/merchant/stores/{id}/resubmit` | [LIDO CatalogController.java:70](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogController.java#L70) |
| `POST /api/v1/merchant/stores/{storeId}/mercadopago/connect` | [LIDO MercadoPagoAccountController.java:18](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoAccountController.java#L18) |
| `POST /api/v1/orders` | [LIDO OrderController.java:45](../Backend/src/main/java/br/com/fooddelivery/orders/OrderController.java#L45) |
| `POST /api/v1/orders/{id}/cancel` | [LIDO OrderController.java:76](../Backend/src/main/java/br/com/fooddelivery/orders/OrderController.java#L76) |
| `POST /api/v1/orders/{id}/cancellation-request` | [LIDO OrderController.java:84](../Backend/src/main/java/br/com/fooddelivery/orders/OrderController.java#L84) |
| `POST /api/v1/orders/{id}/messages` | [LIDO OperationMessageController.java:64](../Backend/src/main/java/br/com/fooddelivery/communication/OperationMessageController.java#L64) |
| `POST /api/v1/payments/{id}/checkout` | [LIDO PaymentController.java:17](../Backend/src/main/java/br/com/fooddelivery/payments/PaymentController.java#L17) |
| `POST /api/v1/payments/{id}/sync` | [LIDO PaymentController.java:31](../Backend/src/main/java/br/com/fooddelivery/payments/PaymentController.java#L31) |
| `POST /api/v1/reservations` | [LIDO ReservationController.java:62](../Backend/src/main/java/br/com/fooddelivery/reservations/ReservationController.java#L62) |
| `POST /api/v1/reservations/{id}/cancel` | [LIDO ReservationController.java:131](../Backend/src/main/java/br/com/fooddelivery/reservations/ReservationController.java#L131) |
| `POST /api/v1/reservations/{id}/cancellation-request` | [LIDO ReservationController.java:155](../Backend/src/main/java/br/com/fooddelivery/reservations/ReservationController.java#L155) |
| `POST /api/v1/reservations/{id}/messages` | [LIDO OperationMessageController.java:94](../Backend/src/main/java/br/com/fooddelivery/communication/OperationMessageController.java#L94) |
| `POST /api/v1/support/tickets` | [LIDO SupportTicketController.java:39](../Backend/src/main/java/br/com/fooddelivery/support/SupportTicketController.java#L39) |
| `POST /api/v1/support/tickets/{id}/messages` | [LIDO SupportTicketController.java:59](../Backend/src/main/java/br/com/fooddelivery/support/SupportTicketController.java#L59) |
| `POST /api/v1/webhooks/mercadopago` | [LIDO MercadoPagoWebhookController.java:36](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoWebhookController.java#L36) |
| `POST /api/v1/webhooks/whatsapp` | [LIDO WhatsAppController.java:27](../Backend/src/main/java/br/com/fooddelivery/whatsapp/WhatsAppController.java#L27) |
| `PUT /api/v1/account/addresses/{id}` | [LIDO CustomerAddressController.java:45](../Backend/src/main/java/br/com/fooddelivery/identity/CustomerAddressController.java#L45) |
| `PUT /api/v1/account/profile` | [LIDO ProfileController.java:19](../Backend/src/main/java/br/com/fooddelivery/identity/ProfileController.java#L19) |
| `PUT /api/v1/admin/accounts/{id}/profile` | [LIDO AdminController.java:50](../Backend/src/main/java/br/com/fooddelivery/admin/AdminController.java#L50) |
| `PUT /api/v1/admin/integration-settings` | [LIDO IntegrationSettingsController.java:14](../Backend/src/main/java/br/com/fooddelivery/admin/IntegrationSettingsController.java#L14) |
| `PUT /api/v1/admin/service-cities/{id}` | [LIDO AdminCoverageController.java:42](../Backend/src/main/java/br/com/fooddelivery/admin/AdminCoverageController.java#L42) |
| `PUT /api/v1/admin/stores/{id}/booking-policy` | [LIDO BookingAvailabilityController.java:28](../Backend/src/main/java/br/com/fooddelivery/catalog/BookingAvailabilityController.java#L28) |
| `PUT /api/v1/admin/stores/{id}/hours` | [LIDO CatalogController.java:90](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogController.java#L90) |
| `PUT /api/v1/admin/stores/{id}/professionals/{pid}/availability` | [LIDO BookingAvailabilityController.java:36](../Backend/src/main/java/br/com/fooddelivery/catalog/BookingAvailabilityController.java#L36) |
| `PUT /api/v1/admin/stores/{id}/profile` | [LIDO AdminController.java:82](../Backend/src/main/java/br/com/fooddelivery/admin/AdminController.java#L82) |
| `PUT /api/v1/merchant/items/{id}` | [LIDO CatalogController.java:139](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogController.java#L139) |
| `PUT /api/v1/merchant/professionals/{id}` | [LIDO CatalogController.java:127](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogController.java#L127) |
| `PUT /api/v1/merchant/stores/{id}` | [LIDO CatalogController.java:72](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogController.java#L72) |
| `PUT /api/v1/merchant/stores/{id}/booking-policy` | [LIDO BookingAvailabilityController.java:26](../Backend/src/main/java/br/com/fooddelivery/catalog/BookingAvailabilityController.java#L26) |
| `PUT /api/v1/merchant/stores/{id}/hours` | [LIDO CatalogController.java:84](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogController.java#L84) |
| `PUT /api/v1/merchant/stores/{id}/professionals/{pid}/availability` | [LIDO BookingAvailabilityController.java:32](../Backend/src/main/java/br/com/fooddelivery/catalog/BookingAvailabilityController.java#L32) |

## Variáveis sem valores

| Identificador | Fonte |
|---|---|
| `APP_ADMIN_EMAIL` | [LIDO persistente.py:42](../deploy/persistente.py#L42) |
| `APP_ADMIN_EMAIL` | [LIDO render.yaml:37](../render.yaml#L37) |
| `APP_ADMIN_PASSWORD` | [LIDO persistente.py:43](../deploy/persistente.py#L43) |
| `APP_ADMIN_PASSWORD` | [LIDO render.yaml:39](../render.yaml#L39) |
| `APP_SECURITY_CLIENT_ADDRESS_HEADER` | [LIDO persistente.py:65](../deploy/persistente.py#L65) |
| `AUTH_COOKIE_SECURE` | [LIDO application.yml:49](../Backend/src/main/resources/application.yml#L49) |
| `AUTH_COOKIE_SECURE` | [LIDO application.yml:150](../Backend/src/main/resources/application.yml#L150) |
| `AUTH_COOKIE_SECURE` | [LIDO persistente.py:59](../deploy/persistente.py#L59) |
| `DATABASE_PASSWORD` | [LIDO application.yml:89](../Backend/src/main/resources/application.yml#L89) |
| `DATABASE_PASSWORD` | [LIDO application.yml:131](../Backend/src/main/resources/application.yml#L131) |
| `DATABASE_PASSWORD` | [LIDO persistente.py:36](../deploy/persistente.py#L36) |
| `DATABASE_PASSWORD` | [LIDO persistente.py:40](../deploy/persistente.py#L40) |
| `DATABASE_PASSWORD` | [LIDO render.yaml:27](../render.yaml#L27) |
| `DATABASE_POOL_SIZE` | [LIDO application.yml:93](../Backend/src/main/resources/application.yml#L93) |
| `DATABASE_POOL_SIZE` | [LIDO application.yml:135](../Backend/src/main/resources/application.yml#L135) |
| `DATABASE_POOL_SIZE` | [LIDO render.yaml:17](../render.yaml#L17) |
| `DATABASE_SCHEMA` | [LIDO application.yml:92](../Backend/src/main/resources/application.yml#L92) |
| `DATABASE_SCHEMA` | [LIDO application.yml:97](../Backend/src/main/resources/application.yml#L97) |
| `DATABASE_SCHEMA` | [LIDO application.yml:98](../Backend/src/main/resources/application.yml#L98) |
| `DATABASE_SCHEMA` | [LIDO application.yml:134](../Backend/src/main/resources/application.yml#L134) |
| `DATABASE_SCHEMA` | [LIDO application.yml:139](../Backend/src/main/resources/application.yml#L139) |
| `DATABASE_SCHEMA` | [LIDO application.yml:140](../Backend/src/main/resources/application.yml#L140) |
| `DATABASE_SCHEMA` | [LIDO persistente.py:28](../deploy/persistente.py#L28) |
| `DATABASE_SCHEMA` | [LIDO render.yaml:15](../render.yaml#L15) |
| `DATABASE_URL` | [LIDO application.yml:87](../Backend/src/main/resources/application.yml#L87) |
| `DATABASE_URL` | [LIDO application.yml:129](../Backend/src/main/resources/application.yml#L129) |
| `DATABASE_URL` | [LIDO persistente.py:19](../deploy/persistente.py#L19) |
| `DATABASE_URL` | [LIDO render.yaml:23](../render.yaml#L23) |
| `DATABASE_USERNAME` | [LIDO application.yml:88](../Backend/src/main/resources/application.yml#L88) |
| `DATABASE_USERNAME` | [LIDO application.yml:130](../Backend/src/main/resources/application.yml#L130) |
| `DATABASE_USERNAME` | [LIDO persistente.py:30](../deploy/persistente.py#L30) |
| `DATABASE_USERNAME` | [LIDO render.yaml:25](../render.yaml#L25) |
| `FOODDELIVERY_ALLOWED_ORIGINS` | [LIDO application.yml:31](../Backend/src/main/resources/application.yml#L31) |
| `FOODDELIVERY_ALLOWED_ORIGINS` | [LIDO persistente.py:60](../deploy/persistente.py#L60) |
| `FRONTEND_URL` | [LIDO application.yml:57](../Backend/src/main/resources/application.yml#L57) |
| `FRONTEND_URL` | [LIDO persistente.py:60](../deploy/persistente.py#L60) |
| `JWT_SECRET` | [LIDO application.yml:51](../Backend/src/main/resources/application.yml#L51) |
| `JWT_SECRET` | [LIDO application.yml:149](../Backend/src/main/resources/application.yml#L149) |
| `JWT_SECRET` | [LIDO persistente.py:46](../deploy/persistente.py#L46) |
| `JWT_SECRET` | [LIDO render.yaml:33](../render.yaml#L33) |
| `MANAGEMENT_ENDPOINT_HEALTH_GROUP_READINESS_INCLUDE` | [LIDO persistente.py:66](../deploy/persistente.py#L66) |
| `MANAGEMENT_ENDPOINT_HEALTH_SHOW_DETAILS` | [LIDO persistente.py:67](../deploy/persistente.py#L67) |
| `MP_CLIENT_ID` | [LIDO application.yml:54](../Backend/src/main/resources/application.yml#L54) |
| `MP_CLIENT_SECRET` | [LIDO application.yml:55](../Backend/src/main/resources/application.yml#L55) |
| `MP_NOTIFICATION_BASE_URL` | [LIDO application.yml:60](../Backend/src/main/resources/application.yml#L60) |
| `MP_NOTIFICATION_BASE_URL` | [LIDO persistente.py:63](../deploy/persistente.py#L63) |
| `MP_REDIRECT_URI` | [LIDO application.yml:56](../Backend/src/main/resources/application.yml#L56) |
| `MP_REDIRECT_URI` | [LIDO persistente.py:62](../deploy/persistente.py#L62) |
| `MP_SANDBOX` | [LIDO application.yml:61](../Backend/src/main/resources/application.yml#L61) |
| `MP_SANDBOX` | [LIDO persistente.py:61](../deploy/persistente.py#L61) |
| `MP_TEST_WEBHOOK_SIGNATURE` | [LIDO application.yml:62](../Backend/src/main/resources/application.yml#L62) |
| `MP_TEST_WEBHOOK_SIGNATURE` | [LIDO persistente.py:61](../deploy/persistente.py#L61) |
| `MP_TOKEN_ENCRYPTION_KEY` | [LIDO application.yml:58](../Backend/src/main/resources/application.yml#L58) |
| `MP_WEBHOOK_SECRET` | [LIDO application.yml:59](../Backend/src/main/resources/application.yml#L59) |
| `PATH` | [LIDO persistente.py:79](../deploy/persistente.py#L79) |
| `PORT` | [LIDO application.yml:65](../Backend/src/main/resources/application.yml#L65) |
| `PORT` | [LIDO Dockerfile.homologacao:17](../deploy/Dockerfile.homologacao#L17) |
| `PORT` | [LIDO Dockerfile.persistente:28](../deploy/Dockerfile.persistente#L28) |
| `PORT` | [LIDO persistente.py:79](../deploy/persistente.py#L79) |
| `PRIVATE_CONFIG_ENCRYPTION_KEY` | [LIDO application.yml:29](../Backend/src/main/resources/application.yml#L29) |
| `PRIVATE_CONFIG_ENCRYPTION_KEY` | [LIDO persistente.py:46](../deploy/persistente.py#L46) |
| `PRIVATE_CONFIG_ENCRYPTION_KEY` | [LIDO render.yaml:35](../render.yaml#L35) |
| `RECOVERY_EMAIL_FROM` | [LIDO application.yml:33](../Backend/src/main/resources/application.yml#L33) |
| `RENDER_EXTERNAL_URL` | [LIDO persistente.py:14](../deploy/persistente.py#L14) |
| `SERVER_ADDRESS` | [LIDO persistente.py:64](../deploy/persistente.py#L64) |
| `SERVER_PORT` | [LIDO persistente.py:64](../deploy/persistente.py#L64) |
| `SMTP_AUTH` | [LIDO application.yml:22](../Backend/src/main/resources/application.yml#L22) |
| `SMTP_HOST` | [LIDO application.yml:17](../Backend/src/main/resources/application.yml#L17) |
| `SMTP_PASSWORD` | [LIDO application.yml:20](../Backend/src/main/resources/application.yml#L20) |
| `SMTP_PORT` | [LIDO application.yml:18](../Backend/src/main/resources/application.yml#L18) |
| `SMTP_STARTTLS` | [LIDO application.yml:23](../Backend/src/main/resources/application.yml#L23) |
| `SMTP_USERNAME` | [LIDO application.yml:19](../Backend/src/main/resources/application.yml#L19) |
| `SPRING_FLYWAY_PASSWORD` | [LIDO persistente.py:35](../deploy/persistente.py#L35) |
| `SPRING_FLYWAY_PASSWORD` | [LIDO persistente.py:36](../deploy/persistente.py#L36) |
| `SPRING_FLYWAY_USER` | [LIDO persistente.py:34](../deploy/persistente.py#L34) |
| `SPRING_PROFILES_ACTIVE` | [LIDO persistente.py:57](../deploy/persistente.py#L57) |
| `SPRING_PROFILES_ACTIVE` | [LIDO persistente.py:59](../deploy/persistente.py#L59) |
| `SPRING_PROFILES_ACTIVE` | [LIDO render.yaml:13](../render.yaml#L13) |
| `STORE_ASSETS_DIR` | [LIDO application.yml:47](../Backend/src/main/resources/application.yml#L47) |
| `STORE_ASSETS_PROVIDER` | [LIDO application.yml:42](../Backend/src/main/resources/application.yml#L42) |
| `STORE_ASSETS_PROVIDER` | [LIDO persistente.py:53](../deploy/persistente.py#L53) |
| `STORE_ASSETS_PROVIDER` | [LIDO render.yaml:19](../render.yaml#L19) |
| `SUPABASE_PROJECT_URL` | [LIDO application.yml:44](../Backend/src/main/resources/application.yml#L44) |
| `SUPABASE_PROJECT_URL` | [LIDO persistente.py:54](../deploy/persistente.py#L54) |
| `SUPABASE_PROJECT_URL` | [LIDO render.yaml:29](../render.yaml#L29) |
| `SUPABASE_SECRET_KEY` | [LIDO application.yml:46](../Backend/src/main/resources/application.yml#L46) |
| `SUPABASE_SECRET_KEY` | [LIDO persistente.py:55](../deploy/persistente.py#L55) |
| `SUPABASE_SECRET_KEY` | [LIDO render.yaml:31](../render.yaml#L31) |
| `SUPABASE_SERVICE_ROLE_KEY` | [LIDO application.yml:46](../Backend/src/main/resources/application.yml#L46) |
| `SUPABASE_SERVICE_ROLE_KEY` | [LIDO persistente.py:55](../deploy/persistente.py#L55) |
| `SUPABASE_STORAGE_BUCKET` | [LIDO application.yml:45](../Backend/src/main/resources/application.yml#L45) |
| `SUPABASE_STORAGE_BUCKET` | [LIDO render.yaml:21](../render.yaml#L21) |
| `WHATSAPP_ACCESS_TOKEN` | [LIDO application.yml:38](../Backend/src/main/resources/application.yml#L38) |
| `WHATSAPP_CLOUD_ENABLED` | [LIDO application.yml:35](../Backend/src/main/resources/application.yml#L35) |
| `WHATSAPP_GRAPH_VERSION` | [LIDO application.yml:36](../Backend/src/main/resources/application.yml#L36) |
| `WHATSAPP_OTP_TEMPLATE` | [LIDO application.yml:39](../Backend/src/main/resources/application.yml#L39) |
| `WHATSAPP_PHONE_NUMBER_ID` | [LIDO application.yml:37](../Backend/src/main/resources/application.yml#L37) |
| `WHATSAPP_TEMPLATE_LANGUAGE` | [LIDO application.yml:40](../Backend/src/main/resources/application.yml#L40) |
| `XDG_CONFIG_HOME` | [LIDO persistente.py:81](../deploy/persistente.py#L81) |
| `XDG_DATA_HOME` | [LIDO persistente.py:82](../deploy/persistente.py#L82) |

## Migrações por variante

| Identificador | Fonte |
|---|---|
| `V10__account_credential_version.sql` | [LIDO V10__account_credential_version.sql:1](../Backend/src/main/resources/db/migration-common/V10__account_credential_version.sql#L1) |
| `V11__operation_messages.sql` | [LIDO V11__operation_messages.sql:1](../Backend/src/main/resources/db/migration-common/V11__operation_messages.sql#L1) |
| `V12__support_tickets.sql` | [LIDO V12__support_tickets.sql:1](../Backend/src/main/resources/db/migration-common/V12__support_tickets.sql#L1) |
| `V13__account_platform_requests.sql` | [LIDO V13__account_platform_requests.sql:1](../Backend/src/main/resources/db/migration-common/V13__account_platform_requests.sql#L1) |
| `V14__password_recovery.sql` | [LIDO V14__password_recovery.sql:1](../Backend/src/main/resources/db/migration-common/V14__password_recovery.sql#L1) |
| `V15__service_payment_options.sql` | [LIDO V15__service_payment_options.sql:1](../Backend/src/main/resources/db/migration-common/V15__service_payment_options.sql#L1) |
| `V16__administrator_store_categories.sql` | [LIDO V16__administrator_store_categories.sql:1](../Backend/src/main/resources/db/migration-common/V16__administrator_store_categories.sql#L1) |
| `V17__store_professionals_and_soft_delete.sql` | [LIDO V17__store_professionals_and_soft_delete.sql:1](../Backend/src/main/resources/db/migration-common/V17__store_professionals_and_soft_delete.sql#L1) |
| `V18__notification_navigation_targets.sql` | [LIDO V18__notification_navigation_targets.sql:1](../Backend/src/main/resources/db/migration-common/V18__notification_navigation_targets.sql#L1) |
| `V19__store_operating_hours.sql` | [LIDO V19__store_operating_hours.sql:1](../Backend/src/main/resources/db/migration-common/V19__store_operating_hours.sql#L1) |
| `V1__initial_schema.sql` | [LIDO V1__initial_schema.sql:1](../Backend/src/main/resources/db/migration-common/V1__initial_schema.sql#L1) |
| `V20__reservation_capacity_and_service_duration.sql` | [LIDO V20__reservation_capacity_and_service_duration.sql:1](../Backend/src/main/resources/db/migration-common/V20__reservation_capacity_and_service_duration.sql#L1) |
| `V21__customer_cancellation_requests.sql` | [LIDO V21__customer_cancellation_requests.sql:1](../Backend/src/main/resources/db/migration-common/V21__customer_cancellation_requests.sql#L1) |
| `V22__store_map_coordinates.sql` | [LIDO V22__store_map_coordinates.sql:1](../Backend/src/main/resources/db/migration-common/V22__store_map_coordinates.sql#L1) |
| `V23__admin_audit_events.sql` | [LIDO V23__admin_audit_events.sql:1](../Backend/src/main/resources/db/migration-common/V23__admin_audit_events.sql#L1) |
| `V24__store_cover_moderation.sql` | [LIDO V24__store_cover_moderation.sql:1](../Backend/src/main/resources/db/migration-common/V24__store_cover_moderation.sql#L1) |
| `V25__store_fulfillment_options.sql` | [LIDO V25__store_fulfillment_options.sql:1](../Backend/src/main/resources/db/migration-common/V25__store_fulfillment_options.sql#L1) |
| `V26__reservation_hours_change_notice.sql` | [LIDO V26__reservation_hours_change_notice.sql:1](../Backend/src/main/resources/db/migration-common/V26__reservation_hours_change_notice.sql#L1) |
| `V27__courier_finance.sql` | [LIDO V27__courier_finance.sql:1](../Backend/src/main/resources/db/migration-common/V27__courier_finance.sql#L1) |
| `V28__payment_reconciliation.sql` | [LIDO V28__payment_reconciliation.sql:1](../Backend/src/main/resources/db/migration-common/V28__payment_reconciliation.sql#L1) |
| `V29__private_configuration_and_admin_mfa.sql` | [LIDO V29__private_configuration_and_admin_mfa.sql:1](../Backend/src/main/resources/db/migration-common/V29__private_configuration_and_admin_mfa.sql#L1) |
| `V2__account_profiles_and_notifications.sql` | [LIDO V2__account_profiles_and_notifications.sql:1](../Backend/src/main/resources/db/migration-common/V2__account_profiles_and_notifications.sql#L1) |
| `V30__professional_availability_and_booking_policy.sql` | [LIDO V30__professional_availability_and_booking_policy.sql:1](../Backend/src/main/resources/db/migration-common/V30__professional_availability_and_booking_policy.sql#L1) |
| `V31__whatsapp_commerce.sql` | [LIDO V31__whatsapp_commerce.sql:1](../Backend/src/main/resources/db/migration-common/V31__whatsapp_commerce.sql#L1) |
| `V32__shared_rate_limits.sql` | [LIDO V32__shared_rate_limits.sql:1](../Backend/src/main/resources/db/migration-postgres/V32__shared_rate_limits.sql#L1) |
| `V33__order_totals_and_domains.sql` | [LIDO V33__order_totals_and_domains.sql:1](../Backend/src/main/resources/db/migration-h2/V33__order_totals_and_domains.sql#L1) |
| `V33__order_totals_and_domains.sql` | [LIDO V33__order_totals_and_domains.sql:1](../Backend/src/main/resources/db/migration-postgres/V33__order_totals_and_domains.sql#L1) |
| `V3__marketplace_payment_support.sql` | [LIDO V3__marketplace_payment_support.sql:1](../Backend/src/main/resources/db/migration-common/V3__marketplace_payment_support.sql#L1) |
| `V4__payment_expiration_and_reservation_capacity.sql` | [LIDO V4__payment_expiration_and_reservation_capacity.sql:1](../Backend/src/main/resources/db/migration-common/V4__payment_expiration_and_reservation_capacity.sql#L1) |
| `V5__refund_tracking.sql` | [LIDO V5__refund_tracking.sql:1](../Backend/src/main/resources/db/migration-common/V5__refund_tracking.sql#L1) |
| `V6__operator_applications_and_store_branding.sql` | [LIDO V6__operator_applications_and_store_branding.sql:1](../Backend/src/main/resources/db/migration-common/V6__operator_applications_and_store_branding.sql#L1) |
| `V7__customer_address_book.sql` | [LIDO V7__customer_address_book.sql:1](../Backend/src/main/resources/db/migration-common/V7__customer_address_book.sql#L1) |
| `V8__delivery_location_sharing.sql` | [LIDO V8__delivery_location_sharing.sql:1](../Backend/src/main/resources/db/migration-common/V8__delivery_location_sharing.sql#L1) |
| `V9__account_security_and_store_location.sql` | [LIDO V9__account_security_and_store_location.sql:1](../Backend/src/main/resources/db/migration-h2/V9__account_security_and_store_location.sql#L1) |
| `V9__account_security_and_store_location.sql` | [LIDO V9__account_security_and_store_location.sql:1](../Backend/src/main/resources/db/migration-postgres/V9__account_security_and_store_location.sql#L1) |

## Tabelas declaradas pelas migrações

| Identificador | Fonte |
|---|---|
| `account_notifications` | [LIDO V2__account_profiles_and_notifications.sql:7](../Backend/src/main/resources/db/migration-common/V2__account_profiles_and_notifications.sql#L7) |
| `accounts` | [LIDO V1__initial_schema.sql:1](../Backend/src/main/resources/db/migration-common/V1__initial_schema.sql#L1) |
| `admin_audit_events` | [LIDO V23__admin_audit_events.sql:1](../Backend/src/main/resources/db/migration-common/V23__admin_audit_events.sql#L1) |
| `administrator_mfa` | [LIDO V29__private_configuration_and_admin_mfa.sql:6](../Backend/src/main/resources/db/migration-common/V29__private_configuration_and_admin_mfa.sql#L6) |
| `authentication_rate_windows` | [LIDO V32__shared_rate_limits.sql:1](../Backend/src/main/resources/db/migration-postgres/V32__shared_rate_limits.sql#L1) |
| `catalog_items` | [LIDO V1__initial_schema.sql:27](../Backend/src/main/resources/db/migration-common/V1__initial_schema.sql#L27) |
| `courier_compensation` | [LIDO V27__courier_finance.sql:1](../Backend/src/main/resources/db/migration-common/V27__courier_finance.sql#L1) |
| `courier_earnings` | [LIDO V27__courier_finance.sql:9](../Backend/src/main/resources/db/migration-common/V27__courier_finance.sql#L9) |
| `courier_payouts` | [LIDO V27__courier_finance.sql:17](../Backend/src/main/resources/db/migration-common/V27__courier_finance.sql#L17) |
| `customer_addresses` | [LIDO V7__customer_address_book.sql:1](../Backend/src/main/resources/db/migration-common/V7__customer_address_book.sql#L1) |
| `customer_orders` | [LIDO V1__initial_schema.sql:41](../Backend/src/main/resources/db/migration-common/V1__initial_schema.sql#L41) |
| `delivery_tasks` | [LIDO V1__initial_schema.sql:87](../Backend/src/main/resources/db/migration-common/V1__initial_schema.sql#L87) |
| `marketplace_payment_accounts` | [LIDO V3__marketplace_payment_support.sql:16](../Backend/src/main/resources/db/migration-common/V3__marketplace_payment_support.sql#L16) |
| `operation_messages` | [LIDO V11__operation_messages.sql:4](../Backend/src/main/resources/db/migration-common/V11__operation_messages.sql#L4) |
| `order_lines` | [LIDO V1__initial_schema.sql:55](../Backend/src/main/resources/db/migration-common/V1__initial_schema.sql#L55) |
| `payment_reconciliations` | [LIDO V28__payment_reconciliation.sql:1](../Backend/src/main/resources/db/migration-common/V28__payment_reconciliation.sql#L1) |
| `payments` | [LIDO V1__initial_schema.sql:63](../Backend/src/main/resources/db/migration-common/V1__initial_schema.sql#L63) |
| `platform_requests` | [LIDO V13__account_platform_requests.sql:14](../Backend/src/main/resources/db/migration-common/V13__account_platform_requests.sql#L14) |
| `private_settings` | [LIDO V29__private_configuration_and_admin_mfa.sql:1](../Backend/src/main/resources/db/migration-common/V29__private_configuration_and_admin_mfa.sql#L1) |
| `recovery_codes` | [LIDO V14__password_recovery.sql:3](../Backend/src/main/resources/db/migration-common/V14__password_recovery.sql#L3) |
| `reservation_slots` | [LIDO V4__payment_expiration_and_reservation_capacity.sql:3](../Backend/src/main/resources/db/migration-common/V4__payment_expiration_and_reservation_capacity.sql#L3) |
| `reservations` | [LIDO V1__initial_schema.sql:72](../Backend/src/main/resources/db/migration-common/V1__initial_schema.sql#L72) |
| `service_cities` | [LIDO V13__account_platform_requests.sql:4](../Backend/src/main/resources/db/migration-common/V13__account_platform_requests.sql#L4) |
| `store_categories` | [LIDO V16__administrator_store_categories.sql:1](../Backend/src/main/resources/db/migration-common/V16__administrator_store_categories.sql#L1) |
| `store_cover_submissions` | [LIDO V24__store_cover_moderation.sql:1](../Backend/src/main/resources/db/migration-common/V24__store_cover_moderation.sql#L1) |
| `store_professionals` | [LIDO V17__store_professionals_and_soft_delete.sql:1](../Backend/src/main/resources/db/migration-common/V17__store_professionals_and_soft_delete.sql#L1) |
| `stores` | [LIDO V1__initial_schema.sql:13](../Backend/src/main/resources/db/migration-common/V1__initial_schema.sql#L13) |
| `support_ticket_messages` | [LIDO V12__support_tickets.sql:13](../Backend/src/main/resources/db/migration-common/V12__support_tickets.sql#L13) |
| `support_tickets` | [LIDO V12__support_tickets.sql:1](../Backend/src/main/resources/db/migration-common/V12__support_tickets.sql#L1) |
| `whatsapp_bindings` | [LIDO V31__whatsapp_commerce.sql:1](../Backend/src/main/resources/db/migration-common/V31__whatsapp_commerce.sql#L1) |
| `whatsapp_events` | [LIDO V31__whatsapp_commerce.sql:12](../Backend/src/main/resources/db/migration-common/V31__whatsapp_commerce.sql#L12) |
| `whatsapp_replies` | [LIDO V31__whatsapp_commerce.sql:22](../Backend/src/main/resources/db/migration-common/V31__whatsapp_commerce.sql#L22) |
| `whatsapp_sessions` | [LIDO V31__whatsapp_commerce.sql:7](../Backend/src/main/resources/db/migration-common/V31__whatsapp_commerce.sql#L7) |

## Scripts

| Identificador | Fonte |
|---|---|
| `Backend/scripts/backup-db.sh` | [LIDO backup-db.sh:1](../Backend/scripts/backup-db.sh#L1) |
| `Backend/scripts/backup-offsite.sh` | [LIDO backup-offsite.sh:1](../Backend/scripts/backup-offsite.sh#L1) |
| `Backend/scripts/database-env.sh` | [LIDO database-env.sh:1](../Backend/scripts/database-env.sh#L1) |
| `Backend/scripts/restore-db.sh` | [LIDO restore-db.sh:1](../Backend/scripts/restore-db.sh#L1) |
| `Backend/scripts/restore-offsite.sh` | [LIDO restore-offsite.sh:1](../Backend/scripts/restore-offsite.sh#L1) |
| `Backend/scripts/run-api.sh` | [LIDO run-api.sh:1](../Backend/scripts/run-api.sh#L1) |
| `Backend/scripts/setup-local-postgres.sh` | [LIDO setup-local-postgres.sh:1](../Backend/scripts/setup-local-postgres.sh#L1) |
| `Backend/scripts/start-db.sh` | [LIDO start-db.sh:1](../Backend/scripts/start-db.sh#L1) |
| `Backend/scripts/stop-db.sh` | [LIDO stop-db.sh:1](../Backend/scripts/stop-db.sh#L1) |
| `Frontend/scripts/check.mjs` | [LIDO check.mjs:1](../Frontend/scripts/check.mjs#L1) |
| `Frontend/scripts/start.py` | [LIDO start.py:1](../Frontend/scripts/start.py#L1) |
| `scripts/auditar_docs.py` | [LIDO auditar_docs.py:1](../scripts/auditar_docs.py#L1) |
| `scripts/check_code_scanning.py` | [LIDO check_code_scanning.py:1](../scripts/check_code_scanning.py#L1) |
| `scripts/cover_fixture.py` | [LIDO cover_fixture.py:1](../scripts/cover_fixture.py#L1) |
| `scripts/dev.py` | [LIDO dev.py:1](../scripts/dev.py#L1) |
| `scripts/docs/EstadosDocTest.java` | [LIDO EstadosDocTest.java:1](../scripts/docs/EstadosDocTest.java#L1) |
| `scripts/docs/OpenApiDocTest.java` | [LIDO OpenApiDocTest.java:1](../scripts/docs/OpenApiDocTest.java#L1) |
| `scripts/docs/auditoria_estrutural.py` | [LIDO auditoria_estrutural.py:1](../scripts/docs/auditoria_estrutural.py#L1) |
| `scripts/docs/claude.py` | [LIDO claude.py:1](../scripts/docs/claude.py#L1) |
| `scripts/docs/diagramas.py` | [LIDO diagramas.py:1](../scripts/docs/diagramas.py#L1) |
| `scripts/docs/formato.py` | [LIDO formato.py:1](../scripts/docs/formato.py#L1) |
| `scripts/docs/grafos.py` | [LIDO grafos.py:1](../scripts/docs/grafos.py#L1) |
| `scripts/docs/leitura.py` | [LIDO leitura.py:1](../scripts/docs/leitura.py#L1) |
| `scripts/docs/modelo.py` | [LIDO modelo.py:1](../scripts/docs/modelo.py#L1) |
| `scripts/docs/openapi.sh` | [LIDO openapi.sh:1](../scripts/docs/openapi.sh#L1) |
| `scripts/docs/referencia_detalhada.py` | [LIDO referencia_detalhada.py:1](../scripts/docs/referencia_detalhada.py#L1) |
| `scripts/docs/schema.sh` | [LIDO schema.sh:1](../scripts/docs/schema.sh#L1) |
| `scripts/generate_reference.py` | [LIDO generate_reference.py:1](../scripts/generate_reference.py#L1) |
| `scripts/homologacao.py` | [LIDO homologacao.py:1](../scripts/homologacao.py#L1) |
| `scripts/revisar_docs.py` | [LIDO revisar_docs.py:1](../scripts/revisar_docs.py#L1) |
| `scripts/test_backup_scripts.py` | [LIDO test_backup_scripts.py:1](../scripts/test_backup_scripts.py#L1) |
| `scripts/test_caddy_peer.py` | [LIDO test_caddy_peer.py:1](../scripts/test_caddy_peer.py#L1) |
| `scripts/test_courier_finance.py` | [LIDO test_courier_finance.py:1](../scripts/test_courier_finance.py#L1) |
| `scripts/test_dev.py` | [LIDO test_dev.py:1](../scripts/test_dev.py#L1) |
| `scripts/test_homologacao.py` | [LIDO test_homologacao.py:1](../scripts/test_homologacao.py#L1) |
| `scripts/test_jornadas.py` | [LIDO test_jornadas.py:1](../scripts/test_jornadas.py#L1) |
| `scripts/test_offsite_backup.py` | [LIDO test_offsite_backup.py:1](../scripts/test_offsite_backup.py#L1) |
| `scripts/test_persistent_deploy.py` | [LIDO test_persistent_deploy.py:1](../scripts/test_persistent_deploy.py#L1) |
| `scripts/test_postgres.py` | [LIDO test_postgres.py:1](../scripts/test_postgres.py#L1) |
| `scripts/test_preview_container.py` | [LIDO test_preview_container.py:1](../scripts/test_preview_container.py#L1) |
| `scripts/test_public_preview.py` | [LIDO test_public_preview.py:1](../scripts/test_public_preview.py#L1) |
| `scripts/test_published_preview.py` | [LIDO test_published_preview.py:1](../scripts/test_published_preview.py#L1) |
| `scripts/test_security_capabilities.py` | [LIDO test_security_capabilities.py:1](../scripts/test_security_capabilities.py#L1) |
| `scripts/test_store_covers.py` | [LIDO test_store_covers.py:1](../scripts/test_store_covers.py#L1) |
| `scripts/test_store_hours.py` | [LIDO test_store_hours.py:1](../scripts/test_store_hours.py#L1) |
| `scripts/test_store_location_modes.py` | [LIDO test_store_location_modes.py:1](../scripts/test_store_location_modes.py#L1) |
| `scripts/test_verificar_docs.py` | [LIDO test_verificar_docs.py:1](../scripts/test_verificar_docs.py#L1) |
| `scripts/verificar_docs.py` | [LIDO verificar_docs.py:1](../scripts/verificar_docs.py#L1) |

## Workflows

| Identificador | Fonte |
|---|---|
| `backup-externo.yml` | [LIDO backup-externo.yml:1](../.github/workflows/backup-externo.yml#L1) |
| `health.yml` | [LIDO health.yml:1](../.github/workflows/health.yml#L1) |
| `quality.yml` | [LIDO quality.yml:1](../.github/workflows/quality.yml#L1) |
| `security.yml` | [LIDO security.yml:1](../.github/workflows/security.yml#L1) |

## Seletores da interface

| Identificador | Fonte |
|---|---|
| `data-about-modal` | [LIDO authViews.js:33](../Frontend/src/views/authViews.js#L33) |
| `data-about-us` | [LIDO authViews.js:8](../Frontend/src/views/authViews.js#L8) |
| `data-accept-delivery` | [LIDO deliveryBindings.js:3](../Frontend/src/deliveryBindings.js#L3) |
| `data-accepted` | [LIDO main.js:806](../Frontend/src/main.js#L806) |
| `data-account-active` | [LIDO main.js:557](../Frontend/src/main.js#L557) |
| `data-account-role` | [LIDO main.js:559](../Frontend/src/main.js#L559) |
| `data-account-section` | [LIDO main.js:524](../Frontend/src/main.js#L524) |
| `data-action` | [LIDO shoppingViews.js:49](../Frontend/src/features/shoppingViews.js#L49) |
| `data-active` | [LIDO adminViews.js:41](../Frontend/src/views/adminViews.js#L41) |
| `data-add-address` | [LIDO shoppingViews.js:33](../Frontend/src/features/shoppingViews.js#L33) |
| `data-add-item` | [LIDO shoppingViews.js:13](../Frontend/src/features/shoppingViews.js#L13) |
| `data-add-shift` | [LIDO storeHours.js:20](../Frontend/src/storeHours.js#L20) |
| `data-address-form` | [LIDO shoppingViews.js:35](../Frontend/src/features/shoppingViews.js#L35) |
| `data-admin-account-edit` | [LIDO adminActions.js:23](../Frontend/src/features/adminActions.js#L23) |
| `data-admin-area` | [LIDO adminViews.js:6](../Frontend/src/views/adminViews.js#L6) |
| `data-admin-definition-section` | [LIDO main.js:525](../Frontend/src/main.js#L525) |
| `data-admin-edit-account` | [LIDO main.js:558](../Frontend/src/main.js#L558) |
| `data-admin-edit-store` | [LIDO main.js:520](../Frontend/src/main.js#L520) |
| `data-admin-hours` | [LIDO adminStoreEditor.js:37](../Frontend/src/adminStoreEditor.js#L37) |
| `data-admin-mfa` | [LIDO main.js:493](../Frontend/src/main.js#L493) |
| `data-admin-page` | [LIDO adminPagination.js:21](../Frontend/src/adminPagination.js#L21) |
| `data-admin-profile-save` | [LIDO main.js:513](../Frontend/src/main.js#L513) |
| `data-admin-team-section` | [LIDO main.js:585](../Frontend/src/main.js#L585) |
| `data-admin-ticket` | [LIDO supportActions.js:18](../Frontend/src/features/supportActions.js#L18) |
| `data-approve-store` | [LIDO adminActions.js:48](../Frontend/src/features/adminActions.js#L48) |
| `data-approved` | [LIDO courierFinance.js:9](../Frontend/src/courierFinance.js#L9) |
| `data-auth-mode` | [LIDO authViews.js:23](../Frontend/src/views/authViews.js#L23) |
| `data-available-slots` | [LIDO shoppingViews.js:66](../Frontend/src/features/shoppingViews.js#L66) |
| `data-back` | [LIDO courierFinance.js:10](../Frontend/src/courierFinance.js#L10) |
| `data-booking-date` | [LIDO bookingAvailability.js:6](../Frontend/src/bookingAvailability.js#L6) |
| `data-booking-policy` | [LIDO main.js:491](../Frontend/src/main.js#L491) |
| `data-cancel-address` | [LIDO shoppingViews.js:35](../Frontend/src/features/shoppingViews.js#L35) |
| `data-cancel-logout` | [LIDO main.js:973](../Frontend/src/main.js#L973) |
| `data-cancel-order` | [LIDO main.js:934](../Frontend/src/main.js#L934) |
| `data-cancel-payout` | [LIDO courierFinance.js:9](../Frontend/src/courierFinance.js#L9) |
| `data-cancel-reservation` | [LIDO main.js:935](../Frontend/src/main.js#L935) |
| `data-cart-mode` | [LIDO shoppingViews.js:32](../Frontend/src/features/shoppingViews.js#L32) |
| `data-catalog-item-update` | [LIDO main.js:853](../Frontend/src/main.js#L853) |
| `data-category` | [LIDO main.js:507](../Frontend/src/main.js#L507) |
| `data-category-select` | [LIDO main.js:506](../Frontend/src/main.js#L506) |
| `data-cep` | [LIDO adminActions.js:23](../Frontend/src/features/adminActions.js#L23) |
| `data-cep-feedback` | [LIDO main.js:430](../Frontend/src/main.js#L430) |
| `data-chat-draft` | [LIDO main.js:594](../Frontend/src/main.js#L594) |
| `data-chat-form` | [LIDO main.js:593](../Frontend/src/main.js#L593) |
| `data-chat-id` | [LIDO main.js:718](../Frontend/src/main.js#L718) |
| `data-chat-panel` | [LIDO main.js:711](../Frontend/src/main.js#L711) |
| `data-chat-type` | [LIDO main.js:718](../Frontend/src/main.js#L718) |
| `data-checkout` | [LIDO shoppingViews.js:40](../Frontend/src/features/shoppingViews.js#L40) |
| `data-checkout-note` | [LIDO shoppingViews.js:37](../Frontend/src/features/shoppingViews.js#L37) |
| `data-checkout-pay` | [LIDO main.js:577](../Frontend/src/main.js#L577) |
| `data-city` | [LIDO main.js:441](../Frontend/src/main.js#L441) |
| `data-city-count` | [LIDO main.js:430](../Frontend/src/main.js#L430) |
| `data-city-list` | [LIDO main.js:430](../Frontend/src/main.js#L430) |
| `data-city-request` | [LIDO main.js:533](../Frontend/src/main.js#L533) |
| `data-clear-notifications` | [LIDO main.js:919](../Frontend/src/main.js#L919) |
| `data-close` | [LIDO storeHours.js:14](../Frontend/src/storeHours.js#L14) |
| `data-close-about` | [LIDO authViews.js:33](../Frontend/src/views/authViews.js#L33) |
| `data-close-admin-edit` | [LIDO accessibility.js:33](../Frontend/src/accessibility.js#L33) |
| `data-close-cart` | [LIDO accessibility.js:33](../Frontend/src/accessibility.js#L33) |
| `data-close-catalog-edit` | [LIDO accessibility.js:33](../Frontend/src/accessibility.js#L33) |
| `data-close-chat` | [LIDO main.js:595](../Frontend/src/main.js#L595) |
| `data-close-item` | [LIDO main.js:853](../Frontend/src/main.js#L853) |
| `data-close-location` | [LIDO main.js:430](../Frontend/src/main.js#L430) |
| `data-close-modal` | [LIDO accessibility.js:33](../Frontend/src/accessibility.js#L33) |
| `data-close-support` | [LIDO accessibility.js:33](../Frontend/src/accessibility.js#L33) |
| `data-close-today` | [LIDO storeHours.js:38](../Frontend/src/storeHours.js#L38) |
| `data-code` | [LIDO courierFinance.js:15](../Frontend/src/courierFinance.js#L15) |
| `data-confirm-logout` | [LIDO main.js:973](../Frontend/src/main.js#L973) |
| `data-connect-mercadopago` | [LIDO main.js:931](../Frontend/src/main.js#L931) |
| `data-courier-finance` | [LIDO main.js:494](../Frontend/src/main.js#L494) |
| `data-cover-review` | [LIDO main.js:565](../Frontend/src/main.js#L565) |
| `data-create-item` | [LIDO catalogBindings.js:3](../Frontend/src/catalogBindings.js#L3) |
| `data-create-operator` | [LIDO main.js:554](../Frontend/src/main.js#L554) |
| `data-create-store` | [LIDO main.js:535](../Frontend/src/main.js#L535) |
| `data-decide` | [LIDO courierFinance.js:9](../Frontend/src/courierFinance.js#L9) |
| `data-decision` | [LIDO main.js:874](../Frontend/src/main.js#L874) |
| `data-default-address` | [LIDO main.js:940](../Frontend/src/main.js#L940) |
| `data-delete-address` | [LIDO main.js:941](../Frontend/src/main.js#L941) |
| `data-delivery-card` | [LIDO main.js:782](../Frontend/src/main.js#L782) |
| `data-delivery-status` | [LIDO main.js:572](../Frontend/src/main.js#L572) |
| `data-dismiss` | [LIDO storeHours.js:30](../Frontend/src/storeHours.js#L30) |
| `data-dismiss-temp-password` | [LIDO main.js:561](../Frontend/src/main.js#L561) |
| `data-enabled` | [LIDO adminViews.js:50](../Frontend/src/views/adminViews.js#L50) |
| `data-enrollment` | [LIDO adminSecurity.js:13](../Frontend/src/adminSecurity.js#L13) |
| `data-exception-editor` | [LIDO storeHours.js:38](../Frontend/src/storeHours.js#L38) |
| `data-forgot-password` | [LIDO authViews.js:31](../Frontend/src/views/authViews.js#L31) |
| `data-help` | [LIDO main.js:387](../Frontend/src/main.js#L387) |
| `data-id` | [LIDO shoppingViews.js:31](../Frontend/src/features/shoppingViews.js#L31) |
| `data-item-` | [LIDO main.js:832](../Frontend/src/main.js#L832) |
| `data-item-activate` | [LIDO main.js:540](../Frontend/src/main.js#L540) |
| `data-item-deactivate` | [LIDO main.js:539](../Frontend/src/main.js#L539) |
| `data-item-edit` | [LIDO catalogBindings.js:4](../Frontend/src/catalogBindings.js#L4) |
| `data-item-kind` | [LIDO main.js:544](../Frontend/src/main.js#L544) |
| `data-location-cep` | [LIDO main.js:430](../Frontend/src/main.js#L430) |
| `data-location-clear` | [LIDO main.js:430](../Frontend/src/main.js#L430) |
| `data-location-confirm` | [LIDO main.js:430](../Frontend/src/main.js#L430) |
| `data-location-gps` | [LIDO main.js:430](../Frontend/src/main.js#L430) |
| `data-location-map` | [LIDO main.js:430](../Frontend/src/main.js#L430) |
| `data-location-picker` | [LIDO main.js:386](../Frontend/src/main.js#L386) |
| `data-location-result` | [LIDO main.js:453](../Frontend/src/main.js#L453) |
| `data-location-results` | [LIDO main.js:430](../Frontend/src/main.js#L430) |
| `data-location-search` | [LIDO main.js:430](../Frontend/src/main.js#L430) |
| `data-location-selection` | [LIDO main.js:430](../Frontend/src/main.js#L430) |
| `data-location-selection-label` | [LIDO main.js:430](../Frontend/src/main.js#L430) |
| `data-logout` | [LIDO main.js:960](../Frontend/src/main.js#L960) |
| `data-lookup-cep` | [LIDO shoppingViews.js:35](../Frontend/src/features/shoppingViews.js#L35) |
| `data-map-canvas` | [LIDO storeMaps.js:33](../Frontend/src/storeMaps.js#L33) |
| `data-map-clear` | [LIDO storeMaps.js:33](../Frontend/src/storeMaps.js#L33) |
| `data-map-content` | [LIDO storeMaps.js:33](../Frontend/src/storeMaps.js#L33) |
| `data-map-feedback` | [LIDO storeMaps.js:33](../Frontend/src/storeMaps.js#L33) |
| `data-map-results` | [LIDO storeMaps.js:33](../Frontend/src/storeMaps.js#L33) |
| `data-map-search` | [LIDO storeMaps.js:33](../Frontend/src/storeMaps.js#L33) |
| `data-map-toggle` | [LIDO storeMaps.js:33](../Frontend/src/storeMaps.js#L33) |
| `data-mask` | [LIDO adminActions.js:23](../Frontend/src/features/adminActions.js#L23) |
| `data-merchant-store-select` | [LIDO main.js:537](../Frontend/src/main.js#L537) |
| `data-mobile-more` | [LIDO main.js:383](../Frontend/src/main.js#L383) |
| `data-money` | [LIDO courierFinance.js:8](../Frontend/src/courierFinance.js#L8) |
| `data-name` | [LIDO adminViews.js:42](../Frontend/src/views/adminViews.js#L42) |
| `data-next` | [LIDO courierFinance.js:16](../Frontend/src/courierFinance.js#L16) |
| `data-no-show-warning` | [LIDO main.js:823](../Frontend/src/main.js#L823) |
| `data-notification-target` | [LIDO main.js:920](../Frontend/src/main.js#L920) |
| `data-offer-delivery` | [LIDO main.js:567](../Frontend/src/main.js#L567) |
| `data-open` | [LIDO storeHours.js:14](../Frontend/src/storeHours.js#L14) |
| `data-open-chat-id` | [LIDO courierViews.js:8](../Frontend/src/views/courierViews.js#L8) |
| `data-open-chat-type` | [LIDO main.js:592](../Frontend/src/main.js#L592) |
| `data-operating-hours` | [LIDO main.js:538](../Frontend/src/main.js#L538) |
| `data-operating-hours-editor` | [LIDO storeHours.js:38](../Frontend/src/storeHours.js#L38) |
| `data-operator-active` | [LIDO main.js:556](../Frontend/src/main.js#L556) |
| `data-operator-application` | [LIDO main.js:555](../Frontend/src/main.js#L555) |
| `data-operator-request` | [LIDO main.js:532](../Frontend/src/main.js#L532) |
| `data-order-cancellation-decision` | [LIDO main.js:938](../Frontend/src/main.js#L938) |
| `data-order-card` | [LIDO main.js:782](../Frontend/src/main.js#L782) |
| `data-order-status` | [LIDO main.js:566](../Frontend/src/main.js#L566) |
| `data-page` | [LIDO adminPagination.js:21](../Frontend/src/adminPagination.js#L21) |
| `data-paid` | [LIDO courierFinance.js:9](../Frontend/src/courierFinance.js#L9) |
| `data-password-change` | [LIDO main.js:521](../Frontend/src/main.js#L521) |
| `data-pay-after-service` | [LIDO main.js:545](../Frontend/src/main.js#L545) |
| `data-phone-verify-confirm` | [LIDO main.js:523](../Frontend/src/main.js#L523) |
| `data-phone-verify-request` | [LIDO main.js:522](../Frontend/src/main.js#L522) |
| `data-platform-review` | [LIDO main.js:534](../Frontend/src/main.js#L534) |
| `data-policy` | [LIDO courierFinance.js:15](../Frontend/src/courierFinance.js#L15) |
| `data-prev` | [LIDO courierFinance.js:16](../Frontend/src/courierFinance.js#L16) |
| `data-private-fields` | [LIDO adminSecurity.js:6](../Frontend/src/adminSecurity.js#L6) |
| `data-private-integrations` | [LIDO main.js:492](../Frontend/src/main.js#L492) |
| `data-professional-active` | [LIDO main.js:543](../Frontend/src/main.js#L543) |
| `data-professional-create` | [LIDO main.js:541](../Frontend/src/main.js#L541) |
| `data-professional-hours` | [LIDO main.js:542](../Frontend/src/main.js#L542) |
| `data-professional-schedule` | [LIDO bookingAvailability.js:17](../Frontend/src/bookingAvailability.js#L17) |
| `data-profile-save` | [LIDO main.js:512](../Frontend/src/main.js#L512) |
| `data-profile-store-map` | [LIDO shoppingViews.js:8](../Frontend/src/features/shoppingViews.js#L8) |
| `data-qty` | [LIDO shoppingViews.js:31](../Frontend/src/features/shoppingViews.js#L31) |
| `data-recovery-back` | [LIDO authViews.js:21](../Frontend/src/views/authViews.js#L21) |
| `data-recovery-channel` | [LIDO authViews.js:38](../Frontend/src/views/authViews.js#L38) |
| `data-refresh` | [LIDO courierFinance.js:16](../Frontend/src/courierFinance.js#L16) |
| `data-refresh-audit` | [LIDO main.js:563](../Frontend/src/main.js#L563) |
| `data-refresh-integrations` | [LIDO main.js:562](../Frontend/src/main.js#L562) |
| `data-remove-key` | [LIDO adminSecurity.js:7](../Frontend/src/adminSecurity.js#L7) |
| `data-remove-shift` | [LIDO storeHours.js:14](../Frontend/src/storeHours.js#L14) |
| `data-reopen-store` | [LIDO main.js:574](../Frontend/src/main.js#L574) |
| `data-request` | [LIDO courierFinance.js:15](../Frontend/src/courierFinance.js#L15) |
| `data-request-order-cancellation` | [LIDO main.js:936](../Frontend/src/main.js#L936) |
| `data-request-reservation-cancellation` | [LIDO main.js:937](../Frontend/src/main.js#L937) |
| `data-reservation-cancellation-decision` | [LIDO main.js:806](../Frontend/src/main.js#L806) |
| `data-reservation-card` | [LIDO main.js:782](../Frontend/src/main.js#L782) |
| `data-reservation-status` | [LIDO main.js:568](../Frontend/src/main.js#L568) |
| `data-reserve` | [LIDO shoppingViews.js:13](../Frontend/src/features/shoppingViews.js#L13) |
| `data-reset-password` | [LIDO main.js:560](../Frontend/src/main.js#L560) |
| `data-resubmit-store` | [LIDO main.js:536](../Frontend/src/main.js#L536) |
| `data-resume-order` | [LIDO main.js:932](../Frontend/src/main.js#L932) |
| `data-resume-reservation` | [LIDO main.js:933](../Frontend/src/main.js#L933) |
| `data-retry-page` | [LIDO main.js:418](../Frontend/src/main.js#L418) |
| `data-risk-ack-field` | [LIDO main.js:823](../Frontend/src/main.js#L823) |
| `data-role` | [LIDO adminViews.js:42](../Frontend/src/views/adminViews.js#L42) |
| `data-save-exception` | [LIDO storeHours.js:38](../Frontend/src/storeHours.js#L38) |
| `data-scroll-stores` | [LIDO main.js:576](../Frontend/src/main.js#L576) |
| `data-section` | [LIDO main.js:579](../Frontend/src/main.js#L579) |
| `data-service-city-create` | [LIDO main.js:514](../Frontend/src/main.js#L514) |
| `data-service-city-toggle` | [LIDO main.js:517](../Frontend/src/main.js#L517) |
| `data-service-city-update` | [LIDO main.js:516](../Frontend/src/main.js#L516) |
| `data-service-duration-field` | [LIDO main.js:822](../Frontend/src/main.js#L822) |
| `data-service-payment-field` | [LIDO main.js:822](../Frontend/src/main.js#L822) |
| `data-share-location` | [LIDO main.js:573](../Frontend/src/main.js#L573) |
| `data-shift` | [LIDO storeHours.js:18](../Frontend/src/storeHours.js#L18) |
| `data-shifts` | [LIDO storeHours.js:20](../Frontend/src/storeHours.js#L20) |
| `data-status` | [LIDO adminViews.js:43](../Frontend/src/views/adminViews.js#L43) |
| `data-stock-field` | [LIDO main.js:822](../Frontend/src/main.js#L822) |
| `data-store` | [LIDO main.js:509](../Frontend/src/main.js#L509) |
| `data-store-active` | [LIDO main.js:570](../Frontend/src/main.js#L570) |
| `data-store-category-create` | [LIDO main.js:515](../Frontend/src/main.js#L515) |
| `data-store-category-delete` | [LIDO main.js:518](../Frontend/src/main.js#L518) |
| `data-store-commission` | [LIDO main.js:930](../Frontend/src/main.js#L930) |
| `data-store-cover` | [LIDO main.js:564](../Frontend/src/main.js#L564) |
| `data-store-directory-map` | [LIDO main.js:496](../Frontend/src/main.js#L496) |
| `data-store-filter` | [LIDO main.js:552](../Frontend/src/main.js#L552) |
| `data-store-map-picker` | [LIDO adminStoreEditor.js:42](../Frontend/src/adminStoreEditor.js#L42) |
| `data-support-list` | [LIDO main.js:530](../Frontend/src/main.js#L530) |
| `data-switch-role` | [LIDO main.js:531](../Frontend/src/main.js#L531) |
| `data-table` | [LIDO merchantViews.js:49](../Frontend/src/views/merchantViews.js#L49) |
| `data-target-id` | [LIDO accountViews.js:33](../Frontend/src/views/accountViews.js#L33) |
| `data-ticket-admin` | [LIDO adminViews.js:43](../Frontend/src/views/adminViews.js#L43) |
| `data-ticket-back` | [LIDO supportActions.js:13](../Frontend/src/features/supportActions.js#L13) |
| `data-ticket-compose` | [LIDO supportActions.js:13](../Frontend/src/features/supportActions.js#L13) |
| `data-ticket-create` | [LIDO supportActions.js:12](../Frontend/src/features/supportActions.js#L12) |
| `data-ticket-id` | [LIDO supportActions.js:18](../Frontend/src/features/supportActions.js#L18) |
| `data-ticket-open` | [LIDO main.js:526](../Frontend/src/main.js#L526) |
| `data-ticket-status` | [LIDO main.js:527](../Frontend/src/main.js#L527) |
| `data-tracking-map` | [LIDO main.js:588](../Frontend/src/main.js#L588) |
| `data-uf` | [LIDO main.js:441](../Frontend/src/main.js#L441) |
| `data-update-store` | [LIDO main.js:553](../Frontend/src/main.js#L553) |
| `data-user-ticket` | [LIDO supportActions.js:12](../Frontend/src/features/supportActions.js#L12) |
| `data-whole-day` | [LIDO storeHours.js:20](../Frontend/src/storeHours.js#L20) |
