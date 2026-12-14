---
status: rascunho
verificado_em: '2026-12-14'
commit: 07a0801181cdf12739382990bdaacbf27edfa21b
fontes: ["Documentacao/Jornadas.md", "Documentacao/Testes_e_operacao.md", "Backend/src/main/java/br/com/fooddelivery/"]
---

# Perguntas para conferir a leitura

[NÃO VERIFICADO] A leitura independente ainda não foi executada. Este gabarito foi conferido pela autoria com os guias e o código. Ele permite repetir o ensaio com as perguntas na ordem original. A pontuação fica em aberto.

## 1. O que acontece quando o webhook do Mercado Pago chega duplicado?

[LIDO PaymentService.java:19] A API consulta a transação e lê o estado do pagamento local. Se já está pago, em estorno ou estornado, a confirmação sai antes de repetir a alteração ou avisar o comprador de novo. [Guia, linha 16](Jornadas.md#L16) · [Implementação, linha 19](../Backend/src/main/java/br/com/fooddelivery/payments/PaymentService.java#L19).

## 2. Onde e como se calcula a comissão do marketplace?

[LIDO MercadoPagoCheckoutService.java:60] Ao criar a preferência, multiplica-se o valor em centavos pelos pontos-base da loja e divide-se por dez mil com HALF_UP e escala dois. O resultado é convertido de centavos para reais no campo marketplace_fee. [Guia, linha 14](Jornadas.md#L14) · [Implementação, linha 60](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoCheckoutService.java#L60).

## 3. Onde se calcula a taxa de entrega e por que ela é congelada no pedido?

[LIDO OrderService.java:28] O pedido de delivery recebe a taxa da loja naquele momento. Retirada recebe zero. [INFERIDO] Assim é possível explicar o total histórico se o vendedor alterar a taxa. [Guia, linha 14](Jornadas.md#L14) · [Implementação, linha 28](../Backend/src/main/java/br/com/fooddelivery/orders/OrderService.java#L28).

## 4. Quem pode cancelar um pedido já pago e o que acontece com o dinheiro?

[LIDO OrderService.java:75] O comprador pede o cancelamento e o vendedor da loja decide. O vendedor também pode encerrar um pedido nas transições permitidas. Uma entrega já coletada impede o cancelamento comum. A aceitação repõe estoque e inicia o estorno integral. [Guia, linha 21](Jornadas.md#L21) · [Implementação, linha 75](../Backend/src/main/java/br/com/fooddelivery/orders/OrderService.java#L75).

## 5. Como o estoque é reservado, liberado e reposto?

[LIDO OrderService.java:40] A criação reserva unidades em transação. O cancelamento antes do pagamento, a recusa ou o cancelamento da loja e a expiração repõem as quantidades das linhas. [Guia, linha 13](Jornadas.md#L13) · [Implementação, linha 40](../Backend/src/main/java/br/com/fooddelivery/orders/OrderService.java#L40).

## 6. Como duas reservas simultâneas para o mesmo horário são impedidas?

[LIDO ReservationController.java:84] A criação bloqueia a loja, confere sobreposição no profissional ou recurso e grava reserva e slot juntos. A chave única protege também horários de início idênticos. [Guia, linha 28](Jornadas.md#L28) · [Implementação, linha 84](../Backend/src/main/java/br/com/fooddelivery/reservations/ReservationController.java#L84).

## 7. Como um entregador é atribuído a uma entrega sem duas pessoas pegarem a mesma?

[LIDO DeliveryRepository.java:10] Uma atualização condicional só atribui a tarefa se estiver ofertada e com o entregador vazio. O número de linhas alteradas distingue o vencedor. [Guia, linha 34](Jornadas.md#L34) · [Implementação, linha 10](../Backend/src/main/java/br/com/fooddelivery/delivery/DeliveryRepository.java#L10).

## 8. O que acontece quando o estorno falha ou excede as tentativas?

[LIDO MercadoPagoRefundService.java:107] A chave de idempotência é reutilizada nas retentativas. Rejeições que exigem intervenção seguem para revisão. Falhas ambíguas entram em revisão após a oitava tentativa. O pagamento permanece sujeito à confirmação do provedor. [Guia, linha 23](Jornadas.md#L23) · [Implementação, linha 107](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoRefundService.java#L107).

## 9. Quando e como o checkout expira?

[LIDO UnpaidCheckoutExpirationJob.java:30] O limite é quinze minutos desde a criação da operação. A varredura periódica ignora pagamentos já aprovados no banco. Para os vencidos em espera, encerra a operação e libera estoque ou horário. [Guia, linha 17](Jornadas.md#L17) · [Implementação, linha 30](../Backend/src/main/java/br/com/fooddelivery/payments/UnpaidCheckoutExpirationJob.java#L30).

## 10. Como uma conta suspensa perde acesso imediatamente, mesmo com token válido?

[LIDO SecurityConfig.java:87] Na autenticação, o servidor carrega a conta e verifica a atividade e a versão de credencial do token. A suspensão bloqueia a requisição seguinte. [Guia, linha 40](Jornadas.md#L40) · [Implementação, linha 87](../Backend/src/main/java/br/com/fooddelivery/config/SecurityConfig.java#L87).

## 11. Como funciona o limite de tentativas de login e de onde vem o IP do cliente?

[LIDO AuthenticationRateLimitFilter.java:56] Quando a identidade é reconhecida, o login tem dez tentativas em quinze minutos e uma cota dez vezes maior por origem. Uma resposta de sucesso devolve os créditos. Sem identidade, o filtro usa a origem como chave. Só conexões por loopback podem fornecer o cabeçalho configurado com um endereço literal válido. Caso contrário, vale o endereço da conexão. [Guia, linha 41](Jornadas.md#L41) · [Implementação, linha 56](../Backend/src/main/java/br/com/fooddelivery/config/AuthenticationRateLimitFilter.java#L56) · [Cotas e devolução](../Backend/src/main/java/br/com/fooddelivery/config/AuthenticationRateLimitFilter.java#L114-L136) · [Janela de login](../Backend/src/main/java/br/com/fooddelivery/config/AuthenticationRateLimitFilter.java#L185).

## 12. Como uma capa de loja é enviada, moderada e publicada?

[LIDO StoreAssetController.java:72] O vendedor envia a imagem normalizada. A API verifica acesso, conteúdo e dimensões e registra a submissão. A aprovação administrativa promove a imagem. A recusa preserva a capa publicada. [Guia, linha 46](Jornadas.md#L46) · [Implementação, linha 72](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreAssetController.java#L72).

## 13. Como funciona o MFA do administrador?

[LIDO AdminMfaService.java:24] O administrador confirma senha e TOTP na ativação. A semente é cifrada e os códigos de recuperação ficam em hash. O servidor impede reutilizar o contador TOTP e consome o código de recuperação utilizado. [Guia, linha 42](Jornadas.md#L42) · [Implementação, linha 24](../Backend/src/main/java/br/com/fooddelivery/identity/AdminMfaService.java#L24).

## 14. Onde ficam os segredos e como são criptografados?

[LIDO PrivateCipher.java:15] O servidor recebe as chaves mestras fora do banco. Configurações privadas usam AES-GCM, nonce aleatório e contexto autenticado. Os tokens de pagamento usam uma chave separada. [Guia, linha 47](Jornadas.md#L47) · [Implementação, linha 15](../Backend/src/main/java/br/com/fooddelivery/settings/PrivateCipher.java#L15).

## 15. Como se faz backup e restauração, e o que NÃO está no backup?

[LIDO restore-offsite.sh:53] Confira a soma de verificação e decifre o pacote. Restaure o banco em destino isolado. Defina `RESTORE_FILES_DIR` para extrair as capas e envie os arquivos ao armazenamento do ambiente restaurado. Confirme o último registro e a leitura das capas. A identidade age, JWT_SECRET e chaves de configurações e tokens requerem guarda separada. Meça idade do dado recuperado e duração da recuperação. [Guia, linha 29](Testes_e_operacao.md#L29) · [Implementação, linha 53](../Backend/scripts/restore-offsite.sh#L53).

## 16. Por que a migração V9 tem duas variantes e como se testa a equivalência?

[LIDO V9MigrationEquivalenceIT.java:12] As variantes aplicam DDL adequado ao H2 e ao PostgreSQL. O teste compara as colunas e exercita restrições nas duas implementações. [Guia, linha 23](Testes_e_operacao.md#L23) · [Implementação, linha 12](../Backend/src/test/java/br/com/fooddelivery/V9MigrationEquivalenceIT.java#L12).

## 17. Como rodar cada suíte de testes e o que cada uma cobre?

[LIDO quality.yml:16] O guia lista Maven para o backend, npm para o frontend, os ensaios PostgreSQL 16/17, o teste age de backup, o teste do contêiner e as jornadas fictícias. Cada linha identifica o que aquele resultado demonstra. [Guia, linha 14](Testes_e_operacao.md#L14) · [Implementação, linha 16](../.github/workflows/quality.yml#L16).

## 18. Como criar uma nova migração com segurança?

[LIDO application.yml:96] Acrescente uma versão superior à última aplicada, em SQL comum ou específico do banco. Preserve o checksum das versões já aplicadas, verifique migração e compatibilidade nos dois bancos e confira o catálogo regenerado. [Guia, linha 23](Testes_e_operacao.md#L23) · [Implementação, linha 96](../Backend/src/main/resources/application.yml#L96).

## 19. Como funciona a venda por WhatsApp?

[LIDO WhatsAppCommerce.java:55] Com número vinculado e verificado, o cliente seleciona a loja, consulta o catálogo e adiciona itens. FINALIZAR gera uma cotação curta. CONFIRMAR com o código verifica validade e preço e cria o pedido. O pagamento segue pelo checkout. [Guia, linha 52](Jornadas.md#L52) · [Implementação, linha 55](../Backend/src/main/java/br/com/fooddelivery/whatsapp/WhatsAppCommerce.java#L55).

## 20. Como o repasse ao entregador é calculado, solicitado e aprovado?

[LIDO CourierFinanceService.java:37] A remuneração fixa é copiada à tarefa e a entrega concluída gera um único crédito. O entregador verifica identidade e saldo ao pedir repasse. A administração aprova ou recusa e registra o comprovante da transferência externa. [Guia, linha 35](Jornadas.md#L35) · [Implementação, linha 37](../Backend/src/main/java/br/com/fooddelivery/finance/CourierFinanceService.java#L37).
