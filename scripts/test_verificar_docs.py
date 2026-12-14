"""Exercita o detector de defasagem num repositório descartável e valida rejeições."""
import csv
import io
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch
import verificar_docs as v
import auditar_docs as audit
import revisar_docs as revisao
from docs import modelo
from docs.auditoria_estrutural import Extracao


class Verificacao(unittest.TestCase):
    def test_catalogo_contem_indice_e_valor_padrao(self):
        coluna = {'name':'active','type':'boolean','default':'true'}
        indice = {'name':'idx','def':'CREATE INDEX idx ON public.accounts (active)'}
        schema = {'tables':[{'name':'public.accounts','columns':[coluna],'indexes':[indice]}]}
        with patch.object(modelo, 'COLUNAS', {'active':'Ativa'}), patch.object(modelo, 'FINALIDADES', {'accounts':'Contas'}):
            inicial = modelo.render(schema)
            self.assertIn(indice['def'], inicial)
            self.assertIn('`true`', inicial)
            indice['def'] += ' WHERE active'
            parcial = modelo.render(schema)
            self.assertNotEqual(parcial, inicial)
            coluna['default'] = 'false'
            self.assertNotEqual(modelo.render(schema), parcial)
            coluna['name'] = 'outra'
            with self.assertRaisesRegex(ValueError, 'dicionário de colunas'):
                modelo.render(schema)

    def test_citacao_na_funcao_errada(self):
        name = 'Frontend/src/exemplo.js'
        code = 'function a(){ return 1; }\nfunction b(){ return 2; }'
        probe = Extracao({name}, lambda _: code)
        lines = ['## '+name, '### a — linha 1', '```javascript', 'function a()', '```',
                 '**Saída declarada:**', '- `return 1;`', '- `return 2;`']
        checks = {n:ok for n,_,ok in probe.referencias('Frontend',lines)}
        self.assertEqual({2:True,4:True,7:True,8:False}, checks)

    def test_matriz_historica_reproduzivel(self):
        output = io.StringIO()
        audit.audit(audit.BASE,output)
        output.seek(0)
        table = '\n'.join(audit.resumo(csv.DictReader(output,delimiter='\t')))
        doc = (v.DOC/'Auditoria_Documental.md').read_text()
        self.assertTrue(table in doc, 'Regenere a matriz da base com scripts/auditar_docs.py --resumo')
        for name in audit.REPORTS:
            self.assertTrue((v.DOC/'arquivo'/(name+'.md')).is_file(), name)

        output.seek(0)
        ledger = io.StringIO()
        totals = revisao.revisar(output, ledger)
        self.assertIn(revisao.quadro(totals), doc)
        ledger.seek(0)
        registros = list(csv.DictReader(ledger, delimiter='\t'))
        self.assertEqual(6355, len(registros))
        self.assertEqual(6354, len({r['referência'] for r in registros}))
        mesmo_id = [r for r in registros if r['referência'].endswith('Modelo_de_Dados.md:47')]
        self.assertEqual(2, len({r['verificação original'] for r in mesmo_id}))
        self.assertTrue(all('Catalogo_PostgreSQL.md:371' in r['fontes'] for r in mesmo_id))
        self.assertEqual(1, sum(r['verificação original'].startswith('histórico mantido') for r in mesmo_id))
        for registro in registros:
            self.assertTrue(registro['fundamento'] and registro['fontes'])
        self.assertTrue(any('interface de mídia' in r['fundamento'] and
                            r['parecer']=='DIVERGE' for r in registros))
        output.seek(0)
        matriz = revisao.universo(csv.DictReader(output,delimiter='\t'))
        with self.assertRaisesRegex(ValueError, 'Conjunto de pendências'):
            revisao.universo(matriz[1:])
        with self.assertRaisesRegex(ValueError, 'repetido'):
            revisao.universo(matriz + matriz[:1])

    def test_pareceres_ambiguos_ou_sem_fonte(self):
        exemplo = next(revisao.ler('pareceres.tsv'))
        with self.assertRaisesRegex(ValueError, 'duplicado'):
            revisao.indexar([exemplo, exemplo])
        with self.assertRaisesRegex(ValueError, 'inválida'):
            revisao.indexar([dict(exemplo, fontes='README.md:999999')])
        with self.assertRaisesRegex(ValueError, 'sem evidência'):
            revisao.indexar([dict(exemplo, fundamento=' ')])

    def test_fonte_alterada_depois_da_revisao(self):
        with tempfile.TemporaryDirectory() as temp, patch.object(v,'ROOT',Path(temp)):
            root = Path(temp)
            def git(*args):
                return subprocess.check_output(['git','-C',temp,*args],text=True).strip()
            git('init','-q')
            git('config','user.name','Teste isolado')
            git('config','user.email','docs@example.test')
            src = root/'codigo'
            src.write_text('v1')
            git('add','codigo')
            git('commit','-qm','fonte')
            sha = git('rev-parse','HEAD')
            meta = f'status: atual\nverificado_em: 2026-12-13\ncommit: {sha}\nfontes: [codigo]'
            doc = root/'Guia.md'
            doc.write_text('---\n'+meta+'\n---\n# Guia\n')
            git('add','Guia.md')
            git('commit','-qm','revisão')
            self.assertIsNone(v.ficha(doc,meta))
            src.write_text('v2')
            self.assertIn('fonte modificada',v.ficha(doc,meta))
            git('add','codigo')
            git('commit','-qm','alteração sem revisão')
            self.assertIn('fonte modificada',v.ficha(doc,meta))
            doc.write_text(doc.read_text()+'Guia atualizado.\n')
            self.assertIsNone(v.ficha(doc,meta))

    def test_ancoras_e_destinos(self):
        p = v.ROOT/'README.md'
        self.assertIn('âncora',v.destino(p,'README.md#erro-inserido'))
        self.assertIn('destino',v.destino(p,'arquivo-inexistente.md'))
        self.assertIn('âncora',v.destino(p,'README.md#L0'))
        self.assertIn('absoluto',list(v.marcacoes(p,'/home/teste/arquivo.md'))[0][1])

    def test_cobertura_bilateral(self):
        for expected,actual in [({'GET /a'},set()),(set(),{'GET /fantasma'})]:
            with self.assertRaises(ValueError):
                v.iguais('rotas',expected,actual)

    def test_leitura_sem_gabarito(self):
        from docs import leitura
        self.assertNotIn('Documentacao/Perguntas_de_leitura.md', leitura.GUIAS)
        saida = leitura.preparar()
        gabarito = (v.DOC/'Perguntas_de_leitura.md').read_text()
        for linha in gabarito.splitlines():
            if linha.startswith('## '):
                self.assertIn(linha[3:], saida.splitlines())
            elif linha.startswith('[LIDO '):
                self.assertNotIn(linha.split('[Guia, linha')[0], saida)
        self.assertNotIn('[Implementação, linha', saida)
        fontes = {nome:(v.ROOT/nome).read_text().splitlines() for nome in leitura.GUIAS}
        with self.assertRaisesRegex(ValueError,'citação consistente'):
            leitura.perguntas(gabarito.replace('[Guia, linha ', '[Guia, linha 999',1), fontes)
        with self.assertRaisesRegex(ValueError,'referência de implementação'):
            leitura.perguntas(gabarito.replace('[Implementação, linha ', '[Implementação, linha 999',1), fontes)

    def test_leitura_recusa_linha_existente_de_outra_operacao(self):
        from docs import leitura
        gabarito = (v.DOC/'Perguntas_de_leitura.md').read_text()
        fontes = {nome:(v.ROOT/nome).read_text().splitlines() for nome in leitura.GUIAS}
        # A linha e a legenda continuam iguais. O destino agora explica estoque.
        errado = gabarito.replace('[Guia, linha 16](Jornadas.md#L16)',
                                  '[Guia, linha 13](Jornadas.md#L13)', 1)
        with self.assertRaisesRegex(ValueError,'Pergunta 1 com divergência'):
            leitura.perguntas(errado, fontes)
        # Mesmo arquivo Java, mas uma linha antes do cálculo da taxa.
        errado = gabarito.replace('OrderService.java:29]', 'OrderService.java:28]', 1)
        errado = errado.replace('Implementação, linha 29]', 'Implementação, linha 28]', 1)
        errado = errado.replace('OrderService.java#L29', 'OrderService.java#L28', 1)
        with self.assertRaisesRegex(ValueError,'Pergunta 3 com divergência'):
            leitura.perguntas(errado, fontes)


if __name__=='__main__':
    unittest.main()
