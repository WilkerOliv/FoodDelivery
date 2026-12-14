"""Compila todos os diagramas Markdown rastreados sem publicar capturas."""
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile

root = Path(__file__).resolve().parents[2]
files = subprocess.check_output(['git','ls-files','-coz','--exclude-standard','--','*.md','*.mmd'],text=True).split('\0')
diagramas = []
for name in filter(None,files):
    text = (root/name).read_text()
    diagramas.extend([text] if name.endswith('.mmd') else re.findall(r'^```mermaid\s*\n(.*?)^```',text,re.M|re.S))
if not diagramas:
    raise SystemExit('Nenhum diagrama encontrado.')
with tempfile.TemporaryDirectory() as tmp:
    diretorio = Path(tmp)
    entrada = diretorio/'diagramas.md'
    entrada.write_text('\n\n'.join('```mermaid\n'+graph.rstrip()+'\n```' for graph in diagramas))
    config = {'args':['--no-sandbox','--disable-setuid-sandbox']}
    if os.getenv('PUPPETEER_EXECUTABLE_PATH'):
        config['executablePath'] = os.environ['PUPPETEER_EXECUTABLE_PATH']
    settings = diretorio/'config.json'
    settings.write_text(json.dumps(config))
    subprocess.run([root/'scripts/docs/tools/node_modules/.bin/mmdc','-i',entrada,'-o',diretorio/'resultado.md','-p',settings],check=True)
    if len(list(diretorio.glob('*.svg'))) != len(diagramas):
        raise SystemExit('Quantidade de diagramas renderizados diverge das entradas.')
    print(f'{len(diagramas)} diagramas compilados.')
