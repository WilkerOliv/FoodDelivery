---
status: rascunho
verificado_em: '2026-12-14'
commit: 473ff37ca8539f8e0178726d0b56fbc56d4ef816
fontes: ["Documentacao/Jornadas.md", "Documentacao/Testes_e_operacao.md", "Backend/src/main/java/br/com/fooddelivery/", "Backend/src/main/resources/application.yml", "Backend/src/test/java/br/com/fooddelivery/V9MigrationEquivalenceIT.java", "Backend/scripts", ".github/workflows/quality.yml", "package.json"]
---

# Perguntas para conferir a leitura

[EXECUTADO] A autoria conferiu as 20 referências de guia e implementação em 14/12/2026. [NÃO VERIFICADO] A pontuação de leitura independente continua em aberto. Para preservar o teste, entregue apenas o [caderno sem respostas](Testes_e_operacao.md#preparar-a-leitura-independente) a quem fará a leitura.

## 1. O que acontece quando o webhook do Mercado Pago chega duplicado?

[LIDO PaymentService.java:19] Depois de autenticar o aviso e consultar o provedor, uma nova aprovação de pagamento já pago, em estorno, em revisão de estorno ou estornado retorna sem repetir a transição ou o aviso. Essa verificação depende do estado já gravado. [Guia, linha 16](Jornadas.md#L16) · [Implementação, linha 19](../Backend/src/main/java/br/com/fooddelivery/payments/PaymentService.java#L19).

## 2. Onde e como se calcula a comissão do marketplace?

[LIDO MercadoPagoCheckoutService.java:60] Na criação da preferência, MercadoPagoCheckoutService calcula (centavos × pontos-base da loja) ÷ 10.000. Arredonda para duas casas com HALF_UP e desloca a vírgula duas casas à esquerda para enviar `marketplace_fee` em reais. [Guia, linha 14](Jornadas.md#L14) · [Implementação, linha 60](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoCheckoutService.java#L60).

## 3. Onde se calcula a taxa de entrega e por que ela é congelada no pedido?

[LIDO OrderService.java:29] OrderService copia a taxa da loja ao criar o pedido de entrega e usa zero na retirada. [INFERIDO] A cópia preserva o valor do pedido se a taxa da loja mudar depois. [Guia, linha 14](Jornadas.md#L14) · [Implementação, linha 29](../Backend/src/main/java/br/com/fooddelivery/orders/OrderService.java#L29).

## 4. Quem pode cancelar um pedido já pago e o que acontece com o dinheiro?

[LIDO OrderService.java:75] O cliente pede o cancelamento ao vendedor, que pode aceitar ou recusar. O vendedor também pode encerrar o pedido diretamente nas transições permitidas. A coleta impede o cancelamento comum. Cancelar um pedido pago repõe estoque e solicita estorno integral. A confirmação financeira vem depois. [Guia, linha 21](Jornadas.md#L21) · [Implementação, linha 75](../Backend/src/main/java/br/com/fooddelivery/orders/OrderService.java#L75).

## 5. Como o estoque é reservado, liberado e reposto?

[LIDO OrderService.java:28] A criação reserva unidades em transação. O cancelamento antes do pagamento, a recusa ou o cancelamento da loja e a expiração repõem as quantidades das linhas. [Guia, linha 13](Jornadas.md#L13) · [Implementação, linha 28](../Backend/src/main/java/br/com/fooddelivery/orders/OrderService.java#L28).

## 6. Como duas reservas simultâneas para o mesmo horário são impedidas?

[LIDO ReservationController.java:86] O bloqueio da loja vem antes da consulta de sobreposições por recurso. Reserva e ocupação são gravadas juntas. A restrição única cobre inícios idênticos no mesmo recurso. Profissionais diferentes podem ocupar o mesmo horário. [Guia, linha 28](Jornadas.md#L28) · [Implementação, linha 86](../Backend/src/main/java/br/com/fooddelivery/reservations/ReservationController.java#L86).

## 7. Como um entregador é atribuído a uma entrega sem duas pessoas pegarem a mesma?

[LIDO DeliveryRepository.java:10] Uma atualização condicional só atribui a tarefa se estiver ofertada e com o entregador vazio. O número de linhas alteradas distingue o vencedor. [Guia, linha 34](Jornadas.md#L34) · [Implementação, linha 10](../Backend/src/main/java/br/com/fooddelivery/delivery/DeliveryRepository.java#L10).

## 8. O que acontece quando o estorno falha ou excede as tentativas?

[LIDO MercadoPagoRefundService.java:108] O serviço repete a solicitação com a mesma chave. Erros HTTP 4xx exigem revisão. Falha ambígua com contador de oito ou mais tentativas também. Com identificador e estado pendente, aguarda o provedor. Sem identificador, apenas registra o erro e pode tentar de novo mesmo depois da oitava tentativa. [Guia, linha 23](Jornadas.md#L23) · [Implementação, linha 108](../Backend/src/main/java/br/com/fooddelivery/payments/MercadoPagoRefundService.java#L108).

## 9. Quando e como o checkout expira?

[LIDO UnpaidCheckoutExpirationJob.java:33] O checkout dura 15 minutos desde a criação do pedido ou reserva. A abertura de nova preferência é bloqueada no vencimento. A varredura, com um minuto entre execuções, pula pagamentos já aprovados e libera estoque ou horário das operações vencidas em espera. [Guia, linha 17](Jornadas.md#L17) · [Implementação, linha 33](../Backend/src/main/java/br/com/fooddelivery/payments/UnpaidCheckoutExpirationJob.java#L33).

## 10. Como uma conta suspensa perde acesso imediatamente, mesmo com token válido?

[LIDO SecurityConfig.java:93] Na autenticação, o servidor carrega a conta e verifica a atividade e a versão de credencial do token. A suspensão bloqueia a requisição seguinte. [Guia, linha 40](Jornadas.md#L40) · [Implementação, linha 93](../Backend/src/main/java/br/com/fooddelivery/config/SecurityConfig.java#L93).

## 11. Como funciona o limite de tentativas de login e de onde vem o IP do cliente?

[LIDO AuthenticationRateLimitFilter.java:114] O limite é dez tentativas por e-mail e cem por origem a cada 15 minutos. Se faltar identidade, são dez por origem. Um login com resposta 2xx devolve o crédito. O excesso gera 429 e `Retry-After`. O endereço vem da conexão, exceto quando o servidor local encaminha um IP literal válido no cabeçalho configurado. [Guia, linha 41](Jornadas.md#L41) · [Implementação, linha 114](../Backend/src/main/java/br/com/fooddelivery/config/AuthenticationRateLimitFilter.java#L114) · [Cotas e devolução](../Backend/src/main/java/br/com/fooddelivery/config/AuthenticationRateLimitFilter.java#L114-L136) · [Janela de login](../Backend/src/main/java/br/com/fooddelivery/config/AuthenticationRateLimitFilter.java#L185).

## 12. Como uma capa de loja é enviada, moderada e publicada?

[LIDO StoreAssetController.java:79] O vendedor envia a imagem de 1.200 × 600 pixels. A API valida titularidade e imagem e substitui a proposta pendente. Só a aprovação da administração atualiza a capa pública. A rejeição preserva a anterior. [Guia, linha 46](Jornadas.md#L46) · [Implementação, linha 79](../Backend/src/main/java/br/com/fooddelivery/catalog/StoreAssetController.java#L79).

## 13. Como funciona o MFA do administrador?

[LIDO AdminMfaService.java:20] Na ativação, o administrador precisa de senha e código do autenticador em até dez minutos. A semente fica cifrada. O servidor revoga as sessões anteriores, impede repetir um código temporal já aceito e guarda hashes de oito códigos de recuperação de uso único. [Guia, linha 42](Jornadas.md#L42) · [Implementação, linha 20](../Backend/src/main/java/br/com/fooddelivery/identity/AdminMfaService.java#L20).

## 14. Onde ficam os segredos e como são criptografados?

[LIDO PrivateCipher.java:17] O servidor recebe as chaves mestras fora do banco. Configurações privadas usam AES-GCM, nonce aleatório e contexto autenticado. Os tokens de pagamento usam uma chave separada. [Guia, linha 47](Jornadas.md#L47) · [Implementação, linha 17](../Backend/src/main/java/br/com/fooddelivery/settings/PrivateCipher.java#L17).

## 15. Como se faz backup e restauração, e o que NÃO está no backup?

[LIDO restore-offsite.sh:53] Execute `bash Backend/scripts/backup-offsite.sh` com o destinatário age. Para recuperar, use banco vazio, identidade age, confirmação do banco, diretório para as capas e o .sha256 ao lado do pacote. Execute `bash Backend/scripts/restore-offsite.sh copia.tar.age`, envie as capas extraídas ao armazenamento e verifique os dados e os tempos. Identidade age, segredo JWT e chaves das configurações e dos tokens exigem guarda separada. [Guia, linha 29](Testes_e_operacao.md#L29) · [Passos de recuperação](Testes_e_operacao.md#L31-L33) · [Implementação, linha 53](../Backend/scripts/restore-offsite.sh#L53).

## 16. Por que a migração V9 tem duas variantes e como se testa a equivalência?

[LIDO V9MigrationEquivalenceIT.java:12] O PostgreSQL restringe o índice único aos CPFs preenchidos. No H2, o índice único comum já permite múltiplos nulos. V9MigrationEquivalenceIT, executado por `test_postgres.py`, compara as colunas e exercita as restrições nos dois bancos. [Guia, linha 23](Testes_e_operacao.md#L23) · [Implementação, linha 12](../Backend/src/test/java/br/com/fooddelivery/V9MigrationEquivalenceIT.java#L12).

## 17. Como rodar cada suíte de testes e o que cada uma cobre?

[LIDO quality.yml:56] Na raiz, use `mvn -f Backend/pom.xml test` para regras Java e Spring, `npm --prefix Frontend run check` e `npm --prefix Frontend test` para JS. Rode `python3 scripts/test_postgres.py --major 16` e repita com 17 para migrações, concorrência e recuperação. Use `python3 -m unittest scripts.test_backup_scripts scripts.test_offsite_backup` para as cópias e `python3 scripts/test_persistent_deploy.py` para o inicializador. Acrescente `--container` após construir a imagem de teste para reinício e TLS. Execute `npm run start:demo` e `npm run test:demo` em terminais distintos para as jornadas simuladas. O [roteiro completo](Testes_e_operacao.md#verificação-e-operação) inclui prévia, verificações de segurança e documentação. [Guia, linha 14](Testes_e_operacao.md#L14) · [Implementação, linha 56](../.github/workflows/quality.yml#L56).

## 18. Como criar uma nova migração com segurança?

[LIDO application.yml:96] Crie `V<versão>__<finalidade>.sql` acima da maior versão em `migration-common`, ou versões correspondentes em `migration-h2` e `migration-postgres`. Preserve os arquivos aplicados, teste os bancos e confira o catálogo regenerado. [Guia, linha 23](Testes_e_operacao.md#L23) · [Implementação, linha 96](../Backend/src/main/resources/application.yml#L96).

## 19. Como funciona a venda por WhatsApp?

[LIDO WhatsAppCommerce.java:57] Com número vinculado e verificado, o cliente escolhe loja, itens e retirada ou entrega. FINALIZAR cria uma cotação por cinco minutos. CONFIRMAR com o código valida prazo, valor e endereço antes de criar o pedido. O pagamento ocorre no checkout. [Guia, linha 52](Jornadas.md#L52) · [Implementação, linha 57](../Backend/src/main/java/br/com/fooddelivery/whatsapp/WhatsAppCommerce.java#L57).

## 20. Como o repasse ao entregador é calculado, solicitado e aprovado?

[LIDO CourierFinanceService.java:37] Cada entrega concluída e atribuída com remuneração positiva rende um crédito pelo valor fixado na tarefa. O saldo desconta repasses solicitados, aprovados e pagos. A solicitação exige senha, CPF válido, saldo e código. A administração confirma a senha para decidir e registra o comprovante da transferência externa em etapa separada. [Guia, linha 35](Jornadas.md#L35) · [Implementação, linha 37](../Backend/src/main/java/br/com/fooddelivery/finance/CourierFinanceService.java#L37).
