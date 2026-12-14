---
status: atual
verificado_em: '2026-12-14'
commit: 59df058f15f60c753453fd2218fba1d5b4428619
fontes: ["scripts/auditar_docs.py", "scripts/docs/auditoria_estrutural.py", "scripts/docs/referencia_detalhada.py", "scripts/verificar_docs.py", "scripts/test_verificar_docs.py", "scripts/revisar_docs.py", "scripts/docs/pareceres.tsv", "scripts/docs/contextos.tsv"]
---

# Auditoria documental

[EXECUTADO] Base recuperável `381a14b562cc7c15d9e0e17acaa7a82ba077487b`. A consulta `git ls-files '*.md'` encontrou 39 documentos. O inventário inclui sete diretórios de evidência e 46 anexos rastreados.

## Matriz por seção e linha

[EXECUTADO] A tabela resume os documentos de `381a14b`. Cada linha da planilha detalhada informa documento, seção, número de linha, referência recuperável, método, resultado e destino. As contagens medem verificações sobre a base antiga. Uma função deslocada pode gerar várias divergências. As somas desta tabela excluem os registros de presença de pastas e anexos.

[LIDO auditar_docs.py:76] Para localizar uma afirmação, abra `auditoria.tsv` do [artefato da mesma revisão](Testes_e_operacao.md#como-reproduzir-o-job-de-documentação). Filtre por documento, seção e resultado. O identificador aponta para a linha original, sem copiar eventuais dados da estação. Por exemplo, consulte a linha 733 com o segundo comando abaixo. Para reproduzir a planilha, use a raiz do projeto, o histórico Git completo e um ambiente Python isolado com as [dependências fixadas](../scripts/reference-requirements.txt).

```sh
python3 scripts/auditar_docs.py > auditoria.tsv
git show 381a14b:Documentacao/Inventario_Interfaces_e_Dados.md | sed -n '733p'
python3 scripts/auditar_docs.py --resumo auditoria.tsv
```

[EXECUTADO] A antiga entrada de `receive` indicava a linha 31, que é um campo. O mapeamento começa na [linha 36](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoWebhookController.java#L36). Outro exemplo é o seletor `data-accepted`, apontado na linha 819 da versão auditada e encontrado na [linha 806](../Frontend/src/main.js#L806). Ambas as decisões são atualizar as referências por extração.

[LIDO auditoria_estrutural.py:74] A análise usa a árvore sintática dos arquivos do próprio commit. Confere assinatura, nome, linha e chamadas da função. Para condições, retornos e efeitos, procura o trecho no corpo indicado, que inclui funções internas. Quando a função já não está naquela linha, também divergem os trechos atribuídos à posição antiga. Uma coincidência textual não demonstra execução nem o motivo de uma decisão.

[EXECUTADO] A coluna “Sem prova automática” preserva a classificação inicial. Todas as ocorrências dessa coluna têm um [parecer complementar](#revisão-dos-registros-sem-prova-automática). Para saber se uma afirmação se sustenta, consulte o parecer junto com a linha original.

| Documento na base | Confere | Diverge | Sem prova automática | Destino |
|---|---:|---:|---:|---|
| `381a14b:.github/pull_request_template.md` | 1 | 0 | 4 | ATUALIZAR |
| `381a14b:Backend/README.md` | 21 | 0 | 64 | ATUALIZAR |
| `381a14b:Documentacao/Acoes_do_Dono.md` | 2 | 0 | 9 | ATUALIZAR |
| `381a14b:Documentacao/Arquitetura_e_operacao.md` | 12 | 0 | 49 | ATUALIZAR |
| `381a14b:Documentacao/Ativacao_persistencia_2026-11-16.md` | 5 | 0 | 25 | ARQUIVAR |
| `381a14b:Documentacao/Auditoria_Documental.md` | 1 | 0 | 13 | ATUALIZAR |
| `381a14b:Documentacao/Capas_das_lojas.md` | 7 | 0 | 46 | ATUALIZAR |
| `381a14b:Documentacao/Carregamento_e_recuperacao.md` | 5 | 0 | 27 | ATUALIZAR |
| `381a14b:Documentacao/Chat_e_listas_administrativas.md` | 3 | 0 | 28 | ATUALIZAR |
| `381a14b:Documentacao/Definicoes_administrativas.md` | 2 | 0 | 33 | ATUALIZAR |
| `381a14b:Documentacao/Engenharia_e_avaliacao.md` | 7 | 0 | 106 | ARQUIVAR |
| `381a14b:Documentacao/Fase4_banco.md` | 1 | 0 | 61 | ARQUIVAR |
| `381a14b:Documentacao/Fidelidade_da_homologacao.md` | 2 | 0 | 34 | ATUALIZAR |
| `381a14b:Documentacao/Funcionamento_e_reservas.md` | 2 | 0 | 57 | ATUALIZAR |
| `381a14b:Documentacao/Guia_de_atividades.md` | 4 | 0 | 67 | ATUALIZAR |
| `381a14b:Documentacao/Homologacao_sem_dados_reais.md` | 13 | 0 | 39 | ATUALIZAR |
| `381a14b:Documentacao/Inventario_Interfaces_e_Dados.md` | 1046 | 539 | 10 | ATUALIZAR |
| `381a14b:Documentacao/LEIA_PRIMEIRO_REVISAO.md` | 18 | 0 | 25 | FUNDIR |
| `381a14b:Documentacao/Mapa_e_atendimento_das_lojas.md` | 8 | 0 | 57 | ATUALIZAR |
| `381a14b:Documentacao/Modelo_de_Dados.md` | 23 | 1 | 103 | ATUALIZAR |
| `381a14b:Documentacao/Modularizacao_e_validacao_2026-11-14.md` | 6 | 0 | 30 | ARQUIVAR |
| `381a14b:Documentacao/Persistencia_gratuita.md` | 10 | 0 | 49 | ATUALIZAR |
| `381a14b:Documentacao/Plano_de_conclusao.md` | 8 | 0 | 29 | ARQUIVAR |
| `381a14b:Documentacao/Prontidao_Producao.md` | 6 | 0 | 21 | ATUALIZAR |
| `381a14b:Documentacao/Publicacao_e_verificacoes_de_seguranca.md` | 4 | 0 | 34 | ATUALIZAR |
| `381a14b:Documentacao/Publicacao_gratuita_de_homologacao.md` | 6 | 0 | 63 | ATUALIZAR |
| `381a14b:Documentacao/Publicacao_persistente_2026-11-17.md` | 1 | 0 | 31 | ARQUIVAR |
| `381a14b:Documentacao/Recuperacao_e_banco_de_producao.md` | 8 | 0 | 52 | ATUALIZAR |
| `381a14b:Documentacao/Referencia_Backend.md` | 11123 | 1668 | 2731 | ATUALIZAR |
| `381a14b:Documentacao/Referencia_Frontend.md` | 10285 | 3060 | 2173 | ATUALIZAR |
| `381a14b:Documentacao/Validacao_2026-11-04.md` | 14 | 0 | 95 | ARQUIVAR |
| `381a14b:Documentacao/Validacao_homologacao_publicada_2026-11-05.md` | 5 | 0 | 58 | ARQUIVAR |
| `381a14b:Documentacao/Validacao_manual_complementar_2026-11-06.md` | 5 | 0 | 35 | ARQUIVAR |
| `381a14b:Documentacao/_projeto_claude/Visao_e_Especificacao_do_Produto.md` | 79 | 0 | 42 | ATUALIZAR |
| `381a14b:Documentacao/adr/0001-piloto.md` | 1 | 0 | 14 | ATUALIZAR |
| `381a14b:Documentacao/adr/0002-java21-boot4.md` | 1 | 0 | 5 | ATUALIZAR |
| `381a14b:Frontend/README.md` | 2 | 0 | 17 | ATUALIZAR |
| `381a14b:README.md` | 19 | 0 | 17 | ATUALIZAR |
| `381a14b:SECURITY.md` | 1 | 0 | 2 | ATUALIZAR |
| **Total** | 22767 | 5268 | 6355 | |

## Revisão dos registros sem prova automática

[EXECUTADO] Em 14/12/2026, o cruzamento de `auditoria.tsv` com os [pareceres de prosa](../scripts/docs/pareceres.tsv), os [contextos do gerador](../scripts/docs/contextos.tsv) e as árvores sintáticas gerou a tabela abaixo. O artefato `documentacao-contratos` contém a planilha `revisao_semantica.tsv`. Filtre por documento, linha e verificação original. Em `Modelo_de_Dados.md`, a linha 47 tem duas avaliações, uma da descrição e outra da [tabela do Flyway](Catalogo_PostgreSQL.md#publicflyway_schema_history).

| Parecer | Registros |
|---|---:|
| CONFERE | 559 |
| CONTEXTO | 1921 |
| DIVERGE | 1017 |
| ESTRUTURA | 70 |
| MODELO | 1867 |
| ORIENTAÇÃO | 228 |
| PARCIAL | 319 |
| RETRATO | 363 |
| SEM COMPROVAÇÃO | 11 |
| **Total revisado** | **6355** |

[LIDO revisar_docs.py:57] A chave da revisão é o endereço da afirmação junto com o método original. A conferência recusa uma omissão, repetição ou troca dessa sequência. Cada linha de saída traz o SHA-256 do texto UTF-8 sem a quebra de linha, destino do documento, fundamento e referências no formato `commit:arquivo:linha`. O original é recuperável no commit indicado no topo. As fontes de comparação pertencem a `b61ac77ff4bca28f418053954d824e8b6863e70a`. Para reproduzir a segunda etapa depois da extração da matriz, execute na raiz do projeto:

```sh
python3 scripts/revisar_docs.py auditoria.tsv revisao_semantica.tsv
```

[LIDO revisar_docs.py:109] A revisão é por ocorrência e por grupos com fundamento comum. Na prosa, cada grupo enumera explicitamente as linhas abrangidas. Nas referências geradas, a análise separa o texto escolhido pelo nome da função do texto repetido por pacote. **MODELO** indica uma fórmula que deve sair da explicação da função. **CONTEXTO** remete uma regra geral ao guia da área. Nenhum dos dois serve como justificativa de projeto.

[EXECUTADO] **CONFERE** mantém o ponto descrito dentro do alcance das fontes. **DIVERGE** manda corrigir a afirmação, substituir a referência deslocada ou distinguir o requisito do comportamento entregue. **PARCIAL** conserva somente a parte sustentada. **ORIENTAÇÃO** identifica proposta ou procedimento. **ESTRUTURA** identifica cabeçalhos e separadores. O destino do documento continua independente do parecer da linha. Um erro no arquivo histórico não altera o registro da época.

[NÃO VERIFICADO] **RETRATO** identifica uma medição ou declaração datada que não foi repetida nesta revisão. **SEM COMPROVAÇÃO** identifica uma afirmação externa sem confirmação suficiente. A contagem de pareceres mede cobertura editorial. Não é uma contagem de testes nem de defeitos da aplicação.

[EXECUTADO] A leitura encontrou explicações obsoletas ainda nos guias de [administração](Definicoes_administrativas.md#credenciais-das-integrações), [agenda](Funcionamento_e_reservas.md), [demonstração](Homologacao_sem_dados_reais.md), [modelo](Modelo_de_Dados.md) e [backup](Recuperacao_e_banco_de_producao.md). A orientação atual diferencia alteração de valores e criação de chaves, seleção de profissional e recurso da loja, saldo e transferência externa, comissão e frete, dados cifrados e chaves de leitura.

## Reconciliação

[EXECUTADO] O guia de publicação misturava a entrada da demonstração descartável com o piloto que usa Caddy. Os resultados de inicialização e as verificações de 05/11 foram [arquivados](arquivo/Inicializacao_e_verificacoes_2026-11-05.md) com os limites da época. Os originais são recuperáveis em `cc14dc81ae1202ccaa277dee0385fd815fc88ade`, nos arquivos `Documentacao/Publicacao_e_verificacoes_de_seguranca.md` e `Documentacao/Publicacao_gratuita_de_homologacao.md`. Os dois guias continuam nos mesmos endereços.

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
| Engenharia_e_avaliacao.md | Parecer ligado à revisão anterior, com limites de ensaio e achados | ARQUIVAR |
| Fase4_banco.md | Medições do banco vinculadas à data da coleta | ARQUIVAR |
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

[EXECUTADO] Na base auditada, catorze hashes de arquivos, treze referências textuais a chamadas e uma linha do JavaScript divergiam da árvore. Para cada ocorrência dessas famílias, a decisão é ATUALIZAR pela extração da revisão em uso. A mesma decisão se aplica a totais agregados, assinaturas, seletores, trechos de função, enumerações e apontamentos de versão que divergiram na conferência por função. Os destinos dependentes da máquina foram substituídos por links relativos. O TSV identifica cada ocorrência separadamente. As pastas e os arquivos privados criados na execução são conferidos pelas declarações que os geram.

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
