"""Exercita o detector de defasagem num repositório descartável e valida rejeições."""
import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch
import verificar_docs as v
from docs import modelo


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


if __name__=='__main__':
    unittest.main()
