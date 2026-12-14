---
status: atual
verificado_em: '2026-12-14'
commit: b61ac77ff4bca28f418053954d824e8b6863e70a
fontes: ["Backend/scripts", ".github/workflows/backup-externo.yml", "deploy/postgres", "deploy/persistente.py", "Backend/src/main/resources/db/migration-common/V29__private_configuration_and_admin_mfa.sql"]
---

# Banco de produção e recuperação

[LIDO persistente.py:57] Estes procedimentos são para PostgreSQL. O [piloto persistente](../deploy/persistente.py#L57-L59) é separado da demonstração descartável em H2.

## Contas separadas

`deploy/compose.production.yaml` usa `fooddelivery_admin` somente para inicialização/administração do PostgreSQL. A API recebe `fooddelivery_app`, proprietária do banco da aplicação para executar Flyway, sem SUPERUSER, CREATEDB, CREATEROLE, REPLICATION ou BYPASSRLS. Essa separação reduz o alcance de uma falha na aplicação, mas não impede que a proprietária altere seu próprio esquema. [LIDO persistente.py:32] No piloto com Supabase, o inicializador já aceita `fooddelivery_runtime` com a credencial distinta do Flyway. [Condições](../deploy/persistente.py#L30-L38). A configuração do ambiente publicado exige conferência própria.

O arquivo `deploy/postgres/10-app-role.sql` é aplicado **somente na primeira inicialização de um volume vazio**. Configure `PGADMIN_DB_PASSWORD` e `DATABASE_PASSWORD` com valores distintos em ambiente privado. Não publique esses valores nem passe o arquivo privado inteiro ao contêiner web. O Compose sobrescreve `PGADMIN_DB_PASSWORD` com vazio na API. Ainda assim, mantenha no arquivo apontado por `PRIVATE_ENV_FILE` somente os segredos de que a API precisa; esse arquivo é carregado pelo serviço.

**Volume já existente:** mudar o Compose não altera usuários existentes. Não apague o volume para aplicar esta correção. Antes da atualização, um operador com acesso PostgreSQL deve criar/verificar uma conta administrativa separada, testar sua conexão, fazer backup e retirar os cinco privilégios da conta da aplicação. Verifique `pg_roles` e execute as migrações em uma cópia isolada. Sem acesso ao banco de produção, essa etapa não é declarada concluída.

## Backup portátil e privado

Os scripts aceitam `PRIVATE_ENV_FILE` para um arquivo privado confiável, no formato shell. Sem essa variável, usam `Backend/.env`. O arquivo é executado pelo shell: não use um arquivo recebido de fonte desconhecida.

Campos: `DB_HOST` (padrão `127.0.0.1`), `DB_PORT`, `DATABASE_NAME` (padrão `fooddelivery`), `DATABASE_USERNAME`, `DATABASE_PASSWORD` e `BACKUP_DIR` opcional. Para um serviço PostgreSQL remoto, configure também as opções libpq de TLS, incluindo `PGSSLMODE=verify-full` e a CA necessária. Os clientes `pg_dump`/`pg_restore` devem ser compatíveis com a versão do servidor.

```sh
PRIVATE_ENV_FILE=/caminho/privado/banco.env bash Backend/scripts/backup-db.sh
```

- `umask 077`: diretório privado e arquivos acessíveis somente ao proprietário desde sua criação.
- Diretório temporário único: execuções simultâneas não sobrescrevem o mesmo arquivo.
- O arquivo é publicado depois de `pg_dump` e da leitura do catálogo por `pg_restore --list`.
- SHA-256 acompanha o dump. É verificação de integridade acidental, **não assinatura nem criptografia**. Proteja ambos contra alteração.
- Copie dump e `.sha256` juntos. A verificação continua funcionando em outro diretório ou com outro nome, pois compara o hash do dump fornecido, sem abrir o caminho indicado no checksum.
- Falha antes da publicação remove os temporários. Um dump sem checksum não é considerado completo.

## Restauração

Pare a API e os processadores antes de restaurar um banco operacional. A confirmação abaixo é destrutiva para os objetos presentes no dump. Use um banco descartável para ensaios.

```sh
PRIVATE_ENV_FILE=/caminho/privado/destino.env \
RESTORE_CONFIRM_DATABASE=fooddelivery_restore_qa \
bash Backend/scripts/restore-db.sh /copia/backup.dump
```

`DATABASE_NAME` no arquivo deve coincidir exatamente com a confirmação. O script valida hash e formato antes de conectar. `--single-transaction --exit-on-error` desfaz as alterações da restauração se um comando SQL falhar. Ele não desfaz ações de outros processos nem fornece rollback depois de uma restauração concluída. Objetos adicionais que não pertencem ao dump podem permanecer; para uma recuperação limpa, prefira banco vazio previamente criado pelo operador.

Depois: conferir migrações, contagens, amostras de pedidos/reservas, saldo/repasses, acesso das contas e arquivos de capa antes de reabrir a aplicação.

## Recuperação completa: dependências operacionais

[LIDO backup-db.sh:21] O dump inclui as tabelas do escopo selecionado, inclusive os registros cifrados de [configurações privadas](../Backend/src/main/resources/db/migration-common/V29__private_configuration_and_admin_mfa.sql#L1) quando presentes nesse escopo. Os arquivos de capa, os valores do ambiente e as chaves que permitem decifrar os registros ficam fora desse dump. Para recuperar o conjunto, siga os passos abaixo.

1. Suspenda escritas e filas; registre horário UTC e versão publicada.
2. Gere o dump e copie o diretório de capas preservando nomes/permissões.
3. Guarde configuração e chaves em cofre/cópia cifrada separada, com acesso restrito.
4. Envie cópias cifradas para armazenamento externo, defina retenção e verifique a recuperação a partir desse destino.
5. Restaure banco, capas e configuração em ambiente isolado, sem mensagens/cobranças reais; meça perda máxima de dados (RPO) e tempo de recuperação (RTO).

Destino externo, retenção, cifragem, agendamento e ensaio conjunto de banco/arquivos/chaves **ainda precisam de implantação operacional**. Nenhum backup real foi enviado a um serviço externo nesta revisão.

## Cópia externa cifrada (implementada em 17/11/2026; ainda sem execução real)

`Backend/scripts/backup-offsite.sh` gera um pacote único com o dump do schema privado (`fooddelivery`), as capas do bucket privado e um manifesto, cifrado com [age](https://age-encryption.org). A cópia usa só a chave **pública** (`BACKUP_AGE_RECIPIENT`); a identidade privada fica fora do GitHub e do Render. `Backend/scripts/restore-offsite.sh` verifica o SHA-256, decifra, recusa caminhos inseguros, restaura o banco com `restore-db.sh` (que exige a confirmação do banco de destino) e copia as capas para uma pasta. O tempo impresso mede a execução do script. Para o RTO da operação, inclua a recuperação das chaves, a reposição das capas e o tempo até o aceite funcional.

[LIDO backup-externo.yml:9] O [fluxo da cópia](../.github/workflows/backup-externo.yml#L9) prevê execução diária às 6h17 UTC e execução manual. A [retenção configurada](../.github/workflows/backup-externo.yml#L70) é de 30 dias. Uma execução atrasada ou malsucedida pode deixar a última cópia recuperável com mais de 24 horas. No ensaio, compare o instante de referência do incidente com o último registro recuperado e confronte o resultado com o limite de perda aceito. Configure no repositório os segredos indicados a seguir.

| Segredo | Conteúdo |
|---|---|
| `BACKUP_DB_HOST`, `BACKUP_DB_PORT` | Endereço do PostgreSQL do Supabase |
| `BACKUP_DB_USER`, `BACKUP_DB_PASSWORD` | Conta restrita `fooddelivery_app.<projeto>`, a mesma do Render |
| `BACKUP_DB_CA` | Certificado CA em PEM (conexão `verify-full`) |
| `SUPABASE_PROJECT_URL`, `SUPABASE_SECRET_KEY` | Para baixar as capas do bucket `store-covers` |
| `BACKUP_AGE_RECIPIENT` | Chave pública gerada com `age-keygen` |

Gere o par de chaves em uma máquina sua: `age-keygen -o chave-backup.txt`. Guarde `chave-backup.txt` em cofre offline, com uma segunda cópia separada, e coloque só a linha `Public key` no segredo. **Sem essa chave privada, a cópia não pode ser recuperada.**

Limites que continuam valendo:
- Os artefatos do GitHub são um destino externo ao Render e ao Supabase, mas não são um cofre independente: expiram em 30 dias e dependem da conta do GitHub. Para retenção longa, copie periodicamente para um terceiro destino sob seu controle.
- `JWT_SECRET`, `PRIVATE_CONFIG_ENCRYPTION_KEY` e as demais chaves **não** entram na cópia. Guarde-as em cofre separado. A chave `MP_TOKEN_ENCRYPTION_KEY` abre os tokens do marketplace. A `PRIVATE_CONFIG_ENCRYPTION_KEY` abre as configurações privadas. A `JWT_SECRET` permite validar sessões assinadas. [Tokens](../Backend/src/main/java/br/com/fooddelivery/payments/MarketplaceTokenCipher.java#L29) · [Configurações](../Backend/src/main/java/br/com/fooddelivery/settings/PrivateCipher.java#L17) · [Sessões](../Backend/src/main/java/br/com/fooddelivery/config/SecurityConfig.java#L73).
- As capas são copiadas para uma pasta; o envio de volta ao bucket do ambiente restaurado é manual.
- O dump cobre só o schema `fooddelivery`. Usuários do Supabase Auth e outros schemas não são usados pela aplicação e não entram.

Ensaio de restauração (criar um banco descartável vazio, nunca o de produção):

```sh
AGE_IDENTITY_FILE=chave-backup.txt \
PRIVATE_ENV_FILE=/caminho/privado/destino.env \
RESTORE_CONFIRM_DATABASE=fooddelivery_restore_qa \
RESTORE_FILES_DIR=./capas-restauradas \
bash Backend/scripts/restore-offsite.sh fooddelivery-AAAAMMDDTHHMMSSZ-XXXX.tar.age
```

Evidência desta etapa: `scripts/test_offsite_backup.py` (com `age` real e PostgreSQL/Storage simulados) cobre cifragem, ausência de segredos nos registros, schema limitado, ida e volta, adulteração, chave errada, confirmação de banco errada, entradas inválidas e caminhos maliciosos. **Nenhuma cópia real foi gerada nem restaurada**; o RPO/RTO reais continuam sem medição.

## Evidência de 11/11

- Nove testes isolados de scripts: permissões, backup movido, checksum de outro arquivo, confirmação incorreta, nome de conexão proibido, dump com falha, nomes únicos, checksum múltiplo e falha de restore.
- PostgreSQL 17 descartável: inicialização pelo SQL de produção, conferência dos cinco privilégios desativados, três testes de integração (migrações/concorrência/isolamento), dump pelos scripts reais e restauração após mover os arquivos.
- Falha SQL provocada por uma view dependente: restore rejeitado, dados anteriores preservados; removido o impedimento, a restauração concluiu e recuperou o snapshot.
- Nenhum banco existente ou dado real foi restaurado/modificado.
