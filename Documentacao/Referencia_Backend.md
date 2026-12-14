---
status: atual
verificado_em: '2026-12-13'
commit: 78a06473198433cc50446c770d11b0cd505ee6f4
fontes: ["Backend/src/main/java/br/com/fooddelivery/", "scripts/generate_reference.py"]
---

# Índice de funções

[EXECUTADO] Índice da árvore sintática. O número em cada link abre a declaração. As chamadas, retornos e rejeições locais também constam no artefato de documentação da CI.

## br/com/fooddelivery/FoodDeliveryApplication.java

[LIDO FoodDeliveryApplication.java:1](../Backend/src/main/java/br/com/fooddelivery/FoodDeliveryApplication.java#L1)

- [main](../Backend/src/main/java/br/com/fooddelivery/FoodDeliveryApplication.java#L9)

## br/com/fooddelivery/admin/AdminAuditEvent.java

[LIDO AdminAuditEvent.java:1](../Backend/src/main/java/br/com/fooddelivery/admin/AdminAuditEvent.java#L1)

- [AdminAuditEvent](../Backend/src/main/java/br/com/fooddelivery/admin/AdminAuditEvent.java#L24)
- [AdminAuditEvent](../Backend/src/main/java/br/com/fooddelivery/admin/AdminAuditEvent.java#L26)
- [required](../Backend/src/main/java/br/com/fooddelivery/admin/AdminAuditEvent.java#L34)
- [clean](../Backend/src/main/java/br/com/fooddelivery/admin/AdminAuditEvent.java#L39)
- [getId](../Backend/src/main/java/br/com/fooddelivery/admin/AdminAuditEvent.java#L46)
- [getActorId](../Backend/src/main/java/br/com/fooddelivery/admin/AdminAuditEvent.java#L47)
- [getAction](../Backend/src/main/java/br/com/fooddelivery/admin/AdminAuditEvent.java#L48)
- [getTargetType](../Backend/src/main/java/br/com/fooddelivery/admin/AdminAuditEvent.java#L49)
- [getTargetId](../Backend/src/main/java/br/com/fooddelivery/admin/AdminAuditEvent.java#L50)
- [getSummary](../Backend/src/main/java/br/com/fooddelivery/admin/AdminAuditEvent.java#L51)
- [getCreatedAt](../Backend/src/main/java/br/com/fooddelivery/admin/AdminAuditEvent.java#L52)

## br/com/fooddelivery/admin/AdminAuditRepository.java

[LIDO AdminAuditRepository.java:1](../Backend/src/main/java/br/com/fooddelivery/admin/AdminAuditRepository.java#L1)

- [findAllByOrderByCreatedAtDesc](../Backend/src/main/java/br/com/fooddelivery/admin/AdminAuditRepository.java#L9)

## br/com/fooddelivery/admin/AdminAuditService.java

[LIDO AdminAuditService.java:1](../Backend/src/main/java/br/com/fooddelivery/admin/AdminAuditService.java#L1)

- [AdminAuditService](../Backend/src/main/java/br/com/fooddelivery/admin/AdminAuditService.java#L12)
- [recordCurrent](../Backend/src/main/java/br/com/fooddelivery/admin/AdminAuditService.java#L14)
- [record](../Backend/src/main/java/br/com/fooddelivery/admin/AdminAuditService.java#L22)
- [latest](../Backend/src/main/java/br/com/fooddelivery/admin/AdminAuditService.java#L28)

## br/com/fooddelivery/admin/AdminCategoryController.java

[LIDO AdminCategoryController.java:1](../Backend/src/main/java/br/com/fooddelivery/admin/AdminCategoryController.java#L1)

- [AdminCategoryController](../Backend/src/main/java/br/com/fooddelivery/admin/AdminCategoryController.java#L22)
- [storeCategories](../Backend/src/main/java/br/com/fooddelivery/admin/AdminCategoryController.java#L27)
- [createStoreCategory](../Backend/src/main/java/br/com/fooddelivery/admin/AdminCategoryController.java#L37)
- [deleteStoreCategory](../Backend/src/main/java/br/com/fooddelivery/admin/AdminCategoryController.java#L52)

## br/com/fooddelivery/admin/AdminController.java

[LIDO AdminController.java:1](../Backend/src/main/java/br/com/fooddelivery/admin/AdminController.java#L1)

- [AdminController](../Backend/src/main/java/br/com/fooddelivery/admin/AdminController.java#L38)
- [updateAccountProfile](../Backend/src/main/java/br/com/fooddelivery/admin/AdminController.java#L50)
- [clean](../Backend/src/main/java/br/com/fooddelivery/admin/AdminController.java#L79)
- [phoneDigits](../Backend/src/main/java/br/com/fooddelivery/admin/AdminController.java#L80)
- [updateStoreProfile](../Backend/src/main/java/br/com/fooddelivery/admin/AdminController.java#L82)
- [createOperator](../Backend/src/main/java/br/com/fooddelivery/admin/AdminController.java#L97)
- [operators](../Backend/src/main/java/br/com/fooddelivery/admin/AdminController.java#L119)
- [allAccounts](../Backend/src/main/java/br/com/fooddelivery/admin/AdminController.java#L124)
- [operatorPage](../Backend/src/main/java/br/com/fooddelivery/admin/AdminController.java#L129)
- [accountPage](../Backend/src/main/java/br/com/fooddelivery/admin/AdminController.java#L135)
- [storePage](../Backend/src/main/java/br/com/fooddelivery/admin/AdminController.java#L141)
- [setAccountActive](../Backend/src/main/java/br/com/fooddelivery/admin/AdminController.java#L156)
- [setRoleActive](../Backend/src/main/java/br/com/fooddelivery/admin/AdminController.java#L172)
- [resetPassword](../Backend/src/main/java/br/com/fooddelivery/admin/AdminController.java#L188)
- [pendingApplications](../Backend/src/main/java/br/com/fooddelivery/admin/AdminController.java#L200)
- [approveApplication](../Backend/src/main/java/br/com/fooddelivery/admin/AdminController.java#L205)
- [rejectApplication](../Backend/src/main/java/br/com/fooddelivery/admin/AdminController.java#L216)
- [deactivate](../Backend/src/main/java/br/com/fooddelivery/admin/AdminController.java#L227)
- [activate](../Backend/src/main/java/br/com/fooddelivery/admin/AdminController.java#L245)
- [stores](../Backend/src/main/java/br/com/fooddelivery/admin/AdminController.java#L258)
- [adminStoreView](../Backend/src/main/java/br/com/fooddelivery/admin/AdminController.java#L263)
- [approveStore](../Backend/src/main/java/br/com/fooddelivery/admin/AdminController.java#L269)
- [setStoreActive](../Backend/src/main/java/br/com/fooddelivery/admin/AdminController.java#L282)
- [setCommission](../Backend/src/main/java/br/com/fooddelivery/admin/AdminController.java#L293)
- [auditEvents](../Backend/src/main/java/br/com/fooddelivery/admin/AdminController.java#L303)
- [audit](../Backend/src/main/java/br/com/fooddelivery/admin/AdminController.java#L311)
- [operatorView](../Backend/src/main/java/br/com/fooddelivery/admin/AdminController.java#L315)
- [adminAccountView](../Backend/src/main/java/br/com/fooddelivery/admin/AdminController.java#L321)
- [OperatorRequest](../Backend/src/main/java/br/com/fooddelivery/admin/AdminController.java#L332)

## br/com/fooddelivery/admin/AdminCoverageController.java

[LIDO AdminCoverageController.java:1](../Backend/src/main/java/br/com/fooddelivery/admin/AdminCoverageController.java#L1)

- [AdminCoverageController](../Backend/src/main/java/br/com/fooddelivery/admin/AdminCoverageController.java#L20)
- [serviceCities](../Backend/src/main/java/br/com/fooddelivery/admin/AdminCoverageController.java#L24)
- [createServiceCity](../Backend/src/main/java/br/com/fooddelivery/admin/AdminCoverageController.java#L29)
- [updateServiceCity](../Backend/src/main/java/br/com/fooddelivery/admin/AdminCoverageController.java#L42)
- [of](../Backend/src/main/java/br/com/fooddelivery/admin/AdminCoverageController.java#L63)

## br/com/fooddelivery/admin/AdminIntegrationStatusController.java

[LIDO AdminIntegrationStatusController.java:1](../Backend/src/main/java/br/com/fooddelivery/admin/AdminIntegrationStatusController.java#L1)

- [setting](../Backend/src/main/java/br/com/fooddelivery/admin/AdminIntegrationStatusController.java#L25)
- [integrations](../Backend/src/main/java/br/com/fooddelivery/admin/AdminIntegrationStatusController.java#L26)
- [ready](../Backend/src/main/java/br/com/fooddelivery/admin/AdminIntegrationStatusController.java#L38)
- [integration](../Backend/src/main/java/br/com/fooddelivery/admin/AdminIntegrationStatusController.java#L40)

## br/com/fooddelivery/admin/AdminListSummaryController.java

[LIDO AdminListSummaryController.java:1](../Backend/src/main/java/br/com/fooddelivery/admin/AdminListSummaryController.java#L1)

- [AdminListSummaryController](../Backend/src/main/java/br/com/fooddelivery/admin/AdminListSummaryController.java#L19)
- [summary](../Backend/src/main/java/br/com/fooddelivery/admin/AdminListSummaryController.java#L22)

## br/com/fooddelivery/admin/AdminMfaController.java

[LIDO AdminMfaController.java:1](../Backend/src/main/java/br/com/fooddelivery/admin/AdminMfaController.java#L1)

- [AdminMfaController](../Backend/src/main/java/br/com/fooddelivery/admin/AdminMfaController.java#L14)
- [id](../Backend/src/main/java/br/com/fooddelivery/admin/AdminMfaController.java#L15)
- [status](../Backend/src/main/java/br/com/fooddelivery/admin/AdminMfaController.java#L16)
- [begin](../Backend/src/main/java/br/com/fooddelivery/admin/AdminMfaController.java#L17)
- [enable](../Backend/src/main/java/br/com/fooddelivery/admin/AdminMfaController.java#L18)
- [disable](../Backend/src/main/java/br/com/fooddelivery/admin/AdminMfaController.java#L19)

## br/com/fooddelivery/admin/AdminPage.java

[LIDO AdminPage.java:1](../Backend/src/main/java/br/com/fooddelivery/admin/AdminPage.java#L1)

- [request](../Backend/src/main/java/br/com/fooddelivery/admin/AdminPage.java#L10)
- [from](../Backend/src/main/java/br/com/fooddelivery/admin/AdminPage.java#L15)

## br/com/fooddelivery/admin/IntegrationSettingsController.java

[LIDO IntegrationSettingsController.java:1](../Backend/src/main/java/br/com/fooddelivery/admin/IntegrationSettingsController.java#L1)

- [IntegrationSettingsController](../Backend/src/main/java/br/com/fooddelivery/admin/IntegrationSettingsController.java#L12)
- [status](../Backend/src/main/java/br/com/fooddelivery/admin/IntegrationSettingsController.java#L13)
- [update](../Backend/src/main/java/br/com/fooddelivery/admin/IntegrationSettingsController.java#L14)

## br/com/fooddelivery/admin/ReconciliationController.java

[LIDO ReconciliationController.java:1](../Backend/src/main/java/br/com/fooddelivery/admin/ReconciliationController.java#L1)

- [ReconciliationController](../Backend/src/main/java/br/com/fooddelivery/admin/ReconciliationController.java#L14)
- [list](../Backend/src/main/java/br/com/fooddelivery/admin/ReconciliationController.java#L15)
- [reconcile](../Backend/src/main/java/br/com/fooddelivery/admin/ReconciliationController.java#L16)

## br/com/fooddelivery/admin/RefundAdminController.java

[LIDO RefundAdminController.java:1](../Backend/src/main/java/br/com/fooddelivery/admin/RefundAdminController.java#L1)

- [RefundAdminController](../Backend/src/main/java/br/com/fooddelivery/admin/RefundAdminController.java#L21)
- [list](../Backend/src/main/java/br/com/fooddelivery/admin/RefundAdminController.java#L25)
- [view](../Backend/src/main/java/br/com/fooddelivery/admin/RefundAdminController.java#L32)

## br/com/fooddelivery/api/ApiExceptionHandler.java

[LIDO ApiExceptionHandler.java:1](../Backend/src/main/java/br/com/fooddelivery/api/ApiExceptionHandler.java#L1)

- [malformedRequest](../Backend/src/main/java/br/com/fooddelivery/api/ApiExceptionHandler.java#L19)
- [unauthenticated](../Backend/src/main/java/br/com/fooddelivery/api/ApiExceptionHandler.java#L26)
- [forbidden](../Backend/src/main/java/br/com/fooddelivery/api/ApiExceptionHandler.java#L32)
- [responseStatus](../Backend/src/main/java/br/com/fooddelivery/api/ApiExceptionHandler.java#L38)
- [conflict](../Backend/src/main/java/br/com/fooddelivery/api/ApiExceptionHandler.java#L45)
- [invalidTransition](../Backend/src/main/java/br/com/fooddelivery/api/ApiExceptionHandler.java#L50)
- [notFound](../Backend/src/main/java/br/com/fooddelivery/api/ApiExceptionHandler.java#L55)
- [concurrentChange](../Backend/src/main/java/br/com/fooddelivery/api/ApiExceptionHandler.java#L62)
- [internalError](../Backend/src/main/java/br/com/fooddelivery/api/ApiExceptionHandler.java#L65)
- [validation](../Backend/src/main/java/br/com/fooddelivery/api/ApiExceptionHandler.java#L72)
- [duplicate](../Backend/src/main/java/br/com/fooddelivery/api/ApiExceptionHandler.java#L80)

## br/com/fooddelivery/api/HealthController.java

[LIDO HealthController.java:1](../Backend/src/main/java/br/com/fooddelivery/api/HealthController.java#L1)

- [status](../Backend/src/main/java/br/com/fooddelivery/api/HealthController.java#L11)

## br/com/fooddelivery/catalog/BookingAvailabilityController.java

[LIDO BookingAvailabilityController.java:1](../Backend/src/main/java/br/com/fooddelivery/catalog/BookingAvailabilityController.java#L1)

- [BookingAvailabilityController](../Backend/src/main/java/br/com/fooddelivery/catalog/BookingAvailabilityController.java#L18)
- [actor](../Backend/src/main/java/br/com/fooddelivery/catalog/BookingAvailabilityController.java#L19)
- [owned](../Backend/src/main/java/br/com/fooddelivery/catalog/BookingAvailabilityController.java#L20)
- [professional](../Backend/src/main/java/br/com/fooddelivery/catalog/BookingAvailabilityController.java#L21)
- [policy](../Backend/src/main/java/br/com/fooddelivery/catalog/BookingAvailabilityController.java#L23)
- [publicPolicy](../Backend/src/main/java/br/com/fooddelivery/catalog/BookingAvailabilityController.java#L24)
- [merchantPolicy](../Backend/src/main/java/br/com/fooddelivery/catalog/BookingAvailabilityController.java#L25)
- [merchantPolicySave](../Backend/src/main/java/br/com/fooddelivery/catalog/BookingAvailabilityController.java#L26)
- [adminPolicy](../Backend/src/main/java/br/com/fooddelivery/catalog/BookingAvailabilityController.java#L27)
- [adminPolicySave](../Backend/src/main/java/br/com/fooddelivery/catalog/BookingAvailabilityController.java#L28)
- [save](../Backend/src/main/java/br/com/fooddelivery/catalog/BookingAvailabilityController.java#L29)
- [merchantHours](../Backend/src/main/java/br/com/fooddelivery/catalog/BookingAvailabilityController.java#L30)
- [merchantPreview](../Backend/src/main/java/br/com/fooddelivery/catalog/BookingAvailabilityController.java#L31)
- [merchantSave](../Backend/src/main/java/br/com/fooddelivery/catalog/BookingAvailabilityController.java#L32)
- [adminProfessionals](../Backend/src/main/java/br/com/fooddelivery/catalog/BookingAvailabilityController.java#L33)
- [adminHours](../Backend/src/main/java/br/com/fooddelivery/catalog/BookingAvailabilityController.java#L34)
- [adminPreview](../Backend/src/main/java/br/com/fooddelivery/catalog/BookingAvailabilityController.java#L35)
- [adminSave](../Backend/src/main/java/br/com/fooddelivery/catalog/BookingAvailabilityController.java#L36)
- [available](../Backend/src/main/java/br/com/fooddelivery/catalog/BookingAvailabilityController.java#L38)

## br/com/fooddelivery/catalog/CatalogController.java

[LIDO CatalogController.java:1](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogController.java#L1)

- [CatalogController](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogController.java#L29)
- [categories](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogController.java#L32)
- [locations](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogController.java#L38)
- [stores](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogController.java#L47)
- [items](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogController.java#L54)
- [createStore](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogController.java#L59)
- [myStores](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogController.java#L67)
- [resubmitStore](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogController.java#L70)
- [updateStore](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogController.java#L72)
- [merchantHours](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogController.java#L80)
- [previewHours](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogController.java#L82)
- [updateMerchantHours](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogController.java#L84)
- [administratorHours](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogController.java#L86)
- [administratorPreviewHours](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogController.java#L88)
- [administratorSaveHours](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogController.java#L90)
- [publicHours](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogController.java#L92)
- [createItem](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogController.java#L102)
- [myStoreItems](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogController.java#L108)
- [storeProfessionals](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogController.java#L114)
- [myProfessionals](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogController.java#L119)
- [createProfessional](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogController.java#L123)
- [updateProfessional](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogController.java#L127)
- [setProfessionalActive](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogController.java#L133)
- [updateItem](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogController.java#L139)
- [deactivateItem](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogController.java#L144)
- [owned](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogController.java#L151)
- [current](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogController.java#L156)
- [subject](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogController.java#L157)
- [validateCategory](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogController.java#L158)
- [of](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogController.java#L175)
- [of](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogController.java#L179)
- [of](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogController.java#L185)

## br/com/fooddelivery/catalog/CatalogItem.java

[LIDO CatalogItem.java:1](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogItem.java#L1)

- [CatalogItem](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogItem.java#L24)
- [CatalogItem](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogItem.java#L25)
- [CatalogItem](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogItem.java#L28)
- [CatalogItem](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogItem.java#L31)
- [getId](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogItem.java#L36)
- [getStore](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogItem.java#L37)
- [getName](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogItem.java#L38)
- [getDescription](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogItem.java#L39)
- [getPriceCents](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogItem.java#L40)
- [getStock](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogItem.java#L41)
- [isActive](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogItem.java#L42)
- [isServiceItem](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogItem.java#L43)
- [isPayAfterService](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogItem.java#L44)
- [getAppointmentDurationMinutes](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogItem.java#L45)
- [update](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogItem.java#L46)
- [update](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogItem.java#L49)
- [validateDuration](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogItem.java#L55)
- [reserve](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogItem.java#L58)
- [restore](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogItem.java#L62)
- [deactivate](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogItem.java#L63)

## br/com/fooddelivery/catalog/CatalogItemRepository.java

[LIDO CatalogItemRepository.java:1](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogItemRepository.java#L1)

- [findByStoreIdAndActiveTrue](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogItemRepository.java#L10)
- [findByStoreId](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogItemRepository.java#L11)
- [deactivateOwned](../Backend/src/main/java/br/com/fooddelivery/catalog/CatalogItemRepository.java#L13)

## br/com/fooddelivery/catalog/Store.java

[LIDO Store.java:1](../Backend/src/main/java/br/com/fooddelivery/catalog/Store.java#L1)

- [getBookingNoticeMinutes](../Backend/src/main/java/br/com/fooddelivery/catalog/Store.java#L35)
- [getBookingStepMinutes](../Backend/src/main/java/br/com/fooddelivery/catalog/Store.java#L35)
- [getAutomaticCancellationNoticeMinutes](../Backend/src/main/java/br/com/fooddelivery/catalog/Store.java#L35)
- [configureBookingPolicy](../Backend/src/main/java/br/com/fooddelivery/catalog/Store.java#L36)
- [Store](../Backend/src/main/java/br/com/fooddelivery/catalog/Store.java#L43)
- [Store](../Backend/src/main/java/br/com/fooddelivery/catalog/Store.java#L44)
- [getId](../Backend/src/main/java/br/com/fooddelivery/catalog/Store.java#L47)
- [getOwner](../Backend/src/main/java/br/com/fooddelivery/catalog/Store.java#L48)
- [getName](../Backend/src/main/java/br/com/fooddelivery/catalog/Store.java#L49)
- [getDescription](../Backend/src/main/java/br/com/fooddelivery/catalog/Store.java#L50)
- [getAddress](../Backend/src/main/java/br/com/fooddelivery/catalog/Store.java#L51)
- [getCity](../Backend/src/main/java/br/com/fooddelivery/catalog/Store.java#L52)
- [getState](../Backend/src/main/java/br/com/fooddelivery/catalog/Store.java#L53)
- [getLatitude](../Backend/src/main/java/br/com/fooddelivery/catalog/Store.java#L54)
- [getLongitude](../Backend/src/main/java/br/com/fooddelivery/catalog/Store.java#L54)
- [isDeliveryEnabled](../Backend/src/main/java/br/com/fooddelivery/catalog/Store.java#L55)
- [isPickupEnabled](../Backend/src/main/java/br/com/fooddelivery/catalog/Store.java#L56)
- [isInPersonEnabled](../Backend/src/main/java/br/com/fooddelivery/catalog/Store.java#L57)
- [configureFulfillment](../Backend/src/main/java/br/com/fooddelivery/catalog/Store.java#L58)
- [requireFulfillment](../Backend/src/main/java/br/com/fooddelivery/catalog/Store.java#L63)
- [requireInPerson](../Backend/src/main/java/br/com/fooddelivery/catalog/Store.java#L68)
- [getCnpj](../Backend/src/main/java/br/com/fooddelivery/catalog/Store.java#L69)
- [getCategory](../Backend/src/main/java/br/com/fooddelivery/catalog/Store.java#L70)
- [getTimezone](../Backend/src/main/java/br/com/fooddelivery/catalog/Store.java#L71)
- [isOperatingHoursEnabled](../Backend/src/main/java/br/com/fooddelivery/catalog/Store.java#L72)
- [getWeeklyHoursJson](../Backend/src/main/java/br/com/fooddelivery/catalog/Store.java#L73)
- [getHoursExceptionsJson](../Backend/src/main/java/br/com/fooddelivery/catalog/Store.java#L74)
- [getCoverImageUrl](../Backend/src/main/java/br/com/fooddelivery/catalog/Store.java#L75)
- [isActive](../Backend/src/main/java/br/com/fooddelivery/catalog/Store.java#L76)
- [isApproved](../Backend/src/main/java/br/com/fooddelivery/catalog/Store.java#L77)
- [isAvailable](../Backend/src/main/java/br/com/fooddelivery/catalog/Store.java#L78)
- [getMarketplaceFeeBps](../Backend/src/main/java/br/com/fooddelivery/catalog/Store.java#L79)
- [getDeliveryFeeCents](../Backend/src/main/java/br/com/fooddelivery/catalog/Store.java#L80)
- [setDeliveryFeeCents](../Backend/src/main/java/br/com/fooddelivery/catalog/Store.java#L81)
- [setMarketplaceFeeBps](../Backend/src/main/java/br/com/fooddelivery/catalog/Store.java#L82)
- [setLocation](../Backend/src/main/java/br/com/fooddelivery/catalog/Store.java#L83)
- [setCoordinates](../Backend/src/main/java/br/com/fooddelivery/catalog/Store.java#L84)
- [setCnpjOnce](../Backend/src/main/java/br/com/fooddelivery/catalog/Store.java#L85)
- [correctCnpjByAdministrator](../Backend/src/main/java/br/com/fooddelivery/catalog/Store.java#L86)
- [update](../Backend/src/main/java/br/com/fooddelivery/catalog/Store.java#L87)
- [setApproved](../Backend/src/main/java/br/com/fooddelivery/catalog/Store.java#L90)
- [setActive](../Backend/src/main/java/br/com/fooddelivery/catalog/Store.java#L91)
- [setTimezone](../Backend/src/main/java/br/com/fooddelivery/catalog/Store.java#L92)
- [setCoverImageUrl](../Backend/src/main/java/br/com/fooddelivery/catalog/Store.java#L97)
- [setOperatingHours](../Backend/src/main/java/br/com/fooddelivery/catalog/Store.java#L98)

## br/com/fooddelivery/catalog/StoreAssetController.java

[LIDO StoreAssetController.java:1](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreAssetController.java#L1)

- [StoreAssetController](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreAssetController.java#L31)
- [submit](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreAssetController.java#L38)
- [afterCompletion](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreAssetController.java#L49)
- [mine](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreAssetController.java#L55)
- [ownPublishedImage](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreAssetController.java#L61)
- [pending](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreAssetController.java#L68)
- [review](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreAssetController.java#L71)
- [privateImage](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreAssetController.java#L87)
- [readCover](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreAssetController.java#L94)
- [file](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreAssetController.java#L100)
- [validName](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreAssetController.java#L109)
- [subject](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreAssetController.java#L110)
- [requireOwner](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreAssetController.java#L111)
- [view](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreAssetController.java#L112)
- [sanitize](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreAssetController.java#L114)

## br/com/fooddelivery/catalog/StoreCategories.java

[LIDO StoreCategories.java:1](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreCategories.java#L1)

- [StoreCategories](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreCategories.java#L6)
- [isSupported](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreCategories.java#L21)

## br/com/fooddelivery/catalog/StoreCategory.java

[LIDO StoreCategory.java:1](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreCategory.java#L1)

- [StoreCategory](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreCategory.java#L34)
- [StoreCategory](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreCategory.java#L36)
- [slugify](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreCategory.java#L42)
- [getId](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreCategory.java#L50)
- [getSlug](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreCategory.java#L51)
- [getName](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreCategory.java#L52)
- [getEmoji](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreCategory.java#L53)
- [getCreatedAt](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreCategory.java#L54)

## br/com/fooddelivery/catalog/StoreCategoryRepository.java

[LIDO StoreCategoryRepository.java:1](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreCategoryRepository.java#L1)

- [findAllByOrderByNameAsc](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreCategoryRepository.java#L9)
- [findBySlugIgnoreCase](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreCategoryRepository.java#L10)
- [findByNameIgnoreCase](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreCategoryRepository.java#L11)

## br/com/fooddelivery/catalog/StoreCoverSubmission.java

[LIDO StoreCoverSubmission.java:1](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreCoverSubmission.java#L1)

- [StoreCoverSubmission](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreCoverSubmission.java#L18)
- [StoreCoverSubmission](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreCoverSubmission.java#L19)
- [supersede](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreCoverSubmission.java#L20)
- [review](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreCoverSubmission.java#L21)
- [requirePending](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreCoverSubmission.java#L26)
- [getId](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreCoverSubmission.java#L27)
- [getStore](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreCoverSubmission.java#L28)
- [getFileName](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreCoverSubmission.java#L29)
- [getStatus](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreCoverSubmission.java#L30)
- [getReviewNote](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreCoverSubmission.java#L31)
- [getCreatedAt](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreCoverSubmission.java#L32)
- [getReviewedAt](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreCoverSubmission.java#L33)

## br/com/fooddelivery/catalog/StoreCoverSubmissionRepository.java

[LIDO StoreCoverSubmissionRepository.java:1](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreCoverSubmissionRepository.java#L1)

- [findByStoreIdAndStatus](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreCoverSubmissionRepository.java#L7)
- [findFirstByStoreIdOrderByCreatedAtDesc](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreCoverSubmissionRepository.java#L8)
- [findByStatusOrderByCreatedAtAsc](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreCoverSubmissionRepository.java#L9)
- [countByStoreIdAndCreatedAtAfter](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreCoverSubmissionRepository.java#L10)
- [findStoreId](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreCoverSubmissionRepository.java#L11)
- [findByIdForUpdate](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreCoverSubmissionRepository.java#L13)

## br/com/fooddelivery/catalog/StoreHoursChangeService.java

[LIDO StoreHoursChangeService.java:1](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreHoursChangeService.java#L1)

- [StoreHoursChangeService](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreHoursChangeService.java#L21)
- [configuration](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreHoursChangeService.java#L23)
- [owned](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreHoursChangeService.java#L29)
- [future](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreHoursChangeService.java#L30)
- [requireSafeTimezoneChange](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreHoursChangeService.java#L32)
- [shortName](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreHoursChangeService.java#L37)
- [revision](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreHoursChangeService.java#L38)
- [fits](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreHoursChangeService.java#L42)
- [affected](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreHoursChangeService.java#L43)
- [scopedProfessional](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreHoursChangeService.java#L44)
- [scopedRevision](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreHoursChangeService.java#L45)
- [scopedFuture](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreHoursChangeService.java#L46)
- [previewProfessional](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreHoursChangeService.java#L47)
- [saveProfessional](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreHoursChangeService.java#L48)
- [previewScope](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreHoursChangeService.java#L49)
- [preview](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreHoursChangeService.java#L50)
- [preview](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreHoursChangeService.java#L51)
- [save](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreHoursChangeService.java#L52)
- [save](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreHoursChangeService.java#L53)
- [saveScope](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreHoursChangeService.java#L56)

## br/com/fooddelivery/catalog/StoreOperatingHours.java

[LIDO StoreOperatingHours.java:1](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreOperatingHours.java#L1)

- [StoreOperatingHours](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreOperatingHours.java#L13)
- [ExceptionHours](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreOperatingHours.java#L16)
- [Configuration](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreOperatingHours.java#L19)
- [read](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreOperatingHours.java#L21)
- [read](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreOperatingHours.java#L22)
- [read](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreOperatingHours.java#L23)
- [save](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreOperatingHours.java#L33)
- [save](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreOperatingHours.java#L38)
- [fits](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreOperatingHours.java#L39)
- [validate](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreOperatingHours.java#L40)
- [normalize](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreOperatingHours.java#L61)
- [rejectOverlap](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreOperatingHours.java#L68)
- [minute](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreOperatingHours.java#L69)
- [endMinute](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreOperatingHours.java#L74)
- [exceptionFor](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreOperatingHours.java#L75)
- [anchored](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreOperatingHours.java#L76)
- [dayRanges](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreOperatingHours.java#L77)
- [boundary](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreOperatingHours.java#L85)
- [isOpenAt](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreOperatingHours.java#L86)
- [isOpenAt](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreOperatingHours.java#L87)
- [fits](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreOperatingHours.java#L88)
- [fits](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreOperatingHours.java#L90)
- [requireOpenForInterval](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreOperatingHours.java#L97)
- [requireOpenNow](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreOperatingHours.java#L98)
- [requireOpenAt](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreOperatingHours.java#L99)

## br/com/fooddelivery/catalog/StoreProfessional.java

[LIDO StoreProfessional.java:1](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreProfessional.java#L1)

- [isOperatingHoursEnabled](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreProfessional.java#L16)
- [getWeeklyHoursJson](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreProfessional.java#L16)
- [getHoursExceptionsJson](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreProfessional.java#L16)
- [setOperatingHours](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreProfessional.java#L17)
- [StoreProfessional](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreProfessional.java#L18)
- [StoreProfessional](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreProfessional.java#L19)
- [getId](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreProfessional.java#L20)
- [getStore](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreProfessional.java#L20)
- [getName](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreProfessional.java#L20)
- [isActive](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreProfessional.java#L20)
- [updateName](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreProfessional.java#L21)
- [setActive](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreProfessional.java#L22)

## br/com/fooddelivery/catalog/StoreProfessionalRepository.java

[LIDO StoreProfessionalRepository.java:1](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreProfessionalRepository.java#L1)

- [findByStoreIdOrderByNameAsc](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreProfessionalRepository.java#L8)
- [findByStoreIdAndActiveTrueOrderByNameAsc](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreProfessionalRepository.java#L9)

## br/com/fooddelivery/catalog/StoreRepository.java

[LIDO StoreRepository.java:1](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreRepository.java#L1)

- [findByIdForUpdate](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreRepository.java#L7)
- [findByActiveTrueAndApprovedTrue](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreRepository.java#L10)
- [findByOwnerId](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreRepository.java#L11)
- [findByActiveAndApproved](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreRepository.java#L12)
- [findByActiveFalse](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreRepository.java#L13)
- [countByActiveAndApproved](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreRepository.java#L14)
- [countByActiveFalse](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreRepository.java#L15)
- [countByCategoryIgnoreCase](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreRepository.java#L16)
- [findByCoverImageUrl](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreRepository.java#L17)

## br/com/fooddelivery/communication/OperationMessage.java

[LIDO OperationMessage.java:1](../Backend/src/main/java/br/com/fooddelivery/communication/OperationMessage.java#L1)

- [OperationMessage](../Backend/src/main/java/br/com/fooddelivery/communication/OperationMessage.java#L22)
- [OperationMessage](../Backend/src/main/java/br/com/fooddelivery/communication/OperationMessage.java#L23)
- [forOrder](../Backend/src/main/java/br/com/fooddelivery/communication/OperationMessage.java#L24)
- [forReservation](../Backend/src/main/java/br/com/fooddelivery/communication/OperationMessage.java#L25)
- [forDelivery](../Backend/src/main/java/br/com/fooddelivery/communication/OperationMessage.java#L26)
- [getId](../Backend/src/main/java/br/com/fooddelivery/communication/OperationMessage.java#L27)
- [getSender](../Backend/src/main/java/br/com/fooddelivery/communication/OperationMessage.java#L28)
- [getBody](../Backend/src/main/java/br/com/fooddelivery/communication/OperationMessage.java#L29)
- [getCreatedAt](../Backend/src/main/java/br/com/fooddelivery/communication/OperationMessage.java#L30)

## br/com/fooddelivery/communication/OperationMessageController.java

[LIDO OperationMessageController.java:1](../Backend/src/main/java/br/com/fooddelivery/communication/OperationMessageController.java#L1)

- [OperationMessageController](../Backend/src/main/java/br/com/fooddelivery/communication/OperationMessageController.java#L43)
- [orderMessages](../Backend/src/main/java/br/com/fooddelivery/communication/OperationMessageController.java#L50)
- [sendOrderMessage](../Backend/src/main/java/br/com/fooddelivery/communication/OperationMessageController.java#L64)
- [reservationMessages](../Backend/src/main/java/br/com/fooddelivery/communication/OperationMessageController.java#L80)
- [sendReservationMessage](../Backend/src/main/java/br/com/fooddelivery/communication/OperationMessageController.java#L94)
- [deliveryMessages](../Backend/src/main/java/br/com/fooddelivery/communication/OperationMessageController.java#L110)
- [sendDeliveryMessage](../Backend/src/main/java/br/com/fooddelivery/communication/OperationMessageController.java#L121)
- [newestFirst](../Backend/src/main/java/br/com/fooddelivery/communication/OperationMessageController.java#L138)
- [chronological](../Backend/src/main/java/br/com/fooddelivery/communication/OperationMessageController.java#L139)
- [view](../Backend/src/main/java/br/com/fooddelivery/communication/OperationMessageController.java#L140)
- [account](../Backend/src/main/java/br/com/fooddelivery/communication/OperationMessageController.java#L141)
- [subject](../Backend/src/main/java/br/com/fooddelivery/communication/OperationMessageController.java#L142)
- [requireOrderParticipant](../Backend/src/main/java/br/com/fooddelivery/communication/OperationMessageController.java#L143)
- [requireReservationParticipant](../Backend/src/main/java/br/com/fooddelivery/communication/OperationMessageController.java#L144)
- [requireDeliveryParticipant](../Backend/src/main/java/br/com/fooddelivery/communication/OperationMessageController.java#L145)
- [shortId](../Backend/src/main/java/br/com/fooddelivery/communication/OperationMessageController.java#L148)
- [isUnpaid](../Backend/src/main/java/br/com/fooddelivery/communication/OperationMessageController.java#L149)
- [isTerminal](../Backend/src/main/java/br/com/fooddelivery/communication/OperationMessageController.java#L150)
- [isTerminal](../Backend/src/main/java/br/com/fooddelivery/communication/OperationMessageController.java#L151)
- [terminalOrderMessage](../Backend/src/main/java/br/com/fooddelivery/communication/OperationMessageController.java#L152)
- [terminalReservationMessage](../Backend/src/main/java/br/com/fooddelivery/communication/OperationMessageController.java#L153)
- [ThreadView](../Backend/src/main/java/br/com/fooddelivery/communication/OperationMessageController.java#L158)

## br/com/fooddelivery/communication/OperationMessageRepository.java

[LIDO OperationMessageRepository.java:1](../Backend/src/main/java/br/com/fooddelivery/communication/OperationMessageRepository.java#L1)

- [findByOrder_IdOrderByCreatedAtDesc](../Backend/src/main/java/br/com/fooddelivery/communication/OperationMessageRepository.java#L9)
- [findByReservation_IdOrderByCreatedAtDesc](../Backend/src/main/java/br/com/fooddelivery/communication/OperationMessageRepository.java#L10)
- [findByDeliveryTask_IdOrderByCreatedAtDesc](../Backend/src/main/java/br/com/fooddelivery/communication/OperationMessageRepository.java#L11)

## br/com/fooddelivery/config/AdminBootstrap.java

[LIDO AdminBootstrap.java:1](../Backend/src/main/java/br/com/fooddelivery/config/AdminBootstrap.java#L1)

- [AdminBootstrap](../Backend/src/main/java/br/com/fooddelivery/config/AdminBootstrap.java#L15)
- [run](../Backend/src/main/java/br/com/fooddelivery/config/AdminBootstrap.java#L16)

## br/com/fooddelivery/config/AuthenticatedAccessManager.java

[LIDO AuthenticatedAccessManager.java:1](../Backend/src/main/java/br/com/fooddelivery/config/AuthenticatedAccessManager.java#L1)

- [authorize](../Backend/src/main/java/br/com/fooddelivery/config/AuthenticatedAccessManager.java#L12)

## br/com/fooddelivery/config/AuthenticationRateLimitFilter.java

[LIDO AuthenticationRateLimitFilter.java:1](../Backend/src/main/java/br/com/fooddelivery/config/AuthenticationRateLimitFilter.java#L1)

- [AuthenticationRateLimitFilter](../Backend/src/main/java/br/com/fooddelivery/config/AuthenticationRateLimitFilter.java#L45)
- [AuthenticationRateLimitFilter](../Backend/src/main/java/br/com/fooddelivery/config/AuthenticationRateLimitFilter.java#L47)
- [AuthenticationRateLimitFilter](../Backend/src/main/java/br/com/fooddelivery/config/AuthenticationRateLimitFilter.java#L51)
- [peerAddress](../Backend/src/main/java/br/com/fooddelivery/config/AuthenticationRateLimitFilter.java#L56)
- [isLoopback](../Backend/src/main/java/br/com/fooddelivery/config/AuthenticationRateLimitFilter.java#L63)
- [isLiteralAddress](../Backend/src/main/java/br/com/fooddelivery/config/AuthenticationRateLimitFilter.java#L68)
- [doFilterInternal](../Backend/src/main/java/br/com/fooddelivery/config/AuthenticationRateLimitFilter.java#L79)
- [digest](../Backend/src/main/java/br/com/fooddelivery/config/AuthenticationRateLimitFilter.java#L140)
- [release](../Backend/src/main/java/br/com/fooddelivery/config/AuthenticationRateLimitFilter.java#L148)
- [acquire](../Backend/src/main/java/br/com/fooddelivery/config/AuthenticationRateLimitFilter.java#L154)
- [acquireLocal](../Backend/src/main/java/br/com/fooddelivery/config/AuthenticationRateLimitFilter.java#L159)
- [evictExpired](../Backend/src/main/java/br/com/fooddelivery/config/AuthenticationRateLimitFilter.java#L174)
- [limitFor](../Backend/src/main/java/br/com/fooddelivery/config/AuthenticationRateLimitFilter.java#L179)
- [Window](../Backend/src/main/java/br/com/fooddelivery/config/AuthenticationRateLimitFilter.java#L198)
- [ReplayBodyRequest](../Backend/src/main/java/br/com/fooddelivery/config/AuthenticationRateLimitFilter.java#L203)
- [getInputStream](../Backend/src/main/java/br/com/fooddelivery/config/AuthenticationRateLimitFilter.java#L204)
- [read](../Backend/src/main/java/br/com/fooddelivery/config/AuthenticationRateLimitFilter.java#L207)
- [read](../Backend/src/main/java/br/com/fooddelivery/config/AuthenticationRateLimitFilter.java#L208)
- [isFinished](../Backend/src/main/java/br/com/fooddelivery/config/AuthenticationRateLimitFilter.java#L209)
- [isReady](../Backend/src/main/java/br/com/fooddelivery/config/AuthenticationRateLimitFilter.java#L210)
- [setReadListener](../Backend/src/main/java/br/com/fooddelivery/config/AuthenticationRateLimitFilter.java#L211)
- [getReader](../Backend/src/main/java/br/com/fooddelivery/config/AuthenticationRateLimitFilter.java#L214)

## br/com/fooddelivery/config/CookieOrBearerTokenResolver.java

[LIDO CookieOrBearerTokenResolver.java:1](../Backend/src/main/java/br/com/fooddelivery/config/CookieOrBearerTokenResolver.java#L1)

- [CookieOrBearerTokenResolver](../Backend/src/main/java/br/com/fooddelivery/config/CookieOrBearerTokenResolver.java#L13)
- [CookieOrBearerTokenResolver](../Backend/src/main/java/br/com/fooddelivery/config/CookieOrBearerTokenResolver.java#L14)
- [resolve](../Backend/src/main/java/br/com/fooddelivery/config/CookieOrBearerTokenResolver.java#L16)

## br/com/fooddelivery/config/DemoBootstrap.java

[LIDO DemoBootstrap.java:1](../Backend/src/main/java/br/com/fooddelivery/config/DemoBootstrap.java#L1)

- [DemoBootstrap](../Backend/src/main/java/br/com/fooddelivery/config/DemoBootstrap.java#L21)
- [run](../Backend/src/main/java/br/com/fooddelivery/config/DemoBootstrap.java#L25)
- [create](../Backend/src/main/java/br/com/fooddelivery/config/DemoBootstrap.java#L43)

## br/com/fooddelivery/config/DemoController.java

[LIDO DemoController.java:1](../Backend/src/main/java/br/com/fooddelivery/config/DemoController.java#L1)

- [DemoController](../Backend/src/main/java/br/com/fooddelivery/config/DemoController.java#L21)
- [status](../Backend/src/main/java/br/com/fooddelivery/config/DemoController.java#L24)
- [messages](../Backend/src/main/java/br/com/fooddelivery/config/DemoController.java#L25)
- [payment](../Backend/src/main/java/br/com/fooddelivery/config/DemoController.java#L28)

## br/com/fooddelivery/config/DemoEnvironment.java

[LIDO DemoEnvironment.java:1](../Backend/src/main/java/br/com/fooddelivery/config/DemoEnvironment.java#L1)

- [DemoEnvironment](../Backend/src/main/java/br/com/fooddelivery/config/DemoEnvironment.java#L14)
- [enabled](../Backend/src/main/java/br/com/fooddelivery/config/DemoEnvironment.java#L19)
- [capture](../Backend/src/main/java/br/com/fooddelivery/config/DemoEnvironment.java#L20)
- [messages](../Backend/src/main/java/br/com/fooddelivery/config/DemoEnvironment.java#L25)

## br/com/fooddelivery/config/DemoExternalGuard.java

[LIDO DemoExternalGuard.java:1](../Backend/src/main/java/br/com/fooddelivery/config/DemoExternalGuard.java#L1)

- [doFilterInternal](../Backend/src/main/java/br/com/fooddelivery/config/DemoExternalGuard.java#L14)

## br/com/fooddelivery/config/PostgresRateWindows.java

[LIDO PostgresRateWindows.java:1](../Backend/src/main/java/br/com/fooddelivery/config/PostgresRateWindows.java#L1)

- [PostgresRateWindows](../Backend/src/main/java/br/com/fooddelivery/config/PostgresRateWindows.java#L12)
- [acquire](../Backend/src/main/java/br/com/fooddelivery/config/PostgresRateWindows.java#L16)

## br/com/fooddelivery/config/ProductionGuard.java

[LIDO ProductionGuard.java:1](../Backend/src/main/java/br/com/fooddelivery/config/ProductionGuard.java#L1)

- [ProductionGuard](../Backend/src/main/java/br/com/fooddelivery/config/ProductionGuard.java#L13)
- [run](../Backend/src/main/java/br/com/fooddelivery/config/ProductionGuard.java#L14)
- [validate](../Backend/src/main/java/br/com/fooddelivery/config/ProductionGuard.java#L15)
- [httpsOrigin](../Backend/src/main/java/br/com/fooddelivery/config/ProductionGuard.java#L25)

## br/com/fooddelivery/config/ProxyDiagnostic.java

[LIDO ProxyDiagnostic.java:1](../Backend/src/main/java/br/com/fooddelivery/config/ProxyDiagnostic.java#L1)

- [ProxyDiagnostic](../Backend/src/main/java/br/com/fooddelivery/config/ProxyDiagnostic.java#L25)
- [fingerprint](../Backend/src/main/java/br/com/fooddelivery/config/ProxyDiagnostic.java#L29)
- [diagnose](../Backend/src/main/java/br/com/fooddelivery/config/ProxyDiagnostic.java#L36)

## br/com/fooddelivery/config/SecurityConfig.java

[LIDO SecurityConfig.java:1](../Backend/src/main/java/br/com/fooddelivery/config/SecurityConfig.java#L1)

- [authenticatedAccessManager](../Backend/src/main/java/br/com/fooddelivery/config/SecurityConfig.java#L43)
- [passwordEncoder](../Backend/src/main/java/br/com/fooddelivery/config/SecurityConfig.java#L46)
- [userDetailsService](../Backend/src/main/java/br/com/fooddelivery/config/SecurityConfig.java#L49)
- [authenticationProvider](../Backend/src/main/java/br/com/fooddelivery/config/SecurityConfig.java#L60)
- [authenticationManager](../Backend/src/main/java/br/com/fooddelivery/config/SecurityConfig.java#L67)
- [jwtSecretKey](../Backend/src/main/java/br/com/fooddelivery/config/SecurityConfig.java#L72)
- [jwtEncoder](../Backend/src/main/java/br/com/fooddelivery/config/SecurityConfig.java#L79)
- [jwtDecoder](../Backend/src/main/java/br/com/fooddelivery/config/SecurityConfig.java#L82)
- [jwtAuthenticationConverter](../Backend/src/main/java/br/com/fooddelivery/config/SecurityConfig.java#L111)
- [corsConfigurationSource](../Backend/src/main/java/br/com/fooddelivery/config/SecurityConfig.java#L121)
- [securityFilterChain](../Backend/src/main/java/br/com/fooddelivery/config/SecurityConfig.java#L134)

## br/com/fooddelivery/config/SessionOriginFilter.java

[LIDO SessionOriginFilter.java:1](../Backend/src/main/java/br/com/fooddelivery/config/SessionOriginFilter.java#L1)

- [SessionOriginFilter](../Backend/src/main/java/br/com/fooddelivery/config/SessionOriginFilter.java#L20)
- [SessionOriginFilter](../Backend/src/main/java/br/com/fooddelivery/config/SessionOriginFilter.java#L23)
- [doFilterInternal](../Backend/src/main/java/br/com/fooddelivery/config/SessionOriginFilter.java#L29)
- [hasSessionCookie](../Backend/src/main/java/br/com/fooddelivery/config/SessionOriginFilter.java#L42)
- [isMutation](../Backend/src/main/java/br/com/fooddelivery/config/SessionOriginFilter.java#L51)

## br/com/fooddelivery/delivery/DeliveryController.java

[LIDO DeliveryController.java:1](../Backend/src/main/java/br/com/fooddelivery/delivery/DeliveryController.java#L1)

- [DeliveryController](../Backend/src/main/java/br/com/fooddelivery/delivery/DeliveryController.java#L16)
- [offer](../Backend/src/main/java/br/com/fooddelivery/delivery/DeliveryController.java#L17)
- [offers](../Backend/src/main/java/br/com/fooddelivery/delivery/DeliveryController.java#L20)
- [mine](../Backend/src/main/java/br/com/fooddelivery/delivery/DeliveryController.java#L21)
- [accept](../Backend/src/main/java/br/com/fooddelivery/delivery/DeliveryController.java#L22)
- [progress](../Backend/src/main/java/br/com/fooddelivery/delivery/DeliveryController.java#L24)
- [location](../Backend/src/main/java/br/com/fooddelivery/delivery/DeliveryController.java#L26)
- [subject](../Backend/src/main/java/br/com/fooddelivery/delivery/DeliveryController.java#L27)
- [requireReady](../Backend/src/main/java/br/com/fooddelivery/delivery/DeliveryController.java#L31)
- [view](../Backend/src/main/java/br/com/fooddelivery/delivery/DeliveryController.java#L32)

## br/com/fooddelivery/delivery/DeliveryRepository.java

[LIDO DeliveryRepository.java:1](../Backend/src/main/java/br/com/fooddelivery/delivery/DeliveryRepository.java#L1)

- [findByStatusOrderByCreatedAt](../Backend/src/main/java/br/com/fooddelivery/delivery/DeliveryRepository.java#L7)
- [findByCourierIdOrderByCreatedAtDesc](../Backend/src/main/java/br/com/fooddelivery/delivery/DeliveryRepository.java#L8)
- [findByOrderId](../Backend/src/main/java/br/com/fooddelivery/delivery/DeliveryRepository.java#L9)
- [claim](../Backend/src/main/java/br/com/fooddelivery/delivery/DeliveryRepository.java#L10)

## br/com/fooddelivery/delivery/DeliveryStatus.java

[LIDO DeliveryStatus.java:1](../Backend/src/main/java/br/com/fooddelivery/delivery/DeliveryStatus.java#L1)


## br/com/fooddelivery/delivery/DeliveryTask.java

[LIDO DeliveryTask.java:1](../Backend/src/main/java/br/com/fooddelivery/delivery/DeliveryTask.java#L1)

- [DeliveryTask](../Backend/src/main/java/br/com/fooddelivery/delivery/DeliveryTask.java#L22)
- [DeliveryTask](../Backend/src/main/java/br/com/fooddelivery/delivery/DeliveryTask.java#L22)
- [getCourierFeeCents](../Backend/src/main/java/br/com/fooddelivery/delivery/DeliveryTask.java#L23)
- [setCourierFeeOnce](../Backend/src/main/java/br/com/fooddelivery/delivery/DeliveryTask.java#L24)
- [getId](../Backend/src/main/java/br/com/fooddelivery/delivery/DeliveryTask.java#L25)
- [getOrder](../Backend/src/main/java/br/com/fooddelivery/delivery/DeliveryTask.java#L25)
- [getCourier](../Backend/src/main/java/br/com/fooddelivery/delivery/DeliveryTask.java#L25)
- [getStatus](../Backend/src/main/java/br/com/fooddelivery/delivery/DeliveryTask.java#L25)
- [getCreatedAt](../Backend/src/main/java/br/com/fooddelivery/delivery/DeliveryTask.java#L25)
- [assign](../Backend/src/main/java/br/com/fooddelivery/delivery/DeliveryTask.java#L26)
- [requireCancellable](../Backend/src/main/java/br/com/fooddelivery/delivery/DeliveryTask.java#L27)
- [cancel](../Backend/src/main/java/br/com/fooddelivery/delivery/DeliveryTask.java#L28)
- [advance](../Backend/src/main/java/br/com/fooddelivery/delivery/DeliveryTask.java#L29)
- [updateLocation](../Backend/src/main/java/br/com/fooddelivery/delivery/DeliveryTask.java#L30)
- [getCourierLatitude](../Backend/src/main/java/br/com/fooddelivery/delivery/DeliveryTask.java#L31)
- [getCourierLongitude](../Backend/src/main/java/br/com/fooddelivery/delivery/DeliveryTask.java#L31)
- [getLocationUpdatedAt](../Backend/src/main/java/br/com/fooddelivery/delivery/DeliveryTask.java#L31)

## br/com/fooddelivery/finance/CourierCompensation.java

[LIDO CourierCompensation.java:1](../Backend/src/main/java/br/com/fooddelivery/finance/CourierCompensation.java#L1)

- [isConfigured](../Backend/src/main/java/br/com/fooddelivery/finance/CourierCompensation.java#L10)
- [getAmountCents](../Backend/src/main/java/br/com/fooddelivery/finance/CourierCompensation.java#L10)
- [getUpdatedAt](../Backend/src/main/java/br/com/fooddelivery/finance/CourierCompensation.java#L10)
- [configure](../Backend/src/main/java/br/com/fooddelivery/finance/CourierCompensation.java#L11)

## br/com/fooddelivery/finance/CourierCompensationRepository.java

[LIDO CourierCompensationRepository.java:1](../Backend/src/main/java/br/com/fooddelivery/finance/CourierCompensationRepository.java#L1)

- [lockPolicy](../Backend/src/main/java/br/com/fooddelivery/finance/CourierCompensationRepository.java#L6)

## br/com/fooddelivery/finance/CourierEarning.java

[LIDO CourierEarning.java:1](../Backend/src/main/java/br/com/fooddelivery/finance/CourierEarning.java#L1)

- [CourierEarning](../Backend/src/main/java/br/com/fooddelivery/finance/CourierEarning.java#L12)
- [CourierEarning](../Backend/src/main/java/br/com/fooddelivery/finance/CourierEarning.java#L13)
- [getId](../Backend/src/main/java/br/com/fooddelivery/finance/CourierEarning.java#L14)
- [getDeliveryId](../Backend/src/main/java/br/com/fooddelivery/finance/CourierEarning.java#L14)
- [getAmountCents](../Backend/src/main/java/br/com/fooddelivery/finance/CourierEarning.java#L14)
- [getCreatedAt](../Backend/src/main/java/br/com/fooddelivery/finance/CourierEarning.java#L14)

## br/com/fooddelivery/finance/CourierEarningRepository.java

[LIDO CourierEarningRepository.java:1](../Backend/src/main/java/br/com/fooddelivery/finance/CourierEarningRepository.java#L1)

- [existsByDeliveryId](../Backend/src/main/java/br/com/fooddelivery/finance/CourierEarningRepository.java#L7)
- [total](../Backend/src/main/java/br/com/fooddelivery/finance/CourierEarningRepository.java#L8)
- [findByCourierIdOrderByCreatedAtDesc](../Backend/src/main/java/br/com/fooddelivery/finance/CourierEarningRepository.java#L9)

## br/com/fooddelivery/finance/CourierFinanceController.java

[LIDO CourierFinanceController.java:1](../Backend/src/main/java/br/com/fooddelivery/finance/CourierFinanceController.java#L1)

- [CourierFinanceController](../Backend/src/main/java/br/com/fooddelivery/finance/CourierFinanceController.java#L14)
- [actor](../Backend/src/main/java/br/com/fooddelivery/finance/CourierFinanceController.java#L15)
- [mine](../Backend/src/main/java/br/com/fooddelivery/finance/CourierFinanceController.java#L16)
- [code](../Backend/src/main/java/br/com/fooddelivery/finance/CourierFinanceController.java#L17)
- [request](../Backend/src/main/java/br/com/fooddelivery/finance/CourierFinanceController.java#L18)
- [cancel](../Backend/src/main/java/br/com/fooddelivery/finance/CourierFinanceController.java#L19)
- [admin](../Backend/src/main/java/br/com/fooddelivery/finance/CourierFinanceController.java#L20)
- [policy](../Backend/src/main/java/br/com/fooddelivery/finance/CourierFinanceController.java#L21)
- [decision](../Backend/src/main/java/br/com/fooddelivery/finance/CourierFinanceController.java#L22)
- [paid](../Backend/src/main/java/br/com/fooddelivery/finance/CourierFinanceController.java#L23)

## br/com/fooddelivery/finance/CourierFinanceService.java

[LIDO CourierFinanceService.java:1](../Backend/src/main/java/br/com/fooddelivery/finance/CourierFinanceService.java#L1)

- [CourierFinanceService](../Backend/src/main/java/br/com/fooddelivery/finance/CourierFinanceService.java#L18)
- [policy](../Backend/src/main/java/br/com/fooddelivery/finance/CourierFinanceService.java#L23)
- [requiredFee](../Backend/src/main/java/br/com/fooddelivery/finance/CourierFinanceService.java#L24)
- [account](../Backend/src/main/java/br/com/fooddelivery/finance/CourierFinanceService.java#L25)
- [reauthenticate](../Backend/src/main/java/br/com/fooddelivery/finance/CourierFinanceService.java#L26)
- [configure](../Backend/src/main/java/br/com/fooddelivery/finance/CourierFinanceService.java#L27)
- [requireAdmin](../Backend/src/main/java/br/com/fooddelivery/finance/CourierFinanceService.java#L28)
- [creditDelivered](../Backend/src/main/java/br/com/fooddelivery/finance/CourierFinanceService.java#L29)
- [summary](../Backend/src/main/java/br/com/fooddelivery/finance/CourierFinanceService.java#L37)
- [requestCode](../Backend/src/main/java/br/com/fooddelivery/finance/CourierFinanceService.java#L38)
- [request](../Backend/src/main/java/br/com/fooddelivery/finance/CourierFinanceService.java#L39)
- [cancel](../Backend/src/main/java/br/com/fooddelivery/finance/CourierFinanceService.java#L49)
- [decide](../Backend/src/main/java/br/com/fooddelivery/finance/CourierFinanceService.java#L50)
- [paid](../Backend/src/main/java/br/com/fooddelivery/finance/CourierFinanceService.java#L51)
- [lockedPayout](../Backend/src/main/java/br/com/fooddelivery/finance/CourierFinanceService.java#L52)
- [mine](../Backend/src/main/java/br/com/fooddelivery/finance/CourierFinanceService.java#L53)
- [all](../Backend/src/main/java/br/com/fooddelivery/finance/CourierFinanceService.java#L54)
- [earnings](../Backend/src/main/java/br/com/fooddelivery/finance/CourierFinanceService.java#L55)
- [view](../Backend/src/main/java/br/com/fooddelivery/finance/CourierFinanceService.java#L56)

## br/com/fooddelivery/finance/CourierPayout.java

[LIDO CourierPayout.java:1](../Backend/src/main/java/br/com/fooddelivery/finance/CourierPayout.java#L1)

- [CourierPayout](../Backend/src/main/java/br/com/fooddelivery/finance/CourierPayout.java#L21)
- [CourierPayout](../Backend/src/main/java/br/com/fooddelivery/finance/CourierPayout.java#L22)
- [getId](../Backend/src/main/java/br/com/fooddelivery/finance/CourierPayout.java#L23)
- [getCourierId](../Backend/src/main/java/br/com/fooddelivery/finance/CourierPayout.java#L23)
- [getAmountCents](../Backend/src/main/java/br/com/fooddelivery/finance/CourierPayout.java#L23)
- [getDestinationCpf](../Backend/src/main/java/br/com/fooddelivery/finance/CourierPayout.java#L23)
- [getStatus](../Backend/src/main/java/br/com/fooddelivery/finance/CourierPayout.java#L23)
- [getRequestKey](../Backend/src/main/java/br/com/fooddelivery/finance/CourierPayout.java#L23)
- [getCreatedAt](../Backend/src/main/java/br/com/fooddelivery/finance/CourierPayout.java#L23)
- [getDecidedAt](../Backend/src/main/java/br/com/fooddelivery/finance/CourierPayout.java#L23)
- [getPaidAt](../Backend/src/main/java/br/com/fooddelivery/finance/CourierPayout.java#L23)
- [getExternalReference](../Backend/src/main/java/br/com/fooddelivery/finance/CourierPayout.java#L23)
- [getDecisionNote](../Backend/src/main/java/br/com/fooddelivery/finance/CourierPayout.java#L23)
- [cancel](../Backend/src/main/java/br/com/fooddelivery/finance/CourierPayout.java#L24)
- [decide](../Backend/src/main/java/br/com/fooddelivery/finance/CourierPayout.java#L25)
- [recordPaid](../Backend/src/main/java/br/com/fooddelivery/finance/CourierPayout.java#L26)

## br/com/fooddelivery/finance/CourierPayoutRepository.java

[LIDO CourierPayoutRepository.java:1](../Backend/src/main/java/br/com/fooddelivery/finance/CourierPayoutRepository.java#L1)

- [findByCourierIdAndRequestKey](../Backend/src/main/java/br/com/fooddelivery/finance/CourierPayoutRepository.java#L7)
- [total](../Backend/src/main/java/br/com/fooddelivery/finance/CourierPayoutRepository.java#L8)
- [findByCourierIdOrderByCreatedAtDesc](../Backend/src/main/java/br/com/fooddelivery/finance/CourierPayoutRepository.java#L9)
- [findAllByOrderByCreatedAtDesc](../Backend/src/main/java/br/com/fooddelivery/finance/CourierPayoutRepository.java#L10)

## br/com/fooddelivery/identity/Account.java

[LIDO Account.java:1](../Backend/src/main/java/br/com/fooddelivery/identity/Account.java#L1)

- [Account](../Backend/src/main/java/br/com/fooddelivery/identity/Account.java#L93)
- [Account](../Backend/src/main/java/br/com/fooddelivery/identity/Account.java#L95)
- [getId](../Backend/src/main/java/br/com/fooddelivery/identity/Account.java#L101)
- [getEmail](../Backend/src/main/java/br/com/fooddelivery/identity/Account.java#L102)
- [getName](../Backend/src/main/java/br/com/fooddelivery/identity/Account.java#L103)
- [getPasswordHash](../Backend/src/main/java/br/com/fooddelivery/identity/Account.java#L104)
- [getRole](../Backend/src/main/java/br/com/fooddelivery/identity/Account.java#L105)
- [isActive](../Backend/src/main/java/br/com/fooddelivery/identity/Account.java#L106)
- [getOperatorApplicationStatus](../Backend/src/main/java/br/com/fooddelivery/identity/Account.java#L107)
- [getCpf](../Backend/src/main/java/br/com/fooddelivery/identity/Account.java#L108)
- [getGrantedRoles](../Backend/src/main/java/br/com/fooddelivery/identity/Account.java#L109)
- [getRegisteredRoles](../Backend/src/main/java/br/com/fooddelivery/identity/Account.java#L114)
- [getRequestedOperatorRole](../Backend/src/main/java/br/com/fooddelivery/identity/Account.java#L115)
- [isPasswordChangeRequired](../Backend/src/main/java/br/com/fooddelivery/identity/Account.java#L116)
- [getCredentialVersion](../Backend/src/main/java/br/com/fooddelivery/identity/Account.java#L117)
- [getCreatedAt](../Backend/src/main/java/br/com/fooddelivery/identity/Account.java#L118)
- [getPhone](../Backend/src/main/java/br/com/fooddelivery/identity/Account.java#L119)
- [isPhoneVerified](../Backend/src/main/java/br/com/fooddelivery/identity/Account.java#L120)
- [getAddressLine](../Backend/src/main/java/br/com/fooddelivery/identity/Account.java#L121)
- [getAddressComplement](../Backend/src/main/java/br/com/fooddelivery/identity/Account.java#L122)
- [getNeighborhood](../Backend/src/main/java/br/com/fooddelivery/identity/Account.java#L123)
- [getCity](../Backend/src/main/java/br/com/fooddelivery/identity/Account.java#L124)
- [getState](../Backend/src/main/java/br/com/fooddelivery/identity/Account.java#L125)
- [getPostalCode](../Backend/src/main/java/br/com/fooddelivery/identity/Account.java#L126)
- [setRole](../Backend/src/main/java/br/com/fooddelivery/identity/Account.java#L127)
- [deactivate](../Backend/src/main/java/br/com/fooddelivery/identity/Account.java#L134)
- [submitOperatorApplication](../Backend/src/main/java/br/com/fooddelivery/identity/Account.java#L135)
- [approveOperatorApplication](../Backend/src/main/java/br/com/fooddelivery/identity/Account.java#L144)
- [rejectOperatorApplication](../Backend/src/main/java/br/com/fooddelivery/identity/Account.java#L151)
- [activate](../Backend/src/main/java/br/com/fooddelivery/identity/Account.java#L157)
- [setRoleActive](../Backend/src/main/java/br/com/fooddelivery/identity/Account.java#L159)
- [setCpfOnce](../Backend/src/main/java/br/com/fooddelivery/identity/Account.java#L170)
- [setCpfByAdministrator](../Backend/src/main/java/br/com/fooddelivery/identity/Account.java#L178)
- [changeEmailByAdministrator](../Backend/src/main/java/br/com/fooddelivery/identity/Account.java#L184)
- [changePassword](../Backend/src/main/java/br/com/fooddelivery/identity/Account.java#L190)
- [requirePasswordChange](../Backend/src/main/java/br/com/fooddelivery/identity/Account.java#L191)
- [getActiveRoles](../Backend/src/main/java/br/com/fooddelivery/identity/Account.java#L193)
- [parseRoles](../Backend/src/main/java/br/com/fooddelivery/identity/Account.java#L194)
- [encodeRoles](../Backend/src/main/java/br/com/fooddelivery/identity/Account.java#L200)
- [updateProfile](../Backend/src/main/java/br/com/fooddelivery/identity/Account.java#L202)
- [markPhoneVerified](../Backend/src/main/java/br/com/fooddelivery/identity/Account.java#L217)
- [updateAddress](../Backend/src/main/java/br/com/fooddelivery/identity/Account.java#L219)

## br/com/fooddelivery/identity/AccountRepository.java

[LIDO AccountRepository.java:1](../Backend/src/main/java/br/com/fooddelivery/identity/AccountRepository.java#L1)

- [findOperators](../Backend/src/main/java/br/com/fooddelivery/identity/AccountRepository.java#L14)
- [countOperators](../Backend/src/main/java/br/com/fooddelivery/identity/AccountRepository.java#L16)
- [findByEmailIgnoreCase](../Backend/src/main/java/br/com/fooddelivery/identity/AccountRepository.java#L18)
- [findByEmailForUpdate](../Backend/src/main/java/br/com/fooddelivery/identity/AccountRepository.java#L19)
- [existsByEmailIgnoreCase](../Backend/src/main/java/br/com/fooddelivery/identity/AccountRepository.java#L22)
- [existsByEmailIgnoreCaseAndIdNot](../Backend/src/main/java/br/com/fooddelivery/identity/AccountRepository.java#L23)
- [existsByCpf](../Backend/src/main/java/br/com/fooddelivery/identity/AccountRepository.java#L24)
- [findByCpf](../Backend/src/main/java/br/com/fooddelivery/identity/AccountRepository.java#L25)
- [findByRoleIn](../Backend/src/main/java/br/com/fooddelivery/identity/AccountRepository.java#L26)
- [findByOperatorApplicationStatus](../Backend/src/main/java/br/com/fooddelivery/identity/AccountRepository.java#L27)
- [findByIdForUpdate](../Backend/src/main/java/br/com/fooddelivery/identity/AccountRepository.java#L28)

## br/com/fooddelivery/identity/AccountRole.java

[LIDO AccountRole.java:1](../Backend/src/main/java/br/com/fooddelivery/identity/AccountRole.java#L1)


## br/com/fooddelivery/identity/AdminMfa.java

[LIDO AdminMfa.java:1](../Backend/src/main/java/br/com/fooddelivery/identity/AdminMfa.java#L1)

- [AdminMfa](../Backend/src/main/java/br/com/fooddelivery/identity/AdminMfa.java#L15)
- [AdminMfa](../Backend/src/main/java/br/com/fooddelivery/identity/AdminMfa.java#L15)
- [isEnabled](../Backend/src/main/java/br/com/fooddelivery/identity/AdminMfa.java#L16)
- [getEncryptedSecret](../Backend/src/main/java/br/com/fooddelivery/identity/AdminMfa.java#L16)
- [getLastCounter](../Backend/src/main/java/br/com/fooddelivery/identity/AdminMfa.java#L16)
- [getRecoveryHashes](../Backend/src/main/java/br/com/fooddelivery/identity/AdminMfa.java#L16)
- [getUpdatedAt](../Backend/src/main/java/br/com/fooddelivery/identity/AdminMfa.java#L16)
- [ready](../Backend/src/main/java/br/com/fooddelivery/identity/AdminMfa.java#L17)
- [failed](../Backend/src/main/java/br/com/fooddelivery/identity/AdminMfa.java#L18)
- [accepted](../Backend/src/main/java/br/com/fooddelivery/identity/AdminMfa.java#L19)
- [enable](../Backend/src/main/java/br/com/fooddelivery/identity/AdminMfa.java#L20)
- [useRecovery](../Backend/src/main/java/br/com/fooddelivery/identity/AdminMfa.java#L21)

## br/com/fooddelivery/identity/AdminMfaRepository.java

[LIDO AdminMfaRepository.java:1](../Backend/src/main/java/br/com/fooddelivery/identity/AdminMfaRepository.java#L1)


## br/com/fooddelivery/identity/AdminMfaService.java

[LIDO AdminMfaService.java:1](../Backend/src/main/java/br/com/fooddelivery/identity/AdminMfaService.java#L1)

- [AdminMfaService](../Backend/src/main/java/br/com/fooddelivery/identity/AdminMfaService.java#L16)
- [admin](../Backend/src/main/java/br/com/fooddelivery/identity/AdminMfaService.java#L17)
- [status](../Backend/src/main/java/br/com/fooddelivery/identity/AdminMfaService.java#L18)
- [begin](../Backend/src/main/java/br/com/fooddelivery/identity/AdminMfaService.java#L19)
- [enable](../Backend/src/main/java/br/com/fooddelivery/identity/AdminMfaService.java#L20)
- [disable](../Backend/src/main/java/br/com/fooddelivery/identity/AdminMfaService.java#L21)
- [authenticate](../Backend/src/main/java/br/com/fooddelivery/identity/AdminMfaService.java#L22)
- [hashes](../Backend/src/main/java/br/com/fooddelivery/identity/AdminMfaService.java#L23)
- [accept](../Backend/src/main/java/br/com/fooddelivery/identity/AdminMfaService.java#L24)

## br/com/fooddelivery/identity/AuthController.java

[LIDO AuthController.java:1](../Backend/src/main/java/br/com/fooddelivery/identity/AuthController.java#L1)

- [AuthController](../Backend/src/main/java/br/com/fooddelivery/identity/AuthController.java#L26)
- [register](../Backend/src/main/java/br/com/fooddelivery/identity/AuthController.java#L34)
- [applyForOperator](../Backend/src/main/java/br/com/fooddelivery/identity/AuthController.java#L41)
- [login](../Backend/src/main/java/br/com/fooddelivery/identity/AuthController.java#L47)
- [logout](../Backend/src/main/java/br/com/fooddelivery/identity/AuthController.java#L52)
- [requestPasswordRecovery](../Backend/src/main/java/br/com/fooddelivery/identity/AuthController.java#L57)
- [resetPassword](../Backend/src/main/java/br/com/fooddelivery/identity/AuthController.java#L64)

## br/com/fooddelivery/identity/AuthService.java

[LIDO AuthService.java:1](../Backend/src/main/java/br/com/fooddelivery/identity/AuthService.java#L1)

- [AuthService](../Backend/src/main/java/br/com/fooddelivery/identity/AuthService.java#L22)
- [register](../Backend/src/main/java/br/com/fooddelivery/identity/AuthService.java#L28)
- [createAccount](../Backend/src/main/java/br/com/fooddelivery/identity/AuthService.java#L33)
- [login](../Backend/src/main/java/br/com/fooddelivery/identity/AuthService.java#L47)
- [login](../Backend/src/main/java/br/com/fooddelivery/identity/AuthService.java#L48)
- [issueToken](../Backend/src/main/java/br/com/fooddelivery/identity/AuthService.java#L56)
- [accountView](../Backend/src/main/java/br/com/fooddelivery/identity/AuthService.java#L75)

## br/com/fooddelivery/identity/AuthSessionCookie.java

[LIDO AuthSessionCookie.java:1](../Backend/src/main/java/br/com/fooddelivery/identity/AuthSessionCookie.java#L1)

- [AuthSessionCookie](../Backend/src/main/java/br/com/fooddelivery/identity/AuthSessionCookie.java#L19)
- [issue](../Backend/src/main/java/br/com/fooddelivery/identity/AuthSessionCookie.java#L23)
- [clear](../Backend/src/main/java/br/com/fooddelivery/identity/AuthSessionCookie.java#L33)
- [responseWithToken](../Backend/src/main/java/br/com/fooddelivery/identity/AuthSessionCookie.java#L43)

## br/com/fooddelivery/identity/Cnpj.java

[LIDO Cnpj.java:1](../Backend/src/main/java/br/com/fooddelivery/identity/Cnpj.java#L1)

- [Cnpj](../Backend/src/main/java/br/com/fooddelivery/identity/Cnpj.java#L4)
- [normalize](../Backend/src/main/java/br/com/fooddelivery/identity/Cnpj.java#L5)
- [isValid](../Backend/src/main/java/br/com/fooddelivery/identity/Cnpj.java#L6)
- [digit](../Backend/src/main/java/br/com/fooddelivery/identity/Cnpj.java#L12)

## br/com/fooddelivery/identity/Cpf.java

[LIDO Cpf.java:1](../Backend/src/main/java/br/com/fooddelivery/identity/Cpf.java#L1)

- [Cpf](../Backend/src/main/java/br/com/fooddelivery/identity/Cpf.java#L4)
- [isValid](../Backend/src/main/java/br/com/fooddelivery/identity/Cpf.java#L6)
- [checkDigit](../Backend/src/main/java/br/com/fooddelivery/identity/Cpf.java#L15)

## br/com/fooddelivery/identity/CustomerAddress.java

[LIDO CustomerAddress.java:1](../Backend/src/main/java/br/com/fooddelivery/identity/CustomerAddress.java#L1)

- [CustomerAddress](../Backend/src/main/java/br/com/fooddelivery/identity/CustomerAddress.java#L20)
- [CustomerAddress](../Backend/src/main/java/br/com/fooddelivery/identity/CustomerAddress.java#L21)
- [update](../Backend/src/main/java/br/com/fooddelivery/identity/CustomerAddress.java#L25)
- [getId](../Backend/src/main/java/br/com/fooddelivery/identity/CustomerAddress.java#L30)
- [getAccount](../Backend/src/main/java/br/com/fooddelivery/identity/CustomerAddress.java#L31)
- [getLabel](../Backend/src/main/java/br/com/fooddelivery/identity/CustomerAddress.java#L32)
- [getAddressLine](../Backend/src/main/java/br/com/fooddelivery/identity/CustomerAddress.java#L33)
- [getAddressComplement](../Backend/src/main/java/br/com/fooddelivery/identity/CustomerAddress.java#L34)
- [getNeighborhood](../Backend/src/main/java/br/com/fooddelivery/identity/CustomerAddress.java#L35)
- [getCity](../Backend/src/main/java/br/com/fooddelivery/identity/CustomerAddress.java#L36)
- [getState](../Backend/src/main/java/br/com/fooddelivery/identity/CustomerAddress.java#L37)
- [getPostalCode](../Backend/src/main/java/br/com/fooddelivery/identity/CustomerAddress.java#L38)
- [isDefaultAddress](../Backend/src/main/java/br/com/fooddelivery/identity/CustomerAddress.java#L39)
- [setDefaultAddress](../Backend/src/main/java/br/com/fooddelivery/identity/CustomerAddress.java#L40)

## br/com/fooddelivery/identity/CustomerAddressController.java

[LIDO CustomerAddressController.java:1](../Backend/src/main/java/br/com/fooddelivery/identity/CustomerAddressController.java#L1)

- [CustomerAddressController](../Backend/src/main/java/br/com/fooddelivery/identity/CustomerAddressController.java#L22)
- [list](../Backend/src/main/java/br/com/fooddelivery/identity/CustomerAddressController.java#L26)
- [create](../Backend/src/main/java/br/com/fooddelivery/identity/CustomerAddressController.java#L32)
- [update](../Backend/src/main/java/br/com/fooddelivery/identity/CustomerAddressController.java#L45)
- [makeDefault](../Backend/src/main/java/br/com/fooddelivery/identity/CustomerAddressController.java#L57)
- [delete](../Backend/src/main/java/br/com/fooddelivery/identity/CustomerAddressController.java#L66)
- [setDefault](../Backend/src/main/java/br/com/fooddelivery/identity/CustomerAddressController.java#L80)
- [updateProfileAddress](../Backend/src/main/java/br/com/fooddelivery/identity/CustomerAddressController.java#L83)
- [clean](../Backend/src/main/java/br/com/fooddelivery/identity/CustomerAddressController.java#L88)
- [label](../Backend/src/main/java/br/com/fooddelivery/identity/CustomerAddressController.java#L89)
- [normalizeCep](../Backend/src/main/java/br/com/fooddelivery/identity/CustomerAddressController.java#L90)
- [subject](../Backend/src/main/java/br/com/fooddelivery/identity/CustomerAddressController.java#L91)
- [from](../Backend/src/main/java/br/com/fooddelivery/identity/CustomerAddressController.java#L99)

## br/com/fooddelivery/identity/CustomerAddressRepository.java

[LIDO CustomerAddressRepository.java:1](../Backend/src/main/java/br/com/fooddelivery/identity/CustomerAddressRepository.java#L1)

- [findByAccountIdOrderByDefaultAddressDescIdAsc](../Backend/src/main/java/br/com/fooddelivery/identity/CustomerAddressRepository.java#L9)
- [findByIdAndAccountId](../Backend/src/main/java/br/com/fooddelivery/identity/CustomerAddressRepository.java#L10)
- [existsByAccountId](../Backend/src/main/java/br/com/fooddelivery/identity/CustomerAddressRepository.java#L11)

## br/com/fooddelivery/identity/PasswordRecoveryService.java

[LIDO PasswordRecoveryService.java:1](../Backend/src/main/java/br/com/fooddelivery/identity/PasswordRecoveryService.java#L1)

- [PasswordRecoveryService](../Backend/src/main/java/br/com/fooddelivery/identity/PasswordRecoveryService.java#L18)
- [requestPasswordReset](../Backend/src/main/java/br/com/fooddelivery/identity/PasswordRecoveryService.java#L23)
- [resetPassword](../Backend/src/main/java/br/com/fooddelivery/identity/PasswordRecoveryService.java#L29)
- [requestPhoneVerification](../Backend/src/main/java/br/com/fooddelivery/identity/PasswordRecoveryService.java#L43)
- [invalidatePhoneCodes](../Backend/src/main/java/br/com/fooddelivery/identity/PasswordRecoveryService.java#L49)
- [verifyPhone](../Backend/src/main/java/br/com/fooddelivery/identity/PasswordRecoveryService.java#L56)
- [requestPayoutVerification](../Backend/src/main/java/br/com/fooddelivery/identity/PasswordRecoveryService.java#L64)
- [verifyPayout](../Backend/src/main/java/br/com/fooddelivery/identity/PasswordRecoveryService.java#L73)
- [issue](../Backend/src/main/java/br/com/fooddelivery/identity/PasswordRecoveryService.java#L80)
- [latest](../Backend/src/main/java/br/com/fooddelivery/identity/PasswordRecoveryService.java#L99)
- [normalize](../Backend/src/main/java/br/com/fooddelivery/identity/PasswordRecoveryService.java#L103)

## br/com/fooddelivery/identity/ProfileController.java

[LIDO ProfileController.java:1](../Backend/src/main/java/br/com/fooddelivery/identity/ProfileController.java#L1)

- [ProfileController](../Backend/src/main/java/br/com/fooddelivery/identity/ProfileController.java#L17)
- [me](../Backend/src/main/java/br/com/fooddelivery/identity/ProfileController.java#L18)
- [update](../Backend/src/main/java/br/com/fooddelivery/identity/ProfileController.java#L19)
- [applyForOperator](../Backend/src/main/java/br/com/fooddelivery/identity/ProfileController.java#L20)
- [changePassword](../Backend/src/main/java/br/com/fooddelivery/identity/ProfileController.java#L21)
- [requestPhoneVerification](../Backend/src/main/java/br/com/fooddelivery/identity/ProfileController.java#L22)
- [confirmPhone](../Backend/src/main/java/br/com/fooddelivery/identity/ProfileController.java#L23)
- [clean](../Backend/src/main/java/br/com/fooddelivery/identity/ProfileController.java#L24)
- [subject](../Backend/src/main/java/br/com/fooddelivery/identity/ProfileController.java#L25)
- [OperatorApplication](../Backend/src/main/java/br/com/fooddelivery/identity/ProfileController.java#L37)

## br/com/fooddelivery/identity/RecoveryCode.java

[LIDO RecoveryCode.java:1](../Backend/src/main/java/br/com/fooddelivery/identity/RecoveryCode.java#L1)

- [RecoveryCode](../Backend/src/main/java/br/com/fooddelivery/identity/RecoveryCode.java#L23)
- [RecoveryCode](../Backend/src/main/java/br/com/fooddelivery/identity/RecoveryCode.java#L24)
- [getId](../Backend/src/main/java/br/com/fooddelivery/identity/RecoveryCode.java#L28)
- [getAccount](../Backend/src/main/java/br/com/fooddelivery/identity/RecoveryCode.java#L29)
- [getPurpose](../Backend/src/main/java/br/com/fooddelivery/identity/RecoveryCode.java#L30)
- [getChannel](../Backend/src/main/java/br/com/fooddelivery/identity/RecoveryCode.java#L31)
- [getCodeHash](../Backend/src/main/java/br/com/fooddelivery/identity/RecoveryCode.java#L32)
- [getExpiresAt](../Backend/src/main/java/br/com/fooddelivery/identity/RecoveryCode.java#L33)
- [getNextAllowedAt](../Backend/src/main/java/br/com/fooddelivery/identity/RecoveryCode.java#L34)
- [getConsumedAt](../Backend/src/main/java/br/com/fooddelivery/identity/RecoveryCode.java#L35)
- [getAttempts](../Backend/src/main/java/br/com/fooddelivery/identity/RecoveryCode.java#L36)
- [isReadyAt](../Backend/src/main/java/br/com/fooddelivery/identity/RecoveryCode.java#L37)
- [recordFailedAttempt](../Backend/src/main/java/br/com/fooddelivery/identity/RecoveryCode.java#L38)
- [consume](../Backend/src/main/java/br/com/fooddelivery/identity/RecoveryCode.java#L39)

## br/com/fooddelivery/identity/RecoveryCodeRepository.java

[LIDO RecoveryCodeRepository.java:1](../Backend/src/main/java/br/com/fooddelivery/identity/RecoveryCodeRepository.java#L1)

- [findLatest](../Backend/src/main/java/br/com/fooddelivery/identity/RecoveryCodeRepository.java#L10)
- [deleteForPurpose](../Backend/src/main/java/br/com/fooddelivery/identity/RecoveryCodeRepository.java#L12)

## br/com/fooddelivery/identity/RecoveryMessageSender.java

[LIDO RecoveryMessageSender.java:1](../Backend/src/main/java/br/com/fooddelivery/identity/RecoveryMessageSender.java#L1)

- [setting](../Backend/src/main/java/br/com/fooddelivery/identity/RecoveryMessageSender.java#L30)
- [RecoveryMessageSender](../Backend/src/main/java/br/com/fooddelivery/identity/RecoveryMessageSender.java#L32)
- [sendEmail](../Backend/src/main/java/br/com/fooddelivery/identity/RecoveryMessageSender.java#L49)
- [sendWhatsApp](../Backend/src/main/java/br/com/fooddelivery/identity/RecoveryMessageSender.java#L62)

## br/com/fooddelivery/identity/Totp.java

[LIDO Totp.java:1](../Backend/src/main/java/br/com/fooddelivery/identity/Totp.java#L1)

- [Totp](../Backend/src/main/java/br/com/fooddelivery/identity/Totp.java#L9)
- [secret](../Backend/src/main/java/br/com/fooddelivery/identity/Totp.java#L10)
- [code](../Backend/src/main/java/br/com/fooddelivery/identity/Totp.java#L11)
- [matchingCounter](../Backend/src/main/java/br/com/fooddelivery/identity/Totp.java#L14)

## br/com/fooddelivery/location/DemoGeocodingController.java

[LIDO DemoGeocodingController.java:1](../Backend/src/main/java/br/com/fooddelivery/location/DemoGeocodingController.java#L1)

- [city](../Backend/src/main/java/br/com/fooddelivery/location/DemoGeocodingController.java#L9)
- [search](../Backend/src/main/java/br/com/fooddelivery/location/DemoGeocodingController.java#L15)
- [reverse](../Backend/src/main/java/br/com/fooddelivery/location/DemoGeocodingController.java#L21)

## br/com/fooddelivery/location/GeocodingController.java

[LIDO GeocodingController.java:1](../Backend/src/main/java/br/com/fooddelivery/location/GeocodingController.java#L1)

- [GeocodingController](../Backend/src/main/java/br/com/fooddelivery/location/GeocodingController.java#L28)
- [search](../Backend/src/main/java/br/com/fooddelivery/location/GeocodingController.java#L40)
- [reverse](../Backend/src/main/java/br/com/fooddelivery/location/GeocodingController.java#L57)
- [lookup](../Backend/src/main/java/br/com/fooddelivery/location/GeocodingController.java#L74)

## br/com/fooddelivery/media/LimitedImageSubscriber.java

[LIDO LimitedImageSubscriber.java:1](../Backend/src/main/java/br/com/fooddelivery/media/LimitedImageSubscriber.java#L1)

- [getBody](../Backend/src/main/java/br/com/fooddelivery/media/LimitedImageSubscriber.java#L18)
- [onSubscribe](../Backend/src/main/java/br/com/fooddelivery/media/LimitedImageSubscriber.java#L19)
- [onNext](../Backend/src/main/java/br/com/fooddelivery/media/LimitedImageSubscriber.java#L23)
- [onError](../Backend/src/main/java/br/com/fooddelivery/media/LimitedImageSubscriber.java#L36)
- [onComplete](../Backend/src/main/java/br/com/fooddelivery/media/LimitedImageSubscriber.java#L37)

## br/com/fooddelivery/media/LocalStoreImageStorage.java

[LIDO LocalStoreImageStorage.java:1](../Backend/src/main/java/br/com/fooddelivery/media/LocalStoreImageStorage.java#L1)

- [LocalStoreImageStorage](../Backend/src/main/java/br/com/fooddelivery/media/LocalStoreImageStorage.java#L9)
- [path](../Backend/src/main/java/br/com/fooddelivery/media/LocalStoreImageStorage.java#L10)
- [put](../Backend/src/main/java/br/com/fooddelivery/media/LocalStoreImageStorage.java#L11)
- [read](../Backend/src/main/java/br/com/fooddelivery/media/LocalStoreImageStorage.java#L16)
- [delete](../Backend/src/main/java/br/com/fooddelivery/media/LocalStoreImageStorage.java#L25)

## br/com/fooddelivery/media/StoreImageStorage.java

[LIDO StoreImageStorage.java:1](../Backend/src/main/java/br/com/fooddelivery/media/StoreImageStorage.java#L1)

- [put](../Backend/src/main/java/br/com/fooddelivery/media/StoreImageStorage.java#L9)
- [read](../Backend/src/main/java/br/com/fooddelivery/media/StoreImageStorage.java#L10)
- [delete](../Backend/src/main/java/br/com/fooddelivery/media/StoreImageStorage.java#L11)
- [validateName](../Backend/src/main/java/br/com/fooddelivery/media/StoreImageStorage.java#L12)

## br/com/fooddelivery/media/StoreImageStorageConfiguration.java

[LIDO StoreImageStorageConfiguration.java:1](../Backend/src/main/java/br/com/fooddelivery/media/StoreImageStorageConfiguration.java#L1)

- [storeImageStorage](../Backend/src/main/java/br/com/fooddelivery/media/StoreImageStorageConfiguration.java#L8)

## br/com/fooddelivery/media/SupabaseStoreImageStorage.java

[LIDO SupabaseStoreImageStorage.java:1](../Backend/src/main/java/br/com/fooddelivery/media/SupabaseStoreImageStorage.java#L1)

- [SupabaseStoreImageStorage](../Backend/src/main/java/br/com/fooddelivery/media/SupabaseStoreImageStorage.java#L14)
- [SupabaseStoreImageStorage](../Backend/src/main/java/br/com/fooddelivery/media/SupabaseStoreImageStorage.java#L18)
- [request](../Backend/src/main/java/br/com/fooddelivery/media/SupabaseStoreImageStorage.java#L28)
- [send](../Backend/src/main/java/br/com/fooddelivery/media/SupabaseStoreImageStorage.java#L36)
- [put](../Backend/src/main/java/br/com/fooddelivery/media/SupabaseStoreImageStorage.java#L50)
- [read](../Backend/src/main/java/br/com/fooddelivery/media/SupabaseStoreImageStorage.java#L56)
- [delete](../Backend/src/main/java/br/com/fooddelivery/media/SupabaseStoreImageStorage.java#L64)

## br/com/fooddelivery/notifications/AccountNotification.java

[LIDO AccountNotification.java:1](../Backend/src/main/java/br/com/fooddelivery/notifications/AccountNotification.java#L1)

- [AccountNotification](../Backend/src/main/java/br/com/fooddelivery/notifications/AccountNotification.java#L43)
- [AccountNotification](../Backend/src/main/java/br/com/fooddelivery/notifications/AccountNotification.java#L45)
- [AccountNotification](../Backend/src/main/java/br/com/fooddelivery/notifications/AccountNotification.java#L52)
- [getId](../Backend/src/main/java/br/com/fooddelivery/notifications/AccountNotification.java#L59)
- [getTitle](../Backend/src/main/java/br/com/fooddelivery/notifications/AccountNotification.java#L60)
- [getMessage](../Backend/src/main/java/br/com/fooddelivery/notifications/AccountNotification.java#L61)
- [getKind](../Backend/src/main/java/br/com/fooddelivery/notifications/AccountNotification.java#L62)
- [getCreatedAt](../Backend/src/main/java/br/com/fooddelivery/notifications/AccountNotification.java#L63)
- [getReadAt](../Backend/src/main/java/br/com/fooddelivery/notifications/AccountNotification.java#L64)
- [getTargetType](../Backend/src/main/java/br/com/fooddelivery/notifications/AccountNotification.java#L65)
- [getTargetId](../Backend/src/main/java/br/com/fooddelivery/notifications/AccountNotification.java#L66)
- [markRead](../Backend/src/main/java/br/com/fooddelivery/notifications/AccountNotification.java#L67)

## br/com/fooddelivery/notifications/NotificationController.java

[LIDO NotificationController.java:1](../Backend/src/main/java/br/com/fooddelivery/notifications/NotificationController.java#L1)

- [NotificationController](../Backend/src/main/java/br/com/fooddelivery/notifications/NotificationController.java#L15)
- [list](../Backend/src/main/java/br/com/fooddelivery/notifications/NotificationController.java#L17)
- [read](../Backend/src/main/java/br/com/fooddelivery/notifications/NotificationController.java#L20)
- [clear](../Backend/src/main/java/br/com/fooddelivery/notifications/NotificationController.java#L25)
- [subject](../Backend/src/main/java/br/com/fooddelivery/notifications/NotificationController.java#L29)

## br/com/fooddelivery/notifications/NotificationRepository.java

[LIDO NotificationRepository.java:1](../Backend/src/main/java/br/com/fooddelivery/notifications/NotificationRepository.java#L1)

- [findTop100ByAccountIdOrderByCreatedAtDesc](../Backend/src/main/java/br/com/fooddelivery/notifications/NotificationRepository.java#L9)
- [findByIdAndAccountId](../Backend/src/main/java/br/com/fooddelivery/notifications/NotificationRepository.java#L10)
- [deleteByAccountId](../Backend/src/main/java/br/com/fooddelivery/notifications/NotificationRepository.java#L11)
- [existsByAccountIdAndTitleAndReadAtIsNull](../Backend/src/main/java/br/com/fooddelivery/notifications/NotificationRepository.java#L12)

## br/com/fooddelivery/notifications/NotificationService.java

[LIDO NotificationService.java:1](../Backend/src/main/java/br/com/fooddelivery/notifications/NotificationService.java#L1)

- [NotificationService](../Backend/src/main/java/br/com/fooddelivery/notifications/NotificationService.java#L15)
- [send](../Backend/src/main/java/br/com/fooddelivery/notifications/NotificationService.java#L20)
- [sendLinked](../Backend/src/main/java/br/com/fooddelivery/notifications/NotificationService.java#L25)
- [sendUnreadOnce](../Backend/src/main/java/br/com/fooddelivery/notifications/NotificationService.java#L32)
- [sendUnreadOnceLinked](../Backend/src/main/java/br/com/fooddelivery/notifications/NotificationService.java#L38)
- [list](../Backend/src/main/java/br/com/fooddelivery/notifications/NotificationService.java#L45)
- [markRead](../Backend/src/main/java/br/com/fooddelivery/notifications/NotificationService.java#L50)
- [clear](../Backend/src/main/java/br/com/fooddelivery/notifications/NotificationService.java#L58)
- [account](../Backend/src/main/java/br/com/fooddelivery/notifications/NotificationService.java#L63)

## br/com/fooddelivery/notifications/NotificationTarget.java

[LIDO NotificationTarget.java:1](../Backend/src/main/java/br/com/fooddelivery/notifications/NotificationTarget.java#L1)


## br/com/fooddelivery/orders/FulfillmentType.java

[LIDO FulfillmentType.java:1](../Backend/src/main/java/br/com/fooddelivery/orders/FulfillmentType.java#L1)


## br/com/fooddelivery/orders/Order.java

[LIDO Order.java:1](../Backend/src/main/java/br/com/fooddelivery/orders/Order.java#L1)

- [Order](../Backend/src/main/java/br/com/fooddelivery/orders/Order.java#L29)
- [Order](../Backend/src/main/java/br/com/fooddelivery/orders/Order.java#L30)
- [normalizeNote](../Backend/src/main/java/br/com/fooddelivery/orders/Order.java#L31)
- [addLine](../Backend/src/main/java/br/com/fooddelivery/orders/Order.java#L32)
- [getId](../Backend/src/main/java/br/com/fooddelivery/orders/Order.java#L33)
- [getCustomer](../Backend/src/main/java/br/com/fooddelivery/orders/Order.java#L33)
- [getStore](../Backend/src/main/java/br/com/fooddelivery/orders/Order.java#L33)
- [getStatus](../Backend/src/main/java/br/com/fooddelivery/orders/Order.java#L33)
- [getFulfillmentType](../Backend/src/main/java/br/com/fooddelivery/orders/Order.java#L34)
- [getDeliveryAddress](../Backend/src/main/java/br/com/fooddelivery/orders/Order.java#L34)
- [getTotalCents](../Backend/src/main/java/br/com/fooddelivery/orders/Order.java#L34)
- [getSubtotalCents](../Backend/src/main/java/br/com/fooddelivery/orders/Order.java#L35)
- [getDeliveryFeeCents](../Backend/src/main/java/br/com/fooddelivery/orders/Order.java#L35)
- [getCurrency](../Backend/src/main/java/br/com/fooddelivery/orders/Order.java#L36)
- [getCreatedAt](../Backend/src/main/java/br/com/fooddelivery/orders/Order.java#L36)
- [getLines](../Backend/src/main/java/br/com/fooddelivery/orders/Order.java#L36)
- [getCustomerNote](../Backend/src/main/java/br/com/fooddelivery/orders/Order.java#L37)
- [getCancellationRequestedAt](../Backend/src/main/java/br/com/fooddelivery/orders/Order.java#L37)
- [getCancellationRequestStatus](../Backend/src/main/java/br/com/fooddelivery/orders/Order.java#L37)
- [getCancellationRequestNote](../Backend/src/main/java/br/com/fooddelivery/orders/Order.java#L37)
- [requestCancellation](../Backend/src/main/java/br/com/fooddelivery/orders/Order.java#L38)
- [decideCancellation](../Backend/src/main/java/br/com/fooddelivery/orders/Order.java#L39)
- [paid](../Backend/src/main/java/br/com/fooddelivery/orders/Order.java#L40)
- [cancelUnpaid](../Backend/src/main/java/br/com/fooddelivery/orders/Order.java#L41)
- [transition](../Backend/src/main/java/br/com/fooddelivery/orders/Order.java#L42)
- [OrderLine](../Backend/src/main/java/br/com/fooddelivery/orders/Order.java#L46)
- [OrderLine](../Backend/src/main/java/br/com/fooddelivery/orders/Order.java#L46)
- [getItemId](../Backend/src/main/java/br/com/fooddelivery/orders/Order.java#L47)
- [getName](../Backend/src/main/java/br/com/fooddelivery/orders/Order.java#L47)
- [getQuantity](../Backend/src/main/java/br/com/fooddelivery/orders/Order.java#L47)
- [getUnitPriceCents](../Backend/src/main/java/br/com/fooddelivery/orders/Order.java#L47)

## br/com/fooddelivery/orders/OrderController.java

[LIDO OrderController.java:1](../Backend/src/main/java/br/com/fooddelivery/orders/OrderController.java#L1)

- [OrderController](../Backend/src/main/java/br/com/fooddelivery/orders/OrderController.java#L38)
- [create](../Backend/src/main/java/br/com/fooddelivery/orders/OrderController.java#L45)
- [mine](../Backend/src/main/java/br/com/fooddelivery/orders/OrderController.java#L57)
- [merchantOrders](../Backend/src/main/java/br/com/fooddelivery/orders/OrderController.java#L67)
- [cancelUnpaid](../Backend/src/main/java/br/com/fooddelivery/orders/OrderController.java#L76)
- [requestCancellation](../Backend/src/main/java/br/com/fooddelivery/orders/OrderController.java#L84)
- [decideCancellation](../Backend/src/main/java/br/com/fooddelivery/orders/OrderController.java#L92)
- [status](../Backend/src/main/java/br/com/fooddelivery/orders/OrderController.java#L100)
- [view](../Backend/src/main/java/br/com/fooddelivery/orders/OrderController.java#L108)
- [subject](../Backend/src/main/java/br/com/fooddelivery/orders/OrderController.java#L123)

## br/com/fooddelivery/orders/OrderRepository.java

[LIDO OrderRepository.java:1](../Backend/src/main/java/br/com/fooddelivery/orders/OrderRepository.java#L1)

- [findByCustomerIdOrderByCreatedAtDesc](../Backend/src/main/java/br/com/fooddelivery/orders/OrderRepository.java#L6)
- [findByStoreOwnerIdOrderByCreatedAtDesc](../Backend/src/main/java/br/com/fooddelivery/orders/OrderRepository.java#L6)
- [findByStatusAndCreatedAtBefore](../Backend/src/main/java/br/com/fooddelivery/orders/OrderRepository.java#L6)
- [findByIdForUpdate](../Backend/src/main/java/br/com/fooddelivery/orders/OrderRepository.java#L7)
- [completedByCategorySince](../Backend/src/main/java/br/com/fooddelivery/orders/OrderRepository.java#L10)

## br/com/fooddelivery/orders/OrderService.java

[LIDO OrderService.java:1](../Backend/src/main/java/br/com/fooddelivery/orders/OrderService.java#L1)

- [OrderService](../Backend/src/main/java/br/com/fooddelivery/orders/OrderService.java#L18)
- [create](../Backend/src/main/java/br/com/fooddelivery/orders/OrderService.java#L19)
- [customerOrders](../Backend/src/main/java/br/com/fooddelivery/orders/OrderService.java#L33)
- [merchantTransition](../Backend/src/main/java/br/com/fooddelivery/orders/OrderService.java#L34)
- [cancelUnpaidByCustomer](../Backend/src/main/java/br/com/fooddelivery/orders/OrderService.java#L50)
- [requestCustomerCancellation](../Backend/src/main/java/br/com/fooddelivery/orders/OrderService.java#L63)
- [decideCustomerCancellation](../Backend/src/main/java/br/com/fooddelivery/orders/OrderService.java#L75)
- [cancelDelivery](../Backend/src/main/java/br/com/fooddelivery/orders/OrderService.java#L89)

## br/com/fooddelivery/orders/OrderStatus.java

[LIDO OrderStatus.java:1](../Backend/src/main/java/br/com/fooddelivery/orders/OrderStatus.java#L1)

- [descriptionPtBr](../Backend/src/main/java/br/com/fooddelivery/orders/OrderStatus.java#L4)

## br/com/fooddelivery/payments/DevelopmentPaymentController.java

[LIDO DevelopmentPaymentController.java:1](../Backend/src/main/java/br/com/fooddelivery/payments/DevelopmentPaymentController.java#L1)

- [DevelopmentPaymentController](../Backend/src/main/java/br/com/fooddelivery/payments/DevelopmentPaymentController.java#L13)
- [get](../Backend/src/main/java/br/com/fooddelivery/payments/DevelopmentPaymentController.java#L14)
- [approve](../Backend/src/main/java/br/com/fooddelivery/payments/DevelopmentPaymentController.java#L15)

## br/com/fooddelivery/payments/MarketplaceAccountService.java

[LIDO MarketplaceAccountService.java:1](../Backend/src/main/java/br/com/fooddelivery/payments/MarketplaceAccountService.java#L1)

- [MarketplaceAccountService](../Backend/src/main/java/br/com/fooddelivery/payments/MarketplaceAccountService.java#L31)
- [authorizationUrl](../Backend/src/main/java/br/com/fooddelivery/payments/MarketplaceAccountService.java#L40)
- [completeAuthorization](../Backend/src/main/java/br/com/fooddelivery/payments/MarketplaceAccountService.java#L56)
- [accessTokenForStore](../Backend/src/main/java/br/com/fooddelivery/payments/MarketplaceAccountService.java#L71)
- [status](../Backend/src/main/java/br/com/fooddelivery/payments/MarketplaceAccountService.java#L83)
- [post](../Backend/src/main/java/br/com/fooddelivery/payments/MarketplaceAccountService.java#L92)
- [requireOAuth](../Backend/src/main/java/br/com/fooddelivery/payments/MarketplaceAccountService.java#L100)
- [randomToken](../Backend/src/main/java/br/com/fooddelivery/payments/MarketplaceAccountService.java#L101)
- [sha256](../Backend/src/main/java/br/com/fooddelivery/payments/MarketplaceAccountService.java#L102)
- [sha256Hex](../Backend/src/main/java/br/com/fooddelivery/payments/MarketplaceAccountService.java#L103)
- [text](../Backend/src/main/java/br/com/fooddelivery/payments/MarketplaceAccountService.java#L104)
- [number](../Backend/src/main/java/br/com/fooddelivery/payments/MarketplaceAccountService.java#L105)

## br/com/fooddelivery/payments/MarketplaceTokenCipher.java

[LIDO MarketplaceTokenCipher.java:1](../Backend/src/main/java/br/com/fooddelivery/payments/MarketplaceTokenCipher.java#L1)

- [MarketplaceTokenCipher](../Backend/src/main/java/br/com/fooddelivery/payments/MarketplaceTokenCipher.java#L16)
- [encrypt](../Backend/src/main/java/br/com/fooddelivery/payments/MarketplaceTokenCipher.java#L18)
- [decrypt](../Backend/src/main/java/br/com/fooddelivery/payments/MarketplaceTokenCipher.java#L29)
- [key](../Backend/src/main/java/br/com/fooddelivery/payments/MarketplaceTokenCipher.java#L38)

## br/com/fooddelivery/payments/MarketplaceTokenRefreshService.java

[LIDO MarketplaceTokenRefreshService.java:1](../Backend/src/main/java/br/com/fooddelivery/payments/MarketplaceTokenRefreshService.java#L1)

- [MarketplaceTokenRefreshService](../Backend/src/main/java/br/com/fooddelivery/payments/MarketplaceTokenRefreshService.java#L23)
- [refreshIfNeeded](../Backend/src/main/java/br/com/fooddelivery/payments/MarketplaceTokenRefreshService.java#L31)
- [text](../Backend/src/main/java/br/com/fooddelivery/payments/MarketplaceTokenRefreshService.java#L62)
- [number](../Backend/src/main/java/br/com/fooddelivery/payments/MarketplaceTokenRefreshService.java#L70)

## br/com/fooddelivery/payments/MercadoPagoAccountController.java

[LIDO MercadoPagoAccountController.java:1](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoAccountController.java#L1)

- [MercadoPagoAccountController](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoAccountController.java#L16)
- [connect](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoAccountController.java#L18)
- [status](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoAccountController.java#L24)
- [callback](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoAccountController.java#L28)
- [subject](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoAccountController.java#L41)

## br/com/fooddelivery/payments/MercadoPagoCheckoutService.java

[LIDO MercadoPagoCheckoutService.java:1](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoCheckoutService.java#L1)

- [MercadoPagoCheckoutService](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoCheckoutService.java#L33)
- [create](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoCheckoutService.java#L35)
- [returnUrl](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoCheckoutService.java#L91)
- [syncFromProvider](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoCheckoutService.java#L94)
- [item](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoCheckoutService.java#L115)

## br/com/fooddelivery/payments/MercadoPagoConfiguration.java

[LIDO MercadoPagoConfiguration.java:1](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoConfiguration.java#L1)

- [mercadoPagoRestClient](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoConfiguration.java#L14)

## br/com/fooddelivery/payments/MercadoPagoProperties.java

[LIDO MercadoPagoProperties.java:1](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoProperties.java#L1)

- [setPrivateSettings](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoProperties.java#L6)
- [getWebhookToleranceSeconds](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoProperties.java#L17)
- [setWebhookToleranceSeconds](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoProperties.java#L18)
- [MercadoPagoProperties](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoProperties.java#L23)
- [MercadoPagoProperties](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoProperties.java#L24)
- [clientId](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoProperties.java#L25)
- [getClientId](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoProperties.java#L26)
- [setClientId](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoProperties.java#L27)
- [clientSecret](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoProperties.java#L28)
- [getClientSecret](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoProperties.java#L29)
- [setClientSecret](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoProperties.java#L30)
- [redirectUri](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoProperties.java#L31)
- [getRedirectUri](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoProperties.java#L32)
- [setRedirectUri](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoProperties.java#L33)
- [frontendUrl](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoProperties.java#L34)
- [getFrontendUrl](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoProperties.java#L35)
- [setFrontendUrl](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoProperties.java#L36)
- [tokenEncryptionKey](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoProperties.java#L37)
- [getTokenEncryptionKey](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoProperties.java#L38)
- [setTokenEncryptionKey](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoProperties.java#L39)
- [webhookSecret](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoProperties.java#L40)
- [getWebhookSecret](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoProperties.java#L41)
- [setWebhookSecret](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoProperties.java#L42)
- [notificationBaseUrl](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoProperties.java#L43)
- [getNotificationBaseUrl](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoProperties.java#L44)
- [setNotificationBaseUrl](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoProperties.java#L45)
- [sandbox](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoProperties.java#L46)
- [getSandbox](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoProperties.java#L47)
- [setSandbox](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoProperties.java#L48)
- [testWebhookSignature](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoProperties.java#L49)
- [getTestWebhookSignature](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoProperties.java#L50)
- [setTestWebhookSignature](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoProperties.java#L51)
- [currency](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoProperties.java#L52)
- [getCurrency](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoProperties.java#L53)
- [setCurrency](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoProperties.java#L54)
- [oauthConfigured](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoProperties.java#L55)
- [checkoutConfigured](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoProperties.java#L56)
- [webhookConfigured](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoProperties.java#L57)
- [hasNotificationUrl](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoProperties.java#L58)
- [present](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoProperties.java#L59)

## br/com/fooddelivery/payments/MercadoPagoRefundService.java

[LIDO MercadoPagoRefundService.java:1](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoRefundService.java#L1)

- [MercadoPagoRefundService](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoRefundService.java#L30)
- [createHttpClient](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoRefundService.java#L37)
- [attempt](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoRefundService.java#L44)
- [providerConfirmedRefund](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoRefundService.java#L97)
- [ambiguousFailure](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoRefundService.java#L107)
- [notifyRefundComplete](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoRefundService.java#L115)
- [paymentCustomer](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoRefundService.java#L120)

## br/com/fooddelivery/payments/MercadoPagoWebhookController.java

[LIDO MercadoPagoWebhookController.java:1](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoWebhookController.java#L1)

- [rejected](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoWebhookController.java#L23)
- [MercadoPagoWebhookController](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoWebhookController.java#L34)
- [receive](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoWebhookController.java#L36)
- [freshTimestamp](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoWebhookController.java#L61)
- [validSignature](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoWebhookController.java#L72)

## br/com/fooddelivery/payments/Payment.java

[LIDO Payment.java:1](../Backend/src/main/java/br/com/fooddelivery/payments/Payment.java#L1)

- [Payment](../Backend/src/main/java/br/com/fooddelivery/payments/Payment.java#L26)
- [Payment](../Backend/src/main/java/br/com/fooddelivery/payments/Payment.java#L27)
- [Payment](../Backend/src/main/java/br/com/fooddelivery/payments/Payment.java#L28)
- [getId](../Backend/src/main/java/br/com/fooddelivery/payments/Payment.java#L29)
- [getAmountCents](../Backend/src/main/java/br/com/fooddelivery/payments/Payment.java#L29)
- [getStatus](../Backend/src/main/java/br/com/fooddelivery/payments/Payment.java#L29)
- [getOrder](../Backend/src/main/java/br/com/fooddelivery/payments/Payment.java#L29)
- [getReservation](../Backend/src/main/java/br/com/fooddelivery/payments/Payment.java#L29)
- [getProviderPreferenceId](../Backend/src/main/java/br/com/fooddelivery/payments/Payment.java#L30)
- [getCheckoutUrl](../Backend/src/main/java/br/com/fooddelivery/payments/Payment.java#L30)
- [getProviderReference](../Backend/src/main/java/br/com/fooddelivery/payments/Payment.java#L31)
- [getRefundProviderReference](../Backend/src/main/java/br/com/fooddelivery/payments/Payment.java#L31)
- [getRefundAttempts](../Backend/src/main/java/br/com/fooddelivery/payments/Payment.java#L32)
- [getLastRefundAttemptAt](../Backend/src/main/java/br/com/fooddelivery/payments/Payment.java#L32)
- [getRefundLastError](../Backend/src/main/java/br/com/fooddelivery/payments/Payment.java#L32)
- [checkoutCreated](../Backend/src/main/java/br/com/fooddelivery/payments/Payment.java#L33)
- [confirm](../Backend/src/main/java/br/com/fooddelivery/payments/Payment.java#L34)
- [fail](../Backend/src/main/java/br/com/fooddelivery/payments/Payment.java#L35)
- [cancelPendingCheckout](../Backend/src/main/java/br/com/fooddelivery/payments/Payment.java#L36)
- [requestFullRefund](../Backend/src/main/java/br/com/fooddelivery/payments/Payment.java#L37)
- [getRefundIdempotencyKey](../Backend/src/main/java/br/com/fooddelivery/payments/Payment.java#L42)
- [beginRefundAttempt](../Backend/src/main/java/br/com/fooddelivery/payments/Payment.java#L43)
- [refundAccepted](../Backend/src/main/java/br/com/fooddelivery/payments/Payment.java#L47)
- [refundSucceeded](../Backend/src/main/java/br/com/fooddelivery/payments/Payment.java#L48)
- [refundNeedsReview](../Backend/src/main/java/br/com/fooddelivery/payments/Payment.java#L49)
- [refundAttemptFailed](../Backend/src/main/java/br/com/fooddelivery/payments/Payment.java#L50)

## br/com/fooddelivery/payments/PaymentController.java

[LIDO PaymentController.java:1](../Backend/src/main/java/br/com/fooddelivery/payments/PaymentController.java#L1)

- [PaymentController](../Backend/src/main/java/br/com/fooddelivery/payments/PaymentController.java#L15)
- [createCheckout](../Backend/src/main/java/br/com/fooddelivery/payments/PaymentController.java#L17)
- [get](../Backend/src/main/java/br/com/fooddelivery/payments/PaymentController.java#L22)
- [sync](../Backend/src/main/java/br/com/fooddelivery/payments/PaymentController.java#L31)
- [subject](../Backend/src/main/java/br/com/fooddelivery/payments/PaymentController.java#L34)

## br/com/fooddelivery/payments/PaymentReconciliation.java

[LIDO PaymentReconciliation.java:1](../Backend/src/main/java/br/com/fooddelivery/payments/PaymentReconciliation.java#L1)

- [PaymentReconciliation](../Backend/src/main/java/br/com/fooddelivery/payments/PaymentReconciliation.java#L14)
- [PaymentReconciliation](../Backend/src/main/java/br/com/fooddelivery/payments/PaymentReconciliation.java#L15)
- [getId](../Backend/src/main/java/br/com/fooddelivery/payments/PaymentReconciliation.java#L16)
- [getPaymentId](../Backend/src/main/java/br/com/fooddelivery/payments/PaymentReconciliation.java#L16)
- [getResult](../Backend/src/main/java/br/com/fooddelivery/payments/PaymentReconciliation.java#L16)
- [getProviderStatus](../Backend/src/main/java/br/com/fooddelivery/payments/PaymentReconciliation.java#L16)
- [getSummary](../Backend/src/main/java/br/com/fooddelivery/payments/PaymentReconciliation.java#L16)
- [getCreatedAt](../Backend/src/main/java/br/com/fooddelivery/payments/PaymentReconciliation.java#L16)

## br/com/fooddelivery/payments/PaymentReconciliationRepository.java

[LIDO PaymentReconciliationRepository.java:1](../Backend/src/main/java/br/com/fooddelivery/payments/PaymentReconciliationRepository.java#L1)

- [findAllByOrderByCreatedAtDesc](../Backend/src/main/java/br/com/fooddelivery/payments/PaymentReconciliationRepository.java#L5)

## br/com/fooddelivery/payments/PaymentReconciliationService.java

[LIDO PaymentReconciliationService.java:1](../Backend/src/main/java/br/com/fooddelivery/payments/PaymentReconciliationService.java#L1)

- [PaymentReconciliationService](../Backend/src/main/java/br/com/fooddelivery/payments/PaymentReconciliationService.java#L15)
- [reconcile](../Backend/src/main/java/br/com/fooddelivery/payments/PaymentReconciliationService.java#L16)
- [validate](../Backend/src/main/java/br/com/fooddelivery/payments/PaymentReconciliationService.java#L36)
- [cents](../Backend/src/main/java/br/com/fooddelivery/payments/PaymentReconciliationService.java#L49)
- [safeStatus](../Backend/src/main/java/br/com/fooddelivery/payments/PaymentReconciliationService.java#L50)
- [record](../Backend/src/main/java/br/com/fooddelivery/payments/PaymentReconciliationService.java#L51)

## br/com/fooddelivery/payments/PaymentRepository.java

[LIDO PaymentRepository.java:1](../Backend/src/main/java/br/com/fooddelivery/payments/PaymentRepository.java#L1)

- [findByOrderId](../Backend/src/main/java/br/com/fooddelivery/payments/PaymentRepository.java#L7)
- [findByReservationId](../Backend/src/main/java/br/com/fooddelivery/payments/PaymentRepository.java#L8)
- [findByProviderReference](../Backend/src/main/java/br/com/fooddelivery/payments/PaymentRepository.java#L9)
- [findWithOperationById](../Backend/src/main/java/br/com/fooddelivery/payments/PaymentRepository.java#L10)
- [findByStatusInOrderByLastRefundAttemptAtAsc](../Backend/src/main/java/br/com/fooddelivery/payments/PaymentRepository.java#L12)
- [findByStatusOrderByLastRefundAttemptAtAsc](../Backend/src/main/java/br/com/fooddelivery/payments/PaymentRepository.java#L13)
- [findByStatusAndRefundProviderReferenceIsNullOrderByLastRefundAttemptAtAsc](../Backend/src/main/java/br/com/fooddelivery/payments/PaymentRepository.java#L14)

## br/com/fooddelivery/payments/PaymentService.java

[LIDO PaymentService.java:1](../Backend/src/main/java/br/com/fooddelivery/payments/PaymentService.java#L1)

- [PaymentService](../Backend/src/main/java/br/com/fooddelivery/payments/PaymentService.java#L15)
- [confirmForDevelopment](../Backend/src/main/java/br/com/fooddelivery/payments/PaymentService.java#L16)
- [confirmProvider](../Backend/src/main/java/br/com/fooddelivery/payments/PaymentService.java#L17)
- [failProvider](../Backend/src/main/java/br/com/fooddelivery/payments/PaymentService.java#L32)

## br/com/fooddelivery/payments/PaymentStatus.java

[LIDO PaymentStatus.java:1](../Backend/src/main/java/br/com/fooddelivery/payments/PaymentStatus.java#L1)


## br/com/fooddelivery/payments/RefundRetryJob.java

[LIDO RefundRetryJob.java:1](../Backend/src/main/java/br/com/fooddelivery/payments/RefundRetryJob.java#L1)

- [RefundRetryJob](../Backend/src/main/java/br/com/fooddelivery/payments/RefundRetryJob.java#L12)
- [processPendingRefunds](../Backend/src/main/java/br/com/fooddelivery/payments/RefundRetryJob.java#L17)

## br/com/fooddelivery/payments/StorePaymentAccount.java

[LIDO StorePaymentAccount.java:1](../Backend/src/main/java/br/com/fooddelivery/payments/StorePaymentAccount.java#L1)

- [StorePaymentAccount](../Backend/src/main/java/br/com/fooddelivery/payments/StorePaymentAccount.java#L23)
- [StorePaymentAccount](../Backend/src/main/java/br/com/fooddelivery/payments/StorePaymentAccount.java#L24)
- [getStore](../Backend/src/main/java/br/com/fooddelivery/payments/StorePaymentAccount.java#L25)
- [getMpUserId](../Backend/src/main/java/br/com/fooddelivery/payments/StorePaymentAccount.java#L25)
- [getTokenExpiresAt](../Backend/src/main/java/br/com/fooddelivery/payments/StorePaymentAccount.java#L25)
- [isConnected](../Backend/src/main/java/br/com/fooddelivery/payments/StorePaymentAccount.java#L26)
- [accessTokenEncrypted](../Backend/src/main/java/br/com/fooddelivery/payments/StorePaymentAccount.java#L27)
- [refreshTokenEncrypted](../Backend/src/main/java/br/com/fooddelivery/payments/StorePaymentAccount.java#L27)
- [stateHash](../Backend/src/main/java/br/com/fooddelivery/payments/StorePaymentAccount.java#L28)
- [stateExpiresAt](../Backend/src/main/java/br/com/fooddelivery/payments/StorePaymentAccount.java#L28)
- [codeVerifierEncrypted](../Backend/src/main/java/br/com/fooddelivery/payments/StorePaymentAccount.java#L28)
- [beginAuthorization](../Backend/src/main/java/br/com/fooddelivery/payments/StorePaymentAccount.java#L29)
- [completeAuthorization](../Backend/src/main/java/br/com/fooddelivery/payments/StorePaymentAccount.java#L30)
- [refresh](../Backend/src/main/java/br/com/fooddelivery/payments/StorePaymentAccount.java#L31)
- [clearAuthorizationState](../Backend/src/main/java/br/com/fooddelivery/payments/StorePaymentAccount.java#L32)

## br/com/fooddelivery/payments/StorePaymentAccountRepository.java

[LIDO StorePaymentAccountRepository.java:1](../Backend/src/main/java/br/com/fooddelivery/payments/StorePaymentAccountRepository.java#L1)

- [findByStoreId](../Backend/src/main/java/br/com/fooddelivery/payments/StorePaymentAccountRepository.java#L13)
- [findByStoreIdForUpdate](../Backend/src/main/java/br/com/fooddelivery/payments/StorePaymentAccountRepository.java#L14)
- [findByStateHashAndStateExpiresAtAfter](../Backend/src/main/java/br/com/fooddelivery/payments/StorePaymentAccountRepository.java#L17)

## br/com/fooddelivery/payments/UnpaidCheckoutExpirationJob.java

[LIDO UnpaidCheckoutExpirationJob.java:1](../Backend/src/main/java/br/com/fooddelivery/payments/UnpaidCheckoutExpirationJob.java#L1)

- [UnpaidCheckoutExpirationJob](../Backend/src/main/java/br/com/fooddelivery/payments/UnpaidCheckoutExpirationJob.java#L25)
- [expireUnpaidOperations](../Backend/src/main/java/br/com/fooddelivery/payments/UnpaidCheckoutExpirationJob.java#L30)

## br/com/fooddelivery/platform/CityMatcher.java

[LIDO CityMatcher.java:1](../Backend/src/main/java/br/com/fooddelivery/platform/CityMatcher.java#L1)

- [CityMatcher](../Backend/src/main/java/br/com/fooddelivery/platform/CityMatcher.java#L8)
- [sameCity](../Backend/src/main/java/br/com/fooddelivery/platform/CityMatcher.java#L10)
- [allowPayAfterService](../Backend/src/main/java/br/com/fooddelivery/platform/CityMatcher.java#L17)
- [normalize](../Backend/src/main/java/br/com/fooddelivery/platform/CityMatcher.java#L22)

## br/com/fooddelivery/platform/PlatformRequest.java

[LIDO PlatformRequest.java:1](../Backend/src/main/java/br/com/fooddelivery/platform/PlatformRequest.java#L1)

- [PlatformRequest](../Backend/src/main/java/br/com/fooddelivery/platform/PlatformRequest.java#L25)
- [PlatformRequest](../Backend/src/main/java/br/com/fooddelivery/platform/PlatformRequest.java#L26)
- [role](../Backend/src/main/java/br/com/fooddelivery/platform/PlatformRequest.java#L27)
- [city](../Backend/src/main/java/br/com/fooddelivery/platform/PlatformRequest.java#L28)
- [store](../Backend/src/main/java/br/com/fooddelivery/platform/PlatformRequest.java#L29)
- [review](../Backend/src/main/java/br/com/fooddelivery/platform/PlatformRequest.java#L30)
- [getId](../Backend/src/main/java/br/com/fooddelivery/platform/PlatformRequest.java#L31)
- [getAccount](../Backend/src/main/java/br/com/fooddelivery/platform/PlatformRequest.java#L31)
- [getRequestType](../Backend/src/main/java/br/com/fooddelivery/platform/PlatformRequest.java#L31)
- [getStatus](../Backend/src/main/java/br/com/fooddelivery/platform/PlatformRequest.java#L31)
- [getRequestedRole](../Backend/src/main/java/br/com/fooddelivery/platform/PlatformRequest.java#L31)
- [getCity](../Backend/src/main/java/br/com/fooddelivery/platform/PlatformRequest.java#L31)
- [getState](../Backend/src/main/java/br/com/fooddelivery/platform/PlatformRequest.java#L31)
- [getPostalCode](../Backend/src/main/java/br/com/fooddelivery/platform/PlatformRequest.java#L31)
- [getStore](../Backend/src/main/java/br/com/fooddelivery/platform/PlatformRequest.java#L31)
- [getReviewNote](../Backend/src/main/java/br/com/fooddelivery/platform/PlatformRequest.java#L31)
- [getCreatedAt](../Backend/src/main/java/br/com/fooddelivery/platform/PlatformRequest.java#L31)
- [getReviewedAt](../Backend/src/main/java/br/com/fooddelivery/platform/PlatformRequest.java#L31)

## br/com/fooddelivery/platform/PlatformRequestController.java

[LIDO PlatformRequestController.java:1](../Backend/src/main/java/br/com/fooddelivery/platform/PlatformRequestController.java#L1)

- [PlatformRequestController](../Backend/src/main/java/br/com/fooddelivery/platform/PlatformRequestController.java#L22)
- [mine](../Backend/src/main/java/br/com/fooddelivery/platform/PlatformRequestController.java#L24)
- [requestRole](../Backend/src/main/java/br/com/fooddelivery/platform/PlatformRequestController.java#L26)
- [requestCity](../Backend/src/main/java/br/com/fooddelivery/platform/PlatformRequestController.java#L36)
- [all](../Backend/src/main/java/br/com/fooddelivery/platform/PlatformRequestController.java#L45)
- [review](../Backend/src/main/java/br/com/fooddelivery/platform/PlatformRequestController.java#L48)
- [approvedMessage](../Backend/src/main/java/br/com/fooddelivery/platform/PlatformRequestController.java#L66)
- [account](../Backend/src/main/java/br/com/fooddelivery/platform/PlatformRequestController.java#L67)
- [subject](../Backend/src/main/java/br/com/fooddelivery/platform/PlatformRequestController.java#L67)
- [of](../Backend/src/main/java/br/com/fooddelivery/platform/PlatformRequestController.java#L70)

## br/com/fooddelivery/platform/PlatformRequestRepository.java

[LIDO PlatformRequestRepository.java:1](../Backend/src/main/java/br/com/fooddelivery/platform/PlatformRequestRepository.java#L1)

- [findAccountId](../Backend/src/main/java/br/com/fooddelivery/platform/PlatformRequestRepository.java#L5)
- [findByIdForUpdate](../Backend/src/main/java/br/com/fooddelivery/platform/PlatformRequestRepository.java#L7)
- [findByAccountIdOrderByCreatedAtDesc](../Backend/src/main/java/br/com/fooddelivery/platform/PlatformRequestRepository.java#L10)
- [findAllByOrderByCreatedAtDesc](../Backend/src/main/java/br/com/fooddelivery/platform/PlatformRequestRepository.java#L11)
- [existsByAccountIdAndRequestTypeAndStatus](../Backend/src/main/java/br/com/fooddelivery/platform/PlatformRequestRepository.java#L12)
- [existsByAccountIdAndRequestTypeAndRequestedRoleAndStatus](../Backend/src/main/java/br/com/fooddelivery/platform/PlatformRequestRepository.java#L13)
- [existsByAccountIdAndRequestTypeAndCityIgnoreCaseAndStateIgnoreCaseAndStatus](../Backend/src/main/java/br/com/fooddelivery/platform/PlatformRequestRepository.java#L14)
- [findFirstByStoreIdOrderByCreatedAtDesc](../Backend/src/main/java/br/com/fooddelivery/platform/PlatformRequestRepository.java#L15)

## br/com/fooddelivery/platform/ServiceCity.java

[LIDO ServiceCity.java:1](../Backend/src/main/java/br/com/fooddelivery/platform/ServiceCity.java#L1)

- [ServiceCity](../Backend/src/main/java/br/com/fooddelivery/platform/ServiceCity.java#L15)
- [ServiceCity](../Backend/src/main/java/br/com/fooddelivery/platform/ServiceCity.java#L16)
- [enable](../Backend/src/main/java/br/com/fooddelivery/platform/ServiceCity.java#L17)
- [update](../Backend/src/main/java/br/com/fooddelivery/platform/ServiceCity.java#L18)
- [getId](../Backend/src/main/java/br/com/fooddelivery/platform/ServiceCity.java#L19)
- [getCity](../Backend/src/main/java/br/com/fooddelivery/platform/ServiceCity.java#L19)
- [getState](../Backend/src/main/java/br/com/fooddelivery/platform/ServiceCity.java#L19)
- [getPostalCode](../Backend/src/main/java/br/com/fooddelivery/platform/ServiceCity.java#L19)
- [isEnabled](../Backend/src/main/java/br/com/fooddelivery/platform/ServiceCity.java#L19)

## br/com/fooddelivery/platform/ServiceCityRepository.java

[LIDO ServiceCityRepository.java:1](../Backend/src/main/java/br/com/fooddelivery/platform/ServiceCityRepository.java#L1)

- [findByCityIgnoreCaseAndStateIgnoreCase](../Backend/src/main/java/br/com/fooddelivery/platform/ServiceCityRepository.java#L4)
- [findByEnabledTrue](../Backend/src/main/java/br/com/fooddelivery/platform/ServiceCityRepository.java#L4)
- [findAllByOrderByCityAscStateAsc](../Backend/src/main/java/br/com/fooddelivery/platform/ServiceCityRepository.java#L4)

## br/com/fooddelivery/reservations/DevelopmentReservationPaymentController.java

[LIDO DevelopmentReservationPaymentController.java:1](../Backend/src/main/java/br/com/fooddelivery/reservations/DevelopmentReservationPaymentController.java#L1)

- [DevelopmentReservationPaymentController](../Backend/src/main/java/br/com/fooddelivery/reservations/DevelopmentReservationPaymentController.java#L16)
- [approve](../Backend/src/main/java/br/com/fooddelivery/reservations/DevelopmentReservationPaymentController.java#L17)

## br/com/fooddelivery/reservations/Reservation.java

[LIDO Reservation.java:1](../Backend/src/main/java/br/com/fooddelivery/reservations/Reservation.java#L1)

- [Reservation](../Backend/src/main/java/br/com/fooddelivery/reservations/Reservation.java#L33)
- [Reservation](../Backend/src/main/java/br/com/fooddelivery/reservations/Reservation.java#L34)
- [Reservation](../Backend/src/main/java/br/com/fooddelivery/reservations/Reservation.java#L35)
- [Reservation](../Backend/src/main/java/br/com/fooddelivery/reservations/Reservation.java#L36)
- [getId](../Backend/src/main/java/br/com/fooddelivery/reservations/Reservation.java#L37)
- [getStore](../Backend/src/main/java/br/com/fooddelivery/reservations/Reservation.java#L37)
- [getCustomer](../Backend/src/main/java/br/com/fooddelivery/reservations/Reservation.java#L37)
- [getStartsAt](../Backend/src/main/java/br/com/fooddelivery/reservations/Reservation.java#L37)
- [getEndsAt](../Backend/src/main/java/br/com/fooddelivery/reservations/Reservation.java#L37)
- [getCreatedAt](../Backend/src/main/java/br/com/fooddelivery/reservations/Reservation.java#L37)
- [getServiceName](../Backend/src/main/java/br/com/fooddelivery/reservations/Reservation.java#L37)
- [getCatalogItemId](../Backend/src/main/java/br/com/fooddelivery/reservations/Reservation.java#L37)
- [getProfessional](../Backend/src/main/java/br/com/fooddelivery/reservations/Reservation.java#L37)
- [getAmountCents](../Backend/src/main/java/br/com/fooddelivery/reservations/Reservation.java#L37)
- [getStatus](../Backend/src/main/java/br/com/fooddelivery/reservations/Reservation.java#L37)
- [getCustomerNote](../Backend/src/main/java/br/com/fooddelivery/reservations/Reservation.java#L38)
- [getCancellationRequestedAt](../Backend/src/main/java/br/com/fooddelivery/reservations/Reservation.java#L39)
- [getCancellationRequestStatus](../Backend/src/main/java/br/com/fooddelivery/reservations/Reservation.java#L39)
- [getCancellationRequestNote](../Backend/src/main/java/br/com/fooddelivery/reservations/Reservation.java#L39)
- [requestCancellation](../Backend/src/main/java/br/com/fooddelivery/reservations/Reservation.java#L40)
- [decideCancellation](../Backend/src/main/java/br/com/fooddelivery/reservations/Reservation.java#L41)
- [isPayAfterService](../Backend/src/main/java/br/com/fooddelivery/reservations/Reservation.java#L42)
- [isOperatingHoursOverride](../Backend/src/main/java/br/com/fooddelivery/reservations/Reservation.java#L43)
- [getOperatingHoursNotice](../Backend/src/main/java/br/com/fooddelivery/reservations/Reservation.java#L44)
- [getOperatingHoursChangedAt](../Backend/src/main/java/br/com/fooddelivery/reservations/Reservation.java#L45)
- [keepAfterHoursChange](../Backend/src/main/java/br/com/fooddelivery/reservations/Reservation.java#L46)
- [clearHoursOverride](../Backend/src/main/java/br/com/fooddelivery/reservations/Reservation.java#L47)
- [cancelForHoursChange](../Backend/src/main/java/br/com/fooddelivery/reservations/Reservation.java#L48)
- [confirmPayment](../Backend/src/main/java/br/com/fooddelivery/reservations/Reservation.java#L53)
- [cancelUnpaid](../Backend/src/main/java/br/com/fooddelivery/reservations/Reservation.java#L54)
- [expireUnpaid](../Backend/src/main/java/br/com/fooddelivery/reservations/Reservation.java#L55)
- [change](../Backend/src/main/java/br/com/fooddelivery/reservations/Reservation.java#L56)

## br/com/fooddelivery/reservations/ReservationController.java

[LIDO ReservationController.java:1](../Backend/src/main/java/br/com/fooddelivery/reservations/ReservationController.java#L1)

- [ReservationController](../Backend/src/main/java/br/com/fooddelivery/reservations/ReservationController.java#L47)
- [create](../Backend/src/main/java/br/com/fooddelivery/reservations/ReservationController.java#L62)
- [mine](../Backend/src/main/java/br/com/fooddelivery/reservations/ReservationController.java#L111)
- [merchant](../Backend/src/main/java/br/com/fooddelivery/reservations/ReservationController.java#L121)
- [cancelUnpaid](../Backend/src/main/java/br/com/fooddelivery/reservations/ReservationController.java#L131)
- [requestCancellation](../Backend/src/main/java/br/com/fooddelivery/reservations/ReservationController.java#L155)
- [decideCancellation](../Backend/src/main/java/br/com/fooddelivery/reservations/ReservationController.java#L176)
- [update](../Backend/src/main/java/br/com/fooddelivery/reservations/ReservationController.java#L191)
- [view](../Backend/src/main/java/br/com/fooddelivery/reservations/ReservationController.java#L219)
- [subject](../Backend/src/main/java/br/com/fooddelivery/reservations/ReservationController.java#L228)

## br/com/fooddelivery/reservations/ReservationRepository.java

[LIDO ReservationRepository.java:1](../Backend/src/main/java/br/com/fooddelivery/reservations/ReservationRepository.java#L1)

- [findByCustomerIdOrderByStartsAtDesc](../Backend/src/main/java/br/com/fooddelivery/reservations/ReservationRepository.java#L7)
- [findByStoreOwnerIdOrderByStartsAt](../Backend/src/main/java/br/com/fooddelivery/reservations/ReservationRepository.java#L7)
- [existsByStoreIdAndStartsAt](../Backend/src/main/java/br/com/fooddelivery/reservations/ReservationRepository.java#L7)
- [findByStatusAndCreatedAtBefore](../Backend/src/main/java/br/com/fooddelivery/reservations/ReservationRepository.java#L7)
- [lockFutureForHours](../Backend/src/main/java/br/com/fooddelivery/reservations/ReservationRepository.java#L8)
- [completedByCategorySince](../Backend/src/main/java/br/com/fooddelivery/reservations/ReservationRepository.java#L11)

## br/com/fooddelivery/reservations/ReservationSlot.java

[LIDO ReservationSlot.java:1](../Backend/src/main/java/br/com/fooddelivery/reservations/ReservationSlot.java#L1)

- [ReservationSlot](../Backend/src/main/java/br/com/fooddelivery/reservations/ReservationSlot.java#L18)
- [ReservationSlot](../Backend/src/main/java/br/com/fooddelivery/reservations/ReservationSlot.java#L19)
- [overlaps](../Backend/src/main/java/br/com/fooddelivery/reservations/ReservationSlot.java#L20)
- [getSlotKey](../Backend/src/main/java/br/com/fooddelivery/reservations/ReservationSlot.java#L21)

## br/com/fooddelivery/reservations/ReservationSlotRepository.java

[LIDO ReservationSlotRepository.java:1](../Backend/src/main/java/br/com/fooddelivery/reservations/ReservationSlotRepository.java#L1)

- [findAcrossInterval](../Backend/src/main/java/br/com/fooddelivery/reservations/ReservationSlotRepository.java#L7)
- [existsByStoreIdAndStartsAt](../Backend/src/main/java/br/com/fooddelivery/reservations/ReservationSlotRepository.java#L9)
- [existsByStoreIdAndProfessionalIdAndStartsAt](../Backend/src/main/java/br/com/fooddelivery/reservations/ReservationSlotRepository.java#L10)
- [existsByStoreIdAndProfessionalIdIsNullAndStartsAt](../Backend/src/main/java/br/com/fooddelivery/reservations/ReservationSlotRepository.java#L11)
- [findOverlapping](../Backend/src/main/java/br/com/fooddelivery/reservations/ReservationSlotRepository.java#L12)
- [occupiedResources](../Backend/src/main/java/br/com/fooddelivery/reservations/ReservationSlotRepository.java#L17)
- [occupiedProfessionalIds](../Backend/src/main/java/br/com/fooddelivery/reservations/ReservationSlotRepository.java#L21)
- [deleteByReservationId](../Backend/src/main/java/br/com/fooddelivery/reservations/ReservationSlotRepository.java#L23)

## br/com/fooddelivery/reservations/ReservationStatus.java

[LIDO ReservationStatus.java:1](../Backend/src/main/java/br/com/fooddelivery/reservations/ReservationStatus.java#L1)

- [descriptionPtBr](../Backend/src/main/java/br/com/fooddelivery/reservations/ReservationStatus.java#L4)

## br/com/fooddelivery/settings/IntegrationSettings.java

[LIDO IntegrationSettings.java:1](../Backend/src/main/java/br/com/fooddelivery/settings/IntegrationSettings.java#L1)

- [IntegrationSettings](../Backend/src/main/java/br/com/fooddelivery/settings/IntegrationSettings.java#L13)
- [value](../Backend/src/main/java/br/com/fooddelivery/settings/IntegrationSettings.java#L14)
- [status](../Backend/src/main/java/br/com/fooddelivery/settings/IntegrationSettings.java#L15)
- [update](../Backend/src/main/java/br/com/fooddelivery/settings/IntegrationSettings.java#L16)
- [validateKey](../Backend/src/main/java/br/com/fooddelivery/settings/IntegrationSettings.java#L21)
- [validate](../Backend/src/main/java/br/com/fooddelivery/settings/IntegrationSettings.java#L22)

## br/com/fooddelivery/settings/PrivateCipher.java

[LIDO PrivateCipher.java:1](../Backend/src/main/java/br/com/fooddelivery/settings/PrivateCipher.java#L1)

- [PrivateCipher](../Backend/src/main/java/br/com/fooddelivery/settings/PrivateCipher.java#L13)
- [configured](../Backend/src/main/java/br/com/fooddelivery/settings/PrivateCipher.java#L14)
- [key](../Backend/src/main/java/br/com/fooddelivery/settings/PrivateCipher.java#L15)
- [fingerprint](../Backend/src/main/java/br/com/fooddelivery/settings/PrivateCipher.java#L16)
- [encrypt](../Backend/src/main/java/br/com/fooddelivery/settings/PrivateCipher.java#L17)
- [decrypt](../Backend/src/main/java/br/com/fooddelivery/settings/PrivateCipher.java#L18)

## br/com/fooddelivery/settings/PrivateSetting.java

[LIDO PrivateSetting.java:1](../Backend/src/main/java/br/com/fooddelivery/settings/PrivateSetting.java#L1)

- [PrivateSetting](../Backend/src/main/java/br/com/fooddelivery/settings/PrivateSetting.java#L9)
- [PrivateSetting](../Backend/src/main/java/br/com/fooddelivery/settings/PrivateSetting.java#L9)
- [getEncryptedValue](../Backend/src/main/java/br/com/fooddelivery/settings/PrivateSetting.java#L10)

## br/com/fooddelivery/settings/PrivateSettingRepository.java

[LIDO PrivateSettingRepository.java:1](../Backend/src/main/java/br/com/fooddelivery/settings/PrivateSettingRepository.java#L1)


## br/com/fooddelivery/support/SupportTicket.java

[LIDO SupportTicket.java:1](../Backend/src/main/java/br/com/fooddelivery/support/SupportTicket.java#L1)

- [SupportTicket](../Backend/src/main/java/br/com/fooddelivery/support/SupportTicket.java#L18)
- [SupportTicket](../Backend/src/main/java/br/com/fooddelivery/support/SupportTicket.java#L19)
- [getId](../Backend/src/main/java/br/com/fooddelivery/support/SupportTicket.java#L20)
- [getAccount](../Backend/src/main/java/br/com/fooddelivery/support/SupportTicket.java#L20)
- [getSubject](../Backend/src/main/java/br/com/fooddelivery/support/SupportTicket.java#L20)
- [getCategory](../Backend/src/main/java/br/com/fooddelivery/support/SupportTicket.java#L21)
- [getStatus](../Backend/src/main/java/br/com/fooddelivery/support/SupportTicket.java#L21)
- [getCreatedAt](../Backend/src/main/java/br/com/fooddelivery/support/SupportTicket.java#L22)
- [getUpdatedAt](../Backend/src/main/java/br/com/fooddelivery/support/SupportTicket.java#L22)
- [setStatus](../Backend/src/main/java/br/com/fooddelivery/support/SupportTicket.java#L23)
- [touch](../Backend/src/main/java/br/com/fooddelivery/support/SupportTicket.java#L24)

## br/com/fooddelivery/support/SupportTicketController.java

[LIDO SupportTicketController.java:1](../Backend/src/main/java/br/com/fooddelivery/support/SupportTicketController.java#L1)

- [SupportTicketController](../Backend/src/main/java/br/com/fooddelivery/support/SupportTicketController.java#L26)
- [mine](../Backend/src/main/java/br/com/fooddelivery/support/SupportTicketController.java#L31)
- [create](../Backend/src/main/java/br/com/fooddelivery/support/SupportTicketController.java#L39)
- [mineDetail](../Backend/src/main/java/br/com/fooddelivery/support/SupportTicketController.java#L54)
- [reply](../Backend/src/main/java/br/com/fooddelivery/support/SupportTicketController.java#L59)
- [all](../Backend/src/main/java/br/com/fooddelivery/support/SupportTicketController.java#L70)
- [page](../Backend/src/main/java/br/com/fooddelivery/support/SupportTicketController.java#L75)
- [adminDetail](../Backend/src/main/java/br/com/fooddelivery/support/SupportTicketController.java#L86)
- [adminReply](../Backend/src/main/java/br/com/fooddelivery/support/SupportTicketController.java#L91)
- [updateStatus](../Backend/src/main/java/br/com/fooddelivery/support/SupportTicketController.java#L102)
- [owned](../Backend/src/main/java/br/com/fooddelivery/support/SupportTicketController.java#L110)
- [ticket](../Backend/src/main/java/br/com/fooddelivery/support/SupportTicketController.java#L111)
- [account](../Backend/src/main/java/br/com/fooddelivery/support/SupportTicketController.java#L112)
- [subject](../Backend/src/main/java/br/com/fooddelivery/support/SupportTicketController.java#L113)
- [notifyAdmins](../Backend/src/main/java/br/com/fooddelivery/support/SupportTicketController.java#L114)
- [view](../Backend/src/main/java/br/com/fooddelivery/support/SupportTicketController.java#L115)
- [detail](../Backend/src/main/java/br/com/fooddelivery/support/SupportTicketController.java#L119)

## br/com/fooddelivery/support/SupportTicketMessage.java

[LIDO SupportTicketMessage.java:1](../Backend/src/main/java/br/com/fooddelivery/support/SupportTicketMessage.java#L1)

- [SupportTicketMessage](../Backend/src/main/java/br/com/fooddelivery/support/SupportTicketMessage.java#L16)
- [SupportTicketMessage](../Backend/src/main/java/br/com/fooddelivery/support/SupportTicketMessage.java#L17)
- [getId](../Backend/src/main/java/br/com/fooddelivery/support/SupportTicketMessage.java#L18)
- [getTicket](../Backend/src/main/java/br/com/fooddelivery/support/SupportTicketMessage.java#L18)
- [getSender](../Backend/src/main/java/br/com/fooddelivery/support/SupportTicketMessage.java#L18)
- [getBody](../Backend/src/main/java/br/com/fooddelivery/support/SupportTicketMessage.java#L19)
- [getCreatedAt](../Backend/src/main/java/br/com/fooddelivery/support/SupportTicketMessage.java#L19)

## br/com/fooddelivery/support/SupportTicketMessageRepository.java

[LIDO SupportTicketMessageRepository.java:1](../Backend/src/main/java/br/com/fooddelivery/support/SupportTicketMessageRepository.java#L1)

- [findByTicketIdOrderByCreatedAtAsc](../Backend/src/main/java/br/com/fooddelivery/support/SupportTicketMessageRepository.java#L8)
- [findTopByTicketIdOrderByCreatedAtDesc](../Backend/src/main/java/br/com/fooddelivery/support/SupportTicketMessageRepository.java#L9)

## br/com/fooddelivery/support/SupportTicketRepository.java

[LIDO SupportTicketRepository.java:1](../Backend/src/main/java/br/com/fooddelivery/support/SupportTicketRepository.java#L1)

- [findByAccountIdOrderByUpdatedAtDesc](../Backend/src/main/java/br/com/fooddelivery/support/SupportTicketRepository.java#L8)
- [countByStatusNot](../Backend/src/main/java/br/com/fooddelivery/support/SupportTicketRepository.java#L9)

## br/com/fooddelivery/support/SupportTicketStatus.java

[LIDO SupportTicketStatus.java:1](../Backend/src/main/java/br/com/fooddelivery/support/SupportTicketStatus.java#L1)


## br/com/fooddelivery/whatsapp/DemoWhatsAppController.java

[LIDO DemoWhatsAppController.java:1](../Backend/src/main/java/br/com/fooddelivery/whatsapp/DemoWhatsAppController.java#L1)

- [DemoWhatsAppController](../Backend/src/main/java/br/com/fooddelivery/whatsapp/DemoWhatsAppController.java#L10)
- [accept](../Backend/src/main/java/br/com/fooddelivery/whatsapp/DemoWhatsAppController.java#L11)

## br/com/fooddelivery/whatsapp/WhatsAppBinding.java

[LIDO WhatsAppBinding.java:1](../Backend/src/main/java/br/com/fooddelivery/whatsapp/WhatsAppBinding.java#L1)

- [WhatsAppBinding](../Backend/src/main/java/br/com/fooddelivery/whatsapp/WhatsAppBinding.java#L11)
- [WhatsAppBinding](../Backend/src/main/java/br/com/fooddelivery/whatsapp/WhatsAppBinding.java#L11)

## br/com/fooddelivery/whatsapp/WhatsAppBindingRepository.java

[LIDO WhatsAppBindingRepository.java:1](../Backend/src/main/java/br/com/fooddelivery/whatsapp/WhatsAppBindingRepository.java#L1)

- [findByAccountId](../Backend/src/main/java/br/com/fooddelivery/whatsapp/WhatsAppBindingRepository.java#L4)

## br/com/fooddelivery/whatsapp/WhatsAppCommerce.java

[LIDO WhatsAppCommerce.java:1](../Backend/src/main/java/br/com/fooddelivery/whatsapp/WhatsAppCommerce.java#L1)

- [WhatsAppCommerce](../Backend/src/main/java/br/com/fooddelivery/whatsapp/WhatsAppCommerce.java#L22)
- [enabled](../Backend/src/main/java/br/com/fooddelivery/whatsapp/WhatsAppCommerce.java#L23)
- [setting](../Backend/src/main/java/br/com/fooddelivery/whatsapp/WhatsAppCommerce.java#L24)
- [normalizePhone](../Backend/src/main/java/br/com/fooddelivery/whatsapp/WhatsAppCommerce.java#L25)
- [hash](../Backend/src/main/java/br/com/fooddelivery/whatsapp/WhatsAppCommerce.java#L26)
- [bind](../Backend/src/main/java/br/com/fooddelivery/whatsapp/WhatsAppCommerce.java#L27)
- [unlink](../Backend/src/main/java/br/com/fooddelivery/whatsapp/WhatsAppCommerce.java#L28)
- [status](../Backend/src/main/java/br/com/fooddelivery/whatsapp/WhatsAppCommerce.java#L29)
- [accept](../Backend/src/main/java/br/com/fooddelivery/whatsapp/WhatsAppCommerce.java#L30)
- [text](../Backend/src/main/java/br/com/fooddelivery/whatsapp/WhatsAppCommerce.java#L32)
- [process](../Backend/src/main/java/br/com/fooddelivery/whatsapp/WhatsAppCommerce.java#L33)
- [site](../Backend/src/main/java/br/com/fooddelivery/whatsapp/WhatsAppCommerce.java#L42)
- [money](../Backend/src/main/java/br/com/fooddelivery/whatsapp/WhatsAppCommerce.java#L43)
- [available](../Backend/src/main/java/br/com/fooddelivery/whatsapp/WhatsAppCommerce.java#L44)
- [answer](../Backend/src/main/java/br/com/fooddelivery/whatsapp/WhatsAppCommerce.java#L45)

## br/com/fooddelivery/whatsapp/WhatsAppController.java

[LIDO WhatsAppController.java:1](../Backend/src/main/java/br/com/fooddelivery/whatsapp/WhatsAppController.java#L1)

- [WhatsAppController](../Backend/src/main/java/br/com/fooddelivery/whatsapp/WhatsAppController.java#L19)
- [id](../Backend/src/main/java/br/com/fooddelivery/whatsapp/WhatsAppController.java#L20)
- [status](../Backend/src/main/java/br/com/fooddelivery/whatsapp/WhatsAppController.java#L21)
- [bind](../Backend/src/main/java/br/com/fooddelivery/whatsapp/WhatsAppController.java#L22)
- [unbind](../Backend/src/main/java/br/com/fooddelivery/whatsapp/WhatsAppController.java#L23)
- [verify](../Backend/src/main/java/br/com/fooddelivery/whatsapp/WhatsAppController.java#L25)
- [validSignature](../Backend/src/main/java/br/com/fooddelivery/whatsapp/WhatsAppController.java#L26)
- [receive](../Backend/src/main/java/br/com/fooddelivery/whatsapp/WhatsAppController.java#L27)
- [admin](../Backend/src/main/java/br/com/fooddelivery/whatsapp/WhatsAppController.java#L28)

## br/com/fooddelivery/whatsapp/WhatsAppEvent.java

[LIDO WhatsAppEvent.java:1](../Backend/src/main/java/br/com/fooddelivery/whatsapp/WhatsAppEvent.java#L1)

- [WhatsAppEvent](../Backend/src/main/java/br/com/fooddelivery/whatsapp/WhatsAppEvent.java#L13)
- [WhatsAppEvent](../Backend/src/main/java/br/com/fooddelivery/whatsapp/WhatsAppEvent.java#L13)

## br/com/fooddelivery/whatsapp/WhatsAppEventRepository.java

[LIDO WhatsAppEventRepository.java:1](../Backend/src/main/java/br/com/fooddelivery/whatsapp/WhatsAppEventRepository.java#L1)

- [lock](../Backend/src/main/java/br/com/fooddelivery/whatsapp/WhatsAppEventRepository.java#L8)
- [findByStatusOrderByCreatedAt](../Backend/src/main/java/br/com/fooddelivery/whatsapp/WhatsAppEventRepository.java#L9)
- [countByPhoneHashAndCreatedAtAfter](../Backend/src/main/java/br/com/fooddelivery/whatsapp/WhatsAppEventRepository.java#L10)
- [countByStatus](../Backend/src/main/java/br/com/fooddelivery/whatsapp/WhatsAppEventRepository.java#L11)

## br/com/fooddelivery/whatsapp/WhatsAppReply.java

[LIDO WhatsAppReply.java:1](../Backend/src/main/java/br/com/fooddelivery/whatsapp/WhatsAppReply.java#L1)

- [WhatsAppReply](../Backend/src/main/java/br/com/fooddelivery/whatsapp/WhatsAppReply.java#L18)
- [WhatsAppReply](../Backend/src/main/java/br/com/fooddelivery/whatsapp/WhatsAppReply.java#L18)

## br/com/fooddelivery/whatsapp/WhatsAppReplyRepository.java

[LIDO WhatsAppReplyRepository.java:1](../Backend/src/main/java/br/com/fooddelivery/whatsapp/WhatsAppReplyRepository.java#L1)

- [lock](../Backend/src/main/java/br/com/fooddelivery/whatsapp/WhatsAppReplyRepository.java#L9)
- [due](../Backend/src/main/java/br/com/fooddelivery/whatsapp/WhatsAppReplyRepository.java#L10)
- [countByStatus](../Backend/src/main/java/br/com/fooddelivery/whatsapp/WhatsAppReplyRepository.java#L11)

## br/com/fooddelivery/whatsapp/WhatsAppSession.java

[LIDO WhatsAppSession.java:1](../Backend/src/main/java/br/com/fooddelivery/whatsapp/WhatsAppSession.java#L1)

- [WhatsAppSession](../Backend/src/main/java/br/com/fooddelivery/whatsapp/WhatsAppSession.java#L9)
- [WhatsAppSession](../Backend/src/main/java/br/com/fooddelivery/whatsapp/WhatsAppSession.java#L9)

## br/com/fooddelivery/whatsapp/WhatsAppSessionRepository.java

[LIDO WhatsAppSessionRepository.java:1](../Backend/src/main/java/br/com/fooddelivery/whatsapp/WhatsAppSessionRepository.java#L1)


## br/com/fooddelivery/whatsapp/WhatsAppWorker.java

[LIDO WhatsAppWorker.java:1](../Backend/src/main/java/br/com/fooddelivery/whatsapp/WhatsAppWorker.java#L1)

- [WhatsAppWorker](../Backend/src/main/java/br/com/fooddelivery/whatsapp/WhatsAppWorker.java#L18)
- [tick](../Backend/src/main/java/br/com/fooddelivery/whatsapp/WhatsAppWorker.java#L19)
- [send](../Backend/src/main/java/br/com/fooddelivery/whatsapp/WhatsAppWorker.java#L24)
- [finish](../Backend/src/main/java/br/com/fooddelivery/whatsapp/WhatsAppWorker.java#L31)

