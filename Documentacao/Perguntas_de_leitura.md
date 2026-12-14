---
status: rascunho
verificado_em: '2026-12-13'
commit: 5ffde8c6a0f5ff59464c9f2547c54cb087294e28
fontes: ["Documentacao/Jornadas.md", "Documentacao/Testes_e_operacao.md", "Backend/src/main/java/br/com/fooddelivery/"]
---

# Perguntas para conferir a leitura

[NÃO VERIFICADO] A leitura independente ainda não foi executada. Este gabarito foi conferido pela autoria com os guias e o código. Ele permite repetir o ensaio com as perguntas na ordem original. A pontuação fica em aberto.

## 1. O que acontece com o webhook duplicado?

[LIDO] A API consulta a transação e lê o estado do pagamento local. Se já está pago, em estorno ou estornado, a confirmação sai antes de repetir a alteração ou avisar o comprador de novo. [Guia, linha 16](Jornadas.md#L16) · [Implementação, linha 18](../Backend/src/main/java/br/com/fooddelivery/payments/PaymentService.java#L18).

## 2. Como se calcula a comissão?

[LIDO] Ao criar a preferência, multiplica-se o valor em centavos pelos pontos-base da loja e divide-se por dez mil com HALF_UP e escala dois. O resultado é convertido de centavos para reais no campo marketplace_fee. [Guia, linha 14](Jornadas.md#L14) · [Implementação, linha 60](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoCheckoutService.java#L60).

## 3. Quando se fixa a taxa de entrega?

[LIDO] O pedido de delivery recebe a taxa da loja naquele momento. Retirada recebe zero. O preço histórico continua explicável se a loja mudar a taxa depois. Esta última frase é uma interpretação do motivo. [Guia, linha 14](Jornadas.md#L14) · [Implementação, linha 28](../Backend/src/main/java/br/com/fooddelivery/orders/OrderService.java#L28).

## 4. Quem cancela o pedido pago?

[LIDO] O comprador pede o cancelamento e o vendedor da loja decide. O vendedor também pode encerrar um pedido nas transições permitidas. Uma entrega já coletada impede o cancelamento comum. A aceitação repõe estoque e inicia o estorno integral. [Guia, linha 21](Jornadas.md#L21) · [Implementação, linha 75](../Backend/src/main/java/br/com/fooddelivery/orders/OrderService.java#L75).

## 5. Quando o estoque fica disponível?

[LIDO] A criação reserva unidades em transação. O cancelamento antes do pagamento, a recusa ou o cancelamento da loja e a expiração repõem as quantidades das linhas. [Guia, linha 13](Jornadas.md#L13) · [Implementação, linha 38](../Backend/src/main/java/br/com/fooddelivery/orders/OrderService.java#L38).

## 6. Como se evita reservar duas vezes o mesmo intervalo?

[LIDO] A criação bloqueia a loja, confere sobreposição no profissional ou recurso e grava reserva e slot juntos. A chave única protege também horários de início idênticos. [Guia, linha 28](Jornadas.md#L28) · [Implementação, linha 84](../Backend/src/main/java/br/com/fooddelivery/reservations/ReservationController.java#L84).

## 7. Como se resolve a disputa entre entregadores?

[LIDO] Uma atualização condicional só atribui a tarefa se estiver ofertada e com o entregador vazio. O número de linhas alteradas distingue o vencedor. [Guia, linha 34](Jornadas.md#L34) · [Implementação, linha 10](../Backend/src/main/java/br/com/fooddelivery/delivery/DeliveryRepository.java#L10).

## 8. O que acontece se o estorno falha?

[LIDO] A chave de idempotência é reutilizada nas retentativas. Rejeições que exigem intervenção seguem para revisão. Falhas ambíguas entram em revisão após a oitava tentativa. O pagamento permanece sujeito à confirmação do provedor. [Guia, linha 23](Jornadas.md#L23) · [Implementação, linha 107](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoRefundService.java#L107).

## 9. Quando expira o checkout?

[LIDO] O limite é quinze minutos desde a criação da operação. A varredura periódica ignora pagamentos já aprovados no banco. Para os vencidos em espera, encerra a operação e libera estoque ou horário. [Guia, linha 17](Jornadas.md#L17) · [Implementação, linha 29](../Backend/src/main/java/br/com/fooddelivery/payments/UnpaidCheckoutExpirationJob.java#L29).

## 10. Como a suspensão invalida um token?

[LIDO] Na autenticação, o servidor carrega a conta e verifica a atividade e a versão de credencial do token. A suspensão bloqueia a requisição seguinte. [Guia, linha 40](Jornadas.md#L40) · [Implementação, linha 87](../Backend/src/main/java/br/com/fooddelivery/config/SecurityConfig.java#L87).

## 11. Como são contadas as tentativas e escolhido o endereço?

[LIDO] No login são dez tentativas por identidade em quinze minutos, com limite adicional por origem. Só conexões por loopback podem fornecer o cabeçalho configurado com um endereço literal válido. Caso contrário, vale o endereço da conexão. [Guia, linha 41](Jornadas.md#L41) · [Implementação, linha 56](../Backend/src/main/java/br/com/fooddelivery/config/AuthenticationRateLimitFilter.java#L56).

## 12. Como se publica uma capa?

[LIDO] O vendedor envia a imagem normalizada. A API verifica acesso, conteúdo e dimensões e registra a submissão. A aprovação administrativa promove a imagem. A recusa preserva a capa publicada. [Guia, linha 46](Jornadas.md#L46) · [Implementação, linha 72](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreAssetController.java#L72).

## 13. Como funciona o segundo fator do administrador?

[LIDO] O administrador confirma senha e TOTP na ativação. A semente é cifrada e os códigos de recuperação ficam em hash. O servidor impede reutilizar o contador TOTP e consome o código de recuperação utilizado. [Guia, linha 42](Jornadas.md#L42) · [Implementação, linha 24](../Backend/src/main/java/br/com/fooddelivery/identity/AdminMfaService.java#L24).

## 14. Onde são protegidos os segredos?

[LIDO] O servidor recebe as chaves mestras fora do banco. Configurações privadas usam AES-GCM, nonce aleatório e contexto autenticado. Os tokens de pagamento usam uma chave separada. [Guia, linha 47](Jornadas.md#L47) · [Implementação, linha 15](../Backend/src/main/java/br/com/fooddelivery/settings/PrivateCipher.java#L15).

## 15. O que o backup permite restaurar?

[LIDO] Restaure o dump e as imagens incluídas em destino isolado. Confirme o último registro e a leitura das capas. A identidade age, JWT_SECRET e chaves de configurações e tokens requerem guarda separada. Meça idade do dado recuperado e duração da recuperação. [Guia, linha 29](Testes_e_operacao.md#L29) · [Implementação, linha 1](../Backend/scripts/restore-offsite.sh#L1).

## 16. Por que existem duas V9?

[LIDO] As variantes aplicam DDL adequado ao H2 e ao PostgreSQL; o teste compara as colunas e exercita restrições nas duas implementações. [Guia, linha 23](Testes_e_operacao.md#L23) · [Implementação, linha 12](../Backend/src/test/java/br/com/fooddelivery/V9MigrationEquivalenceIT.java#L12).

## 17. Como rodar as suítes?

[LIDO] O guia lista Maven para o backend, npm para o frontend, os ensaios PostgreSQL 16/17, o teste age de backup, o teste do contêiner e as jornadas fictícias. Cada linha identifica o que aquele resultado demonstra. [Guia, linha 14](Testes_e_operacao.md#L14) · [Implementação, linha 1](../.github/workflows/quality.yml#L1).

## 18. Como criar uma migração?

[LIDO] Acrescente uma versão superior à última aplicada, em SQL comum ou específico do banco. Preserve o checksum das versões já aplicadas, verifique migração e compatibilidade nos dois bancos e confira o catálogo regenerado. [Guia, linha 23](Testes_e_operacao.md#L23) · [Implementação, linha 96](../Backend/src/main/resources/application.yml#L96).

## 19. Como se compra pelo WhatsApp?

[LIDO] Com número vinculado e verificado, o cliente seleciona a loja, consulta o catálogo e adiciona itens. FINALIZAR gera uma cotação curta. CONFIRMAR com o código verifica validade e preço e cria o pedido. O pagamento segue pelo checkout. [Guia, linha 52](Jornadas.md#L52) · [Implementação, linha 55](../Backend/src/main/java/br/com/fooddelivery/whatsapp/WhatsAppCommerce.java#L55).

## 20. Como o entregador recebe?

[LIDO] A remuneração fixa é copiada à tarefa e a entrega concluída gera um único crédito. O entregador verifica identidade e saldo ao pedir repasse. A administração aprova ou recusa e registra o comprovante da transferência externa. [Guia, linha 35](Jornadas.md#L35) · [Implementação, linha 37](../Backend/src/main/java/br/com/fooddelivery/finance/CourierFinanceService.java#L37).
