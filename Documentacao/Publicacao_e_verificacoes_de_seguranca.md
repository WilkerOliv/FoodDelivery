---
status: atual
verificado_em: '2026-12-14'
commit: b61ac77ff4bca28f418053954d824e8b6863e70a
fontes: [".github/workflows", "deploy", "render.yaml", "scripts/check_code_scanning.py", "scripts/test_preview_container.py"]
---

# Publicação e verificações de segurança

## Identifique o pacote antes de testar

| Sinal | Piloto persistente | Demonstração descartável |
|---|---|---|
| Inicialização | [LIDO render.yaml:8](../render.yaml#L8) A configuração seleciona `deploy/Dockerfile.persistente`. O envio automático está desligado no arquivo. | [LIDO homologacao_publica.py:298](../deploy/homologacao_publica.py#L298) O pacote separado usa um acesso de avaliação e dados fictícios. |
| Entrada | [LIDO Caddyfile.persistente:56](../deploy/Caddyfile.persistente#L56) O navegador recebe o modo normal. Use o login do site. A página de mensagens fictícias fica indisponível. | [LIDO homologacao_publica.py:82](../deploy/homologacao_publica.py#L82) A página de avaliação antecede o login de uma conta fictícia. |
| Saúde | [LIDO Caddyfile.persistente:38](../deploy/Caddyfile.persistente#L38) O Caddy encaminha `/healthz` à prontidão da API Java. | [LIDO homologacao_publica.py:171](../deploy/homologacao_publica.py#L171) O gateway responde 503 até a confirmação de prontidão da [carga simulada](../deploy/homologacao_publica.py#L270). |

[LIDO persistente.py:83](../deploy/persistente.py#L83) O inicializador supervisiona o Caddy e o processo Java. Se um deles encerra, o serviço precisa reiniciar. Para investigar, identifique a revisão publicada e o pacote, examine a etapa de inicialização que falhou e consulte o [roteiro persistente](Persistencia_gratuita.md). Não aplique as credenciais da demonstração ao piloto.

[NÃO VERIFICADO] O arquivo de publicação não prova qual imagem está em execução, o plano contratado ou a saúde atual do serviço. Confirme a revisão no painel e faça o aceite dos [fluxos](Jornadas.md) no ambiente correspondente.

## O que revisar no GitHub

[LIDO security.yml:3](../.github/workflows/security.yml#L3) O fluxo de segurança responde a envios, revisões e ao agendamento semanal. Veja a conclusão de cada etapa da revisão específica. Uma etapa ignorada deixa sua cobertura em aberto.

| Etapa | Leitura do resultado |
|---|---|
| Análise estática | [LIDO security.yml:39](../.github/workflows/security.yml#L39) O Semgrep examina o código da aplicação e a publicação com regras de auditoria e de segredos. Consulte o relatório SARIF. |
| Dependências do backend | [LIDO security.yml:115](../.github/workflows/security.yml#L115) O Maven gera o inventário CycloneDX e o Trivy avalia esse inventário. Achados HIGH ou CRITICAL fazem a etapa falhar, inclusive sem correção disponível. O inventário do Java não cobre todas as camadas da imagem final. |
| CodeQL | [LIDO security.yml:57](../.github/workflows/security.yml#L57) A execução depende da verificação de disponibilidade. A matriz separa JavaScript e Java, com compilação manual do Java. |
| Revisão de dependências | [LIDO security.yml:93](../.github/workflows/security.yml#L93) Aplica-se a pedidos de integração quando o repositório é público ou a variável de ativação está definida como verdadeira. |
| Catálogo e documentação | [LIDO quality.yml:91](../.github/workflows/quality.yml#L91) A [verificação dos guias](Testes_e_operacao.md#como-reproduzir-o-job-de-documentação) compara esquema, rotas e referências, testa transições e exige a rejeição de um link inválido. |

## Testar a demonstração

[LIDO test_preview_container.py:1](../scripts/test_preview_container.py#L1) Na raiz, use o pacote descartável para o ensaio de inicialização lenta. Os resultados datados estão no [retrato de novembro](arquivo/Inicializacao_e_verificacoes_2026-11-05.md).

```sh
python3 scripts/test_public_preview.py
docker build -f deploy/Dockerfile.homologacao -t fooddelivery-preview:qa .
python3 scripts/test_preview_container.py
python3 scripts/test_preview_container.py --cpus 0.1
```

[LIDO quality.yml:38](../.github/workflows/quality.yml#L38) O teste de reinício e conexão verificada com PostgreSQL usa a imagem persistente. Confira os pré-requisitos no [guia de testes](Testes_e_operacao.md).
