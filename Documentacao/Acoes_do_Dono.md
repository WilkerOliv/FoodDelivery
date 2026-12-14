---
status: atual
verificado_em: '2026-12-13'
commit: 78a06473198433cc50446c770d11b0cd505ee6f4
fontes: [".github/workflows/quality.yml", "deploy/persistente.py"]
---

# Ações do dono

## Primeiro passo — proteger as contas

[NÃO VERIFICADO] Uma credencial foi compartilhada no histórico da conversa. No painel da conta que a emitiu, abra **Segurança** ou **Credenciais**, revogue o valor exposto, gere um substituto e atualize apenas a configuração privada do serviço consumidor. Verifique o acesso pelo fluxo normal. Para recuperar acesso em caso de falha, use o canal de recuperação ou emita outra credencial. Não restaure a exposta.

[NÃO VERIFICADO] Em seguida, no GitHub abra o menu de perfil → Settings → Password and authentication. Confira o segundo fator e a recuperação. Faça a mesma conferência no Render, Supabase, Mercado Pago, registrador e e-mail principal. Guarde os códigos de recuperação fora do repositório. Informe apenas **“credencial revogada e MFA conferido”** ou qual serviço impediu a operação. Não envie valores nem capturas da tela de segredos.

## Fila após a confirmação

1. Assinar as nove escolhas do [ADR do piloto](adr/0001-piloto.md), incluindo cidade, alcance, teto diário e responsável de plantão.
2. Contratar infraestrutura separada e confirmar acesso por papel. Fornecer identificadores públicos do ambiente, nunca senhas.
3. Criar a identidade age fora do GitHub e guardar cópia offline. Ensaiar recuperação conjunta de banco, capas e chaves em destino isolado. Registrar tempos, contagens e divergências.
4. Solicitar habilitação marketplace ao provedor. Homologar OAuth, webhook, estorno e conciliação apenas com contas de teste. Guardar relatório sem dados pessoais.
5. Submeter os documentos ao advogado e contador. Contratar o pentest independente e o reteste.
6. Fazer o aceite nos aparelhos reais e assinar a decisão comercial somente quando os bloqueios P0 estiverem resolvidos.

[NÃO VERIFICADO] Nenhuma das confirmações acima foi recebida nesta avaliação.
