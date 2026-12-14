---
status: atual
verificado_em: '2026-12-14'
commit: b61ac77ff4bca28f418053954d824e8b6863e70a
fontes: [".github/workflows/quality.yml", "Backend/scripts", "scripts", ".github/workflows/health.yml"]
---

# Verificação e operação

[EXECUTADO] Para confrontar a documentação com o código, rode o verificador na raiz com as dependências Python de referência instaladas. Use o catálogo de scripts para localizar também ensaios específicos de mapas, horários, capas, financeiro, concorrência e TLS. [Inventário](Inventario_Interfaces_e_Dados.md#scripts) · [Qualidade](../.github/workflows/quality.yml).

| Como executar na raiz | O que o resultado demonstra | Limite |
|---|---|---|
| `mvn -f Backend/pom.xml test` | Regras Java e testes Spring descobertos pelo Surefire | O PostgreSQL externo exige ensaio próprio |
| `npm --prefix Frontend run check` e `npm --prefix Frontend test` | Sintaxe e comportamento coberto pelos testes JS | Leitor de tela e aparelho físico exigem aceite |
| `python3 scripts/test_postgres.py --major 17` (repetir com 16) | Banco descartável, migrações Flyway, concorrência, equivalência da V9, dump e restauração | Não mede RTO do piloto |
| `python3 -m unittest scripts.test_offsite_backup` | Falhas de cifragem, chave, destino e restauração; requer age e jq | Usa ambiente de teste |
| `python3 scripts/test_persistent_deploy.py` | Opções de segurança do inicializador | Com `--container` é preciso construir a imagem de QA indicada no workflow |
| `npm run start:demo` e, em outro terminal, `npm run test:demo` | Jornadas com dados e canais fictícios | Sem aprovação financeira do provedor |

## Como adicionar uma migração

[LIDO application.yml:96] Leia a maior versão no [inventário de migrações](Inventario_Interfaces_e_Dados.md#migrações-por-variante). Crie o próximo arquivo com prefixo V, número, dois sublinhados e finalidade. Use o diretório comum para SQL aceito pelos dois bancos, ou variantes por dialeto se a sintaxe exigir. Preserve scripts já aplicados e seus checksums. Execute os ensaios nos dois bancos antes de integrar. A V9 tem duas expressões de DDL para preservar o comportamento entre H2 e PostgreSQL. O teste cria ambos os modelos, compara colunas e exercita restrições. [Teste da V9](../Backend/src/test/java/br/com/fooddelivery/V9MigrationEquivalenceIT.java#L12).

## Operação

[LIDO persistente.py:25] O piloto exige TLS verificado, esquema privado e credenciais próprias para banco e imagens. Consulte as [variáveis por fonte](Inventario_Interfaces_e_Dados.md#variáveis-sem-valores) e o [roteiro de implantação](Persistencia_gratuita.md).

[LIDO backup-offsite.sh:56] Para o ensaio, gere a cópia cifrada, restaure em banco vazio e bucket de teste, confira contagens e leitura de imagens. Registre a idade do último dado recuperado (RPO) e o tempo até retomar o serviço (RTO). Guarde a identidade age, JWT_SECRET, PRIVATE_CONFIG_ENCRYPTION_KEY e a chave dos tokens do marketplace fora do pacote. [Procedimento](Recuperacao_e_banco_de_producao.md) · [Restauração](../Backend/scripts/restore-offsite.sh).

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

[LIDO leitura.py:39](../scripts/docs/leitura.py#L39) No artefato de documentação, separe apenas `Leitura_independente.txt`. O arquivo reúne as perguntas e os guias numerados. As linhas mantêm a numeração do Git. A checagem exige que as referências do gabarito apontem para linhas disponíveis e que a numeração dos links corresponda ao texto da citação.

[INFERIDO] Entregue somente esse arquivo a um leitor sem contato anterior com o projeto. Peça uma resposta por pergunta com guia e linha. Depois, compare cada resposta ao código na revisão indicada no arquivo. Marque um acerto apenas quando a explicação e a citação estiverem corretas. Registre as lacunas e repita o ensaio após corrigi-las.

[NÃO VERIFICADO] A meta é acertar pelo menos 18 das 20 perguntas. A preparação do arquivo e os testes das citações não atribuem nota de compreensão.
