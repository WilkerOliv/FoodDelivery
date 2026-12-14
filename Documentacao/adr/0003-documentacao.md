---
status: atual
verificado_em: '2026-12-14'
commit: cc14dc81ae1202ccaa277dee0385fd815fc88ade
fontes: ["scripts/auditar_docs.py", "scripts/generate_reference.py", "scripts/verificar_docs.py"]
---

# ADR 0003 — Leitura atual e evidência histórica

**Contexto.** [EXECUTADO] A [auditoria](../Auditoria_Documental.md) encontrou relatórios com observações únicas e referências dependentes da estação onde foram geradas.

**Decisão.** [EXECUTADO] Preservar os retratos e anexos no Git, com data, manter o índice de funções cuja amostra contém dados estruturais e gerar o detalhamento na CI. Integrar somente partes reconciliadas da revisão alternativa. Fornecer quatro cópias portáveis para o projeto de leitura externo.

[EXECUTADO] A matriz da base localizou textos gerados que atribuíam a mesma decisão a várias funções. A extração detalhada agora apresenta os trechos de cada corpo e direciona a interpretação aos módulos. Seus dois arquivos têm nomes próprios para preservar os índices ao copiar uma extração. A versão anterior do gerador permanece recuperável em `07a0801:scripts/docs/referencia_detalhada.py`.

**Consequências.** [INFERIDO] Uma pessoa pode ler a jornada antes de consultar todos os métodos. Revisões de fornecedores continuam exigindo observação em ambiente apropriado. Para recuperar o conjunto anterior, consulte o SHA e os caminhos na auditoria. As novas decisões podem ser revertidas por PR.
