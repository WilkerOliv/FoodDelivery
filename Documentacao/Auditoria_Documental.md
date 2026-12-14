---
status: atual
verificado_em: '2026-12-13'
commit: 78a06473198433cc50446c770d11b0cd505ee6f4
fontes: ["scripts/auditar_docs.py", "scripts/verificar_docs.py"]
---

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

[EXECUTADO] Da proposta `16dca8815a1f8a8385ad58b2f13c9eaed4fe9f92` também foram preservados o [aceite de novembro](arquivo/Aceite_2026-11-25.md), o [levantamento de dependências](arquivo/scan-2026-11-25.tsv) e o [inventário histórico de plugins](arquivo/Plugins_disponiveis_2026-11-25.md). O aceite aponta para a captura original no commit que a contém.

## Conferência adicional e divergências decididas

[EXECUTADO] A matriz reproduzível compara também hashes, trechos literais, chamadas, referências por linha, entradas de scripts e comandos npm contra o Git na mesma revisão. Resultados sobre um arquivo existir não atestam que a operação de negócio funcionou. A matriz de comportamento mantém a evidência específica e os limites de cada jornada.

| Seção afetada | Divergência encontrada | Decisão e evidência atual |
|---|---|---|
| API, fluxo de solicitação | O README indicava PATCH na rota da lista. | Separar consulta da decisão em PATCH no recurso identificado. [LIDO PlatformRequestController.java:48](../Backend/src/main/java/br/com/fooddelivery/platform/PlatformRequestController.java#L48) |
| Autenticação, limites | O texto atribuía toda a cota ao IP e descartava qualquer cabeçalho. | Documentar a identidade, a cota por origem e o proxy de confiança. [LIDO AuthenticationRateLimitFilter.java:111](../Backend/src/main/java/br/com/fooddelivery/config/AuthenticationRateLimitFilter.java#L111) |
| Backup e banco | O manual enviava ao relatório de engenharia superado e usava caminhos de scripts dependentes do diretório de execução. | Informar caminhos a partir da raiz e apontar ao [roteiro de recuperação](Recuperacao_e_banco_de_producao.md). |
| Repasse | A referência apontava para além do fim da classe. | Citar o registro do comprovante. [LIDO CourierPayout.java:26](../Backend/src/main/java/br/com/fooddelivery/finance/CourierPayout.java#L26) |
| Contagens e tipos | A documentação de modelo não descrevia o banco até a migração corrente. | Conferir o [catálogo extraído](Catalogo_PostgreSQL.md) e o [inventário por variante](Inventario_Interfaces_e_Dados.md#migrações-por-variante). |

[NÃO VERIFICADO] Resultados externos registrados no passado e afirmações livres sem evidência independente continuam identificados como tal. O relatório de contagens estruturais e o gabarito da autoria não medem compreensão de um leitor independente.

[EXECUTADO] Na base auditada, catorze hashes de arquivos, treze referências textuais a chamadas e uma linha do JavaScript divergiam da árvore. Para cada ocorrência dessas famílias, a decisão é ATUALIZAR pela extração da revisão em uso. Os destinos dependentes da máquina foram substituídos por links relativos. O TSV identifica cada ocorrência separadamente. As pastas e os arquivos privados criados na execução são conferidos pelas declarações que os geram.

## Anexos preservados

[EXECUTADO] As somas SHA-256 dos anexos históricos são distintas. O agrupamento por ensaio identifica as capturas e os dados associados que permitem revisar o recorte original.

### Evidencias_2026-11-04

- [01-admin-loja-360.png](Evidencias_2026-11-04/01-admin-loja-360.png)
- [02-cliente-reserva-360.png](Evidencias_2026-11-04/02-cliente-reserva-360.png)
- [03-vendedor-edicao-360.png](Evidencias_2026-11-04/03-vendedor-edicao-360.png)
- [04-vendedor-dados-1440.png](Evidencias_2026-11-04/04-vendedor-dados-1440.png)
- [05-vendedor-remocao-1440.png](Evidencias_2026-11-04/05-vendedor-remocao-1440.png)
- [06-entregador-320.png](Evidencias_2026-11-04/06-entregador-320.png)
- [07-cliente-compra-360.png](Evidencias_2026-11-04/07-cliente-compra-360.png)
- [resultados.json](Evidencias_2026-11-04/resultados.json)

### Evidencias_capas_2026-11-04

- [01-aprovacao-desktop.png](Evidencias_capas_2026-11-04/01-aprovacao-desktop.png)
- [02-capa-publicada.png](Evidencias_capas_2026-11-04/02-capa-publicada.png)
- [03-capa-celular.png](Evidencias_capas_2026-11-04/03-capa-celular.png)

### Evidencias_carregamento_2026-11-07

- [admin-desktop.png](Evidencias_carregamento_2026-11-07/admin-desktop.png)
- [admin-mobile.png](Evidencias_carregamento_2026-11-07/admin-mobile.png)
- [falha-consulta.png](Evidencias_carregamento_2026-11-07/falha-consulta.png)

### Evidencias_homologacao_publicada_2026-11-05

- [acesso-homologacao-local.jpg](Evidencias_homologacao_publicada_2026-11-05/acesso-homologacao-local.jpg)
- [admin-publicado-acesso-confirmado.jpg](Evidencias_homologacao_publicada_2026-11-05/admin-publicado-acesso-confirmado.jpg)
- [catalogo-local-celular.jpg](Evidencias_homologacao_publicada_2026-11-05/catalogo-local-celular.jpg)
- [chamado-encerrado-manual-publicado.jpg](Evidencias_homologacao_publicada_2026-11-05/chamado-encerrado-manual-publicado.jpg)
- [chamados-admin-local-celular.jpg](Evidencias_homologacao_publicada_2026-11-05/chamados-admin-local-celular.jpg)
- [checkout-recusa-repeticao-publicado.jpg](Evidencias_homologacao_publicada_2026-11-05/checkout-recusa-repeticao-publicado.jpg)
- [entrega-aceita-corrigida-publicado.jpg](Evidencias_homologacao_publicada_2026-11-05/entrega-aceita-corrigida-publicado.jpg)
- [entrega-concluida-privacidade-publicado.jpg](Evidencias_homologacao_publicada_2026-11-05/entrega-concluida-privacidade-publicado.jpg)
- [entrega-concluida-privacidade-publicado.txt](Evidencias_homologacao_publicada_2026-11-05/entrega-concluida-privacidade-publicado.txt)
- [entregador-publicado-acesso-confirmado.jpg](Evidencias_homologacao_publicada_2026-11-05/entregador-publicado-acesso-confirmado.jpg)
- [estoque-reposto-manual-publicado.jpg](Evidencias_homologacao_publicada_2026-11-05/estoque-reposto-manual-publicado.jpg)
- [financeiro-credito-entrega-publicado.txt](Evidencias_homologacao_publicada_2026-11-05/financeiro-credito-entrega-publicado.txt)
- [financeiro-entregador-local-celular.jpg](Evidencias_homologacao_publicada_2026-11-05/financeiro-entregador-local-celular.jpg)
- [oferta-aceite-bloqueado-publicado.jpg](Evidencias_homologacao_publicada_2026-11-05/oferta-aceite-bloqueado-publicado.jpg)
- [pedido-entregue-comprador-publicado.jpg](Evidencias_homologacao_publicada_2026-11-05/pedido-entregue-comprador-publicado.jpg)
- [pedido-entregue-comprador-publicado.txt](Evidencias_homologacao_publicada_2026-11-05/pedido-entregue-comprador-publicado.txt)
- [reservas-local-celular.jpg](Evidencias_homologacao_publicada_2026-11-05/reservas-local-celular.jpg)
- [resposta-suporte-cliente-publicado.jpg](Evidencias_homologacao_publicada_2026-11-05/resposta-suporte-cliente-publicado.jpg)
- [resultado-api-publicacao-atualizada.json](Evidencias_homologacao_publicada_2026-11-05/resultado-api-publicacao-atualizada.json)
- [resultado-api.json](Evidencias_homologacao_publicada_2026-11-05/resultado-api.json)
- [resultado-jornadas-isoladas.txt](Evidencias_homologacao_publicada_2026-11-05/resultado-jornadas-isoladas.txt)
- [suporte-rotulo-admin-corrigido-publicado.txt](Evidencias_homologacao_publicada_2026-11-05/suporte-rotulo-admin-corrigido-publicado.txt)
- [suporte-rotulo-cliente-corrigido-publicado.jpg](Evidencias_homologacao_publicada_2026-11-05/suporte-rotulo-cliente-corrigido-publicado.jpg)

### Evidencias_horarios_2026-11-05

- [editor-desktop.png](Evidencias_horarios_2026-11-05/editor-desktop.png)
- [editor-mobile.png](Evidencias_horarios_2026-11-05/editor-mobile.png)
- [reserva-cancelada.png](Evidencias_horarios_2026-11-05/reserva-cancelada.png)
- [turnos-mobile.png](Evidencias_horarios_2026-11-05/turnos-mobile.png)

### Evidencias_mapas_2026-11-05

- [01-mapa-cliente.png](Evidencias_mapas_2026-11-05/01-mapa-cliente.png)
- [02-mapa-celular.png](Evidencias_mapas_2026-11-05/02-mapa-celular.png)

### Evidencias_modularizacao_2026-11-14

- [admin-celular.jpg](Evidencias_modularizacao_2026-11-14/admin-celular.jpg)
- [admin-desktop.jpg](Evidencias_modularizacao_2026-11-14/admin-desktop.jpg)
- [resultados.txt](Evidencias_modularizacao_2026-11-14/resultados.txt)

[LIDO backup-db.sh:13] A comparação adicional encontrou quatro instruções operacionais desatualizadas. O contador compartilhado já existe no PostgreSQL. O dump aceita seleção de schema. A duração do script de restauração cobre uma parte do RTO até o aceite. As chaves de sessão, configuração e tokens têm finalidades distintas. Os guias de [arquitetura](Arquitetura_e_operacao.md), [persistência](Persistencia_gratuita.md) e [recuperação](Recuperacao_e_banco_de_producao.md) identificam as fontes de cada correção.
