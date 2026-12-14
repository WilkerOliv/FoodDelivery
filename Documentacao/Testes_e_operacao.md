---
status: atual
verificado_em: '2026-12-14'
commit: 473ff37ca8539f8e0178726d0b56fbc56d4ef816
fontes: [".github/workflows/quality.yml", "Backend/scripts", "scripts", ".github/workflows/health.yml", "Backend/src/main/resources/application.yml", "Backend/src/main/resources/db", "Backend/src/test/java/br/com/fooddelivery/V9MigrationEquivalenceIT.java", "package.json"]
---

# Verificação e operação

[LIDO quality.yml:17] **Como rodar as suítes de testes e o que cada uma cobre.** Execute os comandos na raiz. Os testes adicionais do fluxo de qualidade incluem o acesso à prévia com `python3 scripts/test_public_preview.py` e a disponibilidade das verificações de segurança com `python3 -m unittest discover -s scripts -p test_security_capabilities.py`. O [inventário](Inventario_Interfaces_e_Dados.md) lista os testes específicos. Para os testes de documentação, veja os passos abaixo e o [workflow](../.github/workflows/quality.yml#L17).

| Como executar na raiz | O que o resultado demonstra | Limite |
|---|---|---|
| [LIDO quality.yml:56](../.github/workflows/quality.yml#L56) `mvn -f Backend/pom.xml test` | Suíte de testes do backend com regras Java e testes Spring descobertos pelo Surefire | O PostgreSQL externo exige ensaio próprio |
| [LIDO quality.yml:67] `npm --prefix Frontend run check` e `npm --prefix Frontend test` | Sintaxe e comportamento coberto pelos testes JS | Leitor de tela e aparelho físico exigem aceite |
| [LIDO quality.yml:88] `python3 scripts/test_postgres.py --major 17` e repetir com `--major 16` | Banco descartável, migrações Flyway, concorrência, equivalência da V9, cópia e restauração | Exige Docker, sem medir a recuperação do piloto |
| [LIDO quality.yml:19] `python3 -m unittest scripts.test_backup_scripts scripts.test_offsite_backup` | Falhas de cópia, cifragem, chave, destino e restauração | Ambiente de teste com age e jq |
| [LIDO quality.yml:27] `python3 scripts/test_persistent_deploy.py` | Configuração do inicializador | Para testar reinício e TLS, execute `docker build -f deploy/Dockerfile.persistente -t fooddelivery-persistent:qa .` e repita o teste com `--container` |
| [LIDO package.json:6] `npm run start:demo` e, em outro terminal, `npm run test:demo` | Jornadas com dados e canais fictícios | Sem aprovação financeira do provedor |

## Como criar uma nova migração com segurança

[LIDO application.yml:96](../Backend/src/main/resources/application.yml#L96) Escolha o número seguinte ao maior do [inventário de migrações](Inventario_Interfaces_e_Dados.md#migrações-por-variante). Em `Backend/src/main/resources/db`, crie `V<versão>__<finalidade>.sql` em `migration-common` ou a mesma versão nas pastas `migration-h2` e `migration-postgres` quando a sintaxe variar. Preserve os arquivos aplicados e seus checksums. Rode os testes nos dois bancos e confira o catálogo regenerado antes de integrar. [LIDO V9MigrationEquivalenceIT.java:12](../Backend/src/test/java/br/com/fooddelivery/V9MigrationEquivalenceIT.java#L12) **Por que a V9 tem duas variantes.** O [PostgreSQL](../Backend/src/main/resources/db/migration-postgres/V9__account_security_and_store_location.sql#L11) usa índice único parcial para CPF preenchido. O [H2](../Backend/src/main/resources/db/migration-h2/V9__account_security_and_store_location.sql#L11) aceita vários nulos com índice único comum. O teste de equivalência prepara os dois bancos, compara colunas e exercita as restrições em ambos. Ele roda com `test_postgres.py` nos dois comandos da tabela.

## Operação

[LIDO persistente.py:25] O piloto exige TLS verificado, esquema privado e credenciais próprias para banco e imagens. Consulte as [variáveis por fonte](Inventario_Interfaces_e_Dados.md#variáveis-sem-valores) e o [roteiro de implantação](Persistencia_gratuita.md).

[LIDO backup-offsite.sh:64](../Backend/scripts/backup-offsite.sh#L64) **Backup e restauração.** O backup cifrado inclui banco, manifesto e capas quando o armazenamento está configurado. A identidade age e as chaves do servidor ficam fora do backup. [LIDO restore-offsite.sh:53](../Backend/scripts/restore-offsite.sh#L53) A restauração recupera o banco. As capas exigem envio ao armazenamento após a extração.

1. [LIDO backup-offsite.sh:8] Prepare o [ambiente de recuperação](Recuperacao_e_banco_de_producao.md) e defina a chave pública `BACKUP_AGE_RECIPIENT`. Execute `bash Backend/scripts/backup-offsite.sh`. Guarde à parte a identidade privada age, `JWT_SECRET`, `PRIVATE_CONFIG_ENCRYPTION_KEY` e `MP_TOKEN_ENCRYPTION_KEY`.
2. [LIDO restore-offsite.sh:18] No destino isolado, confirme que o banco está vazio e defina `AGE_IDENTITY_FILE`, `RESTORE_CONFIRM_DATABASE` e `RESTORE_FILES_DIR`. Com o arquivo .sha256 ao lado, rode `bash Backend/scripts/restore-offsite.sh copia.tar.age` usando o nome real da cópia. O script confere a soma, decifra, restaura o banco e extrai as capas.
3. [LIDO restore-offsite.sh:57] Envie as capas ao armazenamento de teste. [INFERIDO] Verifique contagens, imagens e o último dado recuperado. Registre a idade desse dado no momento da falha (RPO observado) e o tempo até a retomada (RTO observado).

[LIDO health.yml:17] O agendamento depende de MONITOR_PILOT. A opção manual `testar_alerta` provoca uma falha. [NÃO VERIFICADO] Confirme o recebimento com o responsável antes de considerar o alerta operacional. O teste de prontidão verifica a resposta do serviço; a compra, a agenda e o repasse exigem testes de jornada. [Monitoramento](../.github/workflows/health.yml#L17).

## Exemplo executado pela verificação dos guias

```sh smoke
npm --prefix Frontend run check
```

## Como reproduzir o job de documentação

[LIDO quality.yml:91] Na raiz, instale as versões de Python e Node indicadas no [workflow](../.github/workflows/quality.yml#L91). Com Java 21, Docker e Maven disponíveis, execute os comandos sob os passos **Extrair schema, API e grafos** e **Verificar documentação**. A exportação inicializa perfis descartáveis e verifica as transições do domínio. O passo seguinte introduz deliberadamente um link inválido e exige que a mensagem de erro identifique o destino.

[LIDO quality.yml:136] No GitHub, abra **Actions → Project quality → Documentação e contratos executáveis**. O artefato `documentacao-contratos` contém as duas descrições OpenAPI, os grafos, o catálogo PostgreSQL, a matriz original `auditoria.tsv`, os pareceres em `revisao_semantica.tsv` e as referências detalhadas de Java e JavaScript. Para usar os links relativos, copie apenas `Detalhes_Backend.md` e `Detalhes_Frontend.md` para Documentacao em uma cópia da mesma revisão. Preserve os índices curtos.

[LIDO test_verificar_docs.py:17] O teste do catálogo troca a condição de um índice e o valor padrão de uma coluna separadamente. Os dois casos precisam alterar o documento gerado. Um nome de coluna sem explicação interrompe a geração. Ao incluir uma coluna, revise o dicionário de [campos](../scripts/docs/modelo.py#L47) e gere o catálogo antes de atualizar a cópia para leitura externa.

[LIDO test_verificar_docs.py:34] O ensaio da auditoria exige que um trecho presente apenas em outra função seja recusado. A revisão da [matriz histórica](Auditoria_Documental.md#matriz-por-seção-e-linha) usa o histórico Git completo para confrontar o resumo com os registros de origem e verifica os arquivos preservados.

## Preparar a leitura independente

[LIDO leitura.py:43](../scripts/docs/leitura.py#L43) No artefato de documentação, separe apenas `Leitura_independente.txt`. O arquivo reúne as perguntas e os guias numerados. As linhas mantêm a numeração do Git. A checagem exige que as referências do gabarito apontem para linhas disponíveis e que a numeração dos links corresponda ao texto da citação. [LIDO leitura.py:36](../scripts/docs/leitura.py#L36) Para cada pergunta, a linha citada do guia precisa apontar para o mesmo trecho da implementação que o gabarito. O ensaio recusa uma referência deslocada mesmo se ela apontar para uma linha existente.

[INFERIDO] Entregue somente esse arquivo a um leitor sem contato anterior com o projeto. Peça uma resposta por pergunta com guia e linha. Depois, compare cada resposta ao código na revisão indicada no arquivo. Marque um acerto apenas quando a explicação e a citação estiverem corretas. Registre as lacunas e repita o ensaio após corrigi-las.

[NÃO VERIFICADO] A meta é acertar pelo menos 18 das 20 perguntas. A preparação do arquivo e os testes das citações não atribuem nota de compreensão.
