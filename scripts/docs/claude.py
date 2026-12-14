"""Gera quatro arquivos de leitura importáveis sem acesso aos serviços externos."""
from pathlib import Path
import os
import re

ROOT = Path(__file__).resolve().parents[2]
DEST = ROOT/'Documentacao/_projeto_claude'


def portable(path, directory):
    def rewrite(m):
        target, mark, anchor = m[1].partition('#')
        if not target or target.startswith(('/', 'mailto:')) or '://' in target:
            return m[0]
        return ']('+os.path.relpath(path.parent/target, directory)+mark+anchor+')'
    body = path.read_text()
    if body.startswith('---\n'):
        body = body.split('\n---\n', 1)[1].lstrip('\n')
    return re.sub(r'\]\(([^()\n]+)\)', rewrite, body)


def outputs():
    for name,sources in [('Modelo_de_Dados.md',['Documentacao/Modelo_de_Dados.md','Documentacao/Catalogo_PostgreSQL.md']),
                         ('Backend/README.md',['Backend/README.md']),('Frontend/README.md',['Frontend/README.md'])]:
        dest=DEST/name
        yield dest,'\n\n'.join(portable(ROOT/path,dest.parent).rstrip() for path in sources)+'\n'


if __name__=='__main__':
    for dest,body in outputs():
        dest.parent.mkdir(parents=True,exist_ok=True)
        from formato import gravar
        gravar(dest, body)
