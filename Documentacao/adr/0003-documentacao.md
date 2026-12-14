# ADR 0003 — Leitura atual e evidência histórica

**Contexto.** [EXECUTADO] A [auditoria](../Auditoria_Documental.md) encontrou relatórios com observações únicas e referências dependentes da estação onde foram geradas.

**Decisão.** [EXECUTADO] Preservar os retratos e anexos no Git, com data, manter o índice de funções cuja amostra contém dados estruturais e gerar o detalhamento na CI. Integrar somente partes reconciliadas da revisão alternativa. Fornecer quatro cópias portáveis para o projeto de leitura externo.

**Consequências.** [INFERIDO] Uma pessoa pode ler a jornada antes de consultar todos os métodos. Revisões de fornecedores continuam exigindo observação em ambiente apropriado. Para recuperar o conjunto anterior, consulte o SHA e os caminhos na auditoria. As novas decisões podem ser revertidas por PR.
