# Auditoria documental

[EXECUTADO] Base recuperável `381a14b562cc7c15d9e0e17acaa7a82ba077487b`. A consulta `git ls-files '*.md'` encontrou 39 documentos. O inventário inclui sete diretórios de evidência e 46 anexos rastreados.

## Matriz por seção e linha

[EXECUTADO] Rode `python3 scripts/auditar_docs.py > auditoria.tsv`. Cada registro identifica documento, seção, linha original, referência, método, resultado e destino. A referência da revisão permite recuperar o texto exato sem republicar dados. Na base, 2.845 verificações de alvo local divergiram e 233 verificações estruturais conferiram. As 21.231 linhas restantes identificam texto para revisão semântica. Uma linha pode conter mais de uma afirmação.

## Reconciliação

[EXECUTADO] `git diff --stat 381a14b...16dca88` encontrou 68 arquivos alterados, 4.228 adições e 6.286 remoções. A revisão alternativa permanece separada. Cada original abaixo é recuperável com `git show 381a14b:Documentacao/NOME.md`.

| Original | Conteúdo único ou divergência | Decisão |
|---|---|---|
| Plano_de_conclusao.md | Critérios de aceite financeiro, limites de Pix e decisão sobre capas | ARQUIVAR |
| Publicacao_persistente_2026-11-17.md | Verificação de TLS, migração e identidade após nova publicação | ARQUIVAR |
| Validacao_2026-11-04.md | Matriz de perfis, limites do teste e capturas | ARQUIVAR |
| Validacao_homologacao_publicada_2026-11-05.md | Demonstração local e ensaio publicado em momentos diferentes | ARQUIVAR |
| Validacao_manual_complementar_2026-11-06.md | Erro de aceite de entrega e repetição posterior | ARQUIVAR |
| Ativacao_persistencia_2026-11-16.md | Verificação de objeto privado e conexão PostgreSQL | ARQUIVAR |
| Modularizacao_e_validacao_2026-11-14.md | Isolamento por conta e pacote web | ARQUIVAR |
| Modelo_de_Dados.md | Resumo inicial termina em V23. A árvore contém V33 | ATUALIZAR |
| Inventario_Interfaces_e_Dados.md | Links dependentes da estação de geração | ATUALIZAR |
| LEIA_PRIMEIRO_REVISAO.md | Índice da revisão anterior | FUNDIR |
| Plugins_disponiveis.md (ramo alternativo) | Inventário de uma estação em 25/11 | ARQUIVAR |

## Amostra das referências

[EXECUTADO] As descrições repetem fórmulas por nome ou pacote. Há informação adicional sobre chamadas, saídas e condições nos corpos. Por isso a condição para retirar as duas referências do Git não foi satisfeita. Mantemos um índice versionado e uma extração detalhada reproduzível.

| Função na referência original | Fonte comparada | Informação disponível |
|---|---|---|
| `main` | [LIDO FoodDeliveryApplication.java:9](../Backend/src/main/java/br/com/fooddelivery/FoodDeliveryApplication.java#L9) | Colaborações, Decisão de engenharia |
| `status` | [LIDO WhatsAppController.java:21](../Backend/src/main/java/br/com/fooddelivery/whatsapp/WhatsAppController.java#L21) | Colaborações, Saída declarada |
| `authorizationUrl` | [LIDO MarketplaceAccountService.java:41](../Backend/src/main/java/br/com/fooddelivery/payments/MarketplaceAccountService.java#L41) | Colaborações, Saída declarada |
| `create` | [LIDO SupportTicketController.java:43](../Backend/src/main/java/br/com/fooddelivery/support/SupportTicketController.java#L43) | Colaborações, Rejeições locais |
| `confirmProvider` | [LIDO PaymentService.java:16](../Backend/src/main/java/br/com/fooddelivery/payments/PaymentService.java#L16) | Colaborações, Rejeições locais |
| `validSignature` | [LIDO WhatsAppController.java:26](../Backend/src/main/java/br/com/fooddelivery/whatsapp/WhatsAppController.java#L26) | Colaborações, Decisões condicionais examinadas |
| `getId` | [LIDO SupportTicketMessage.java:18](../Backend/src/main/java/br/com/fooddelivery/support/SupportTicketMessage.java#L18) | Saída declarada, Decisão de engenharia |
| `findLatest` | [LIDO RecoveryCodeRepository.java:11](../Backend/src/main/java/br/com/fooddelivery/identity/RecoveryCodeRepository.java#L11) | Decisão de engenharia |
| `beginAuthorization` | [LIDO StorePaymentAccount.java:29](../Backend/src/main/java/br/com/fooddelivery/payments/StorePaymentAccount.java#L29) | Colaborações, Efeitos identificados no corpo (inclui callbacks internos) |
| `refresh` | [LIDO StorePaymentAccount.java:31](../Backend/src/main/java/br/com/fooddelivery/payments/StorePaymentAccount.java#L31) | Colaborações, Efeitos identificados no corpo (inclui callbacks internos) |
| `initializeAccessibility` | [LIDO accessibility.js:2](../Frontend/src/accessibility.js#L2) | Colaborações, Decisões condicionais examinadas |
| `createPageLoader` | [LIDO pageLoading.js:2](../Frontend/src/pageLoading.js#L2) | Colaborações, Decisões condicionais examinadas |
| `coverPlacement` | [LIDO storeCovers.js:6](../Frontend/src/storeCovers.js#L6) | Colaborações, Rejeições locais |
| `digitsOnly` | [LIDO inputMasks.js:1](../Frontend/src/inputMasks.js#L1) | Colaborações, Decisão de engenharia |
| `createAdminViews` | [LIDO adminViews.js:2](../Frontend/src/views/adminViews.js#L2) | Colaborações, Decisões condicionais examinadas |
| `createDiscoveryViews` | [LIDO discoveryViews.js:2](../Frontend/src/views/discoveryViews.js#L2) | Colaborações, Decisões condicionais examinadas |
| `renderAdminAreas` | [LIDO adminSections.js:18](../Frontend/src/adminSections.js#L18) | Colaborações, Saída declarada |
| `fulfillmentFields` | [LIDO storeOptions.js:2](../Frontend/src/storeOptions.js#L2) | Colaborações, Decisões condicionais examinadas |
| `createAdminActions` | [LIDO adminActions.js:2](../Frontend/src/features/adminActions.js#L2) | Colaborações, Decisões condicionais examinadas |
| `formatCpfMask` | [LIDO inputMasks.js:3](../Frontend/src/inputMasks.js#L3) | Limite de dígitos e inserção de separadores |

[EXECUTADO] O novo índice incorpora a navegação por tema do índice antigo. O endereço anterior continua válido como atalho. O texto integral e as notas de interpretação originais permanecem recuperáveis em `381a14b:Documentacao/LEIA_PRIMEIRO_REVISAO.md`. O conteúdo histórico dos READMEs também permanece na mesma revisão.

[EXECUTADO] Em banco descartável, o modelo gerado mostrou uma chave estrangeira de reservas para itens de catálogo. Foi corrigida a afirmação que atribuía ausência dessa chave às reservas. A mesma consulta mostra que o armazenamento de capas inclui submissões além da URL pública.
