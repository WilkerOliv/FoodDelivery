"""Desenha arestas entre pacotes observadas pelo JDK e imports observados pelo madge."""
import json
from pathlib import Path
import re
import subprocess


def output(*args):
    return subprocess.check_output(args,text=True)


def diagram(edges):
    return '\n'.join(['```mermaid','flowchart LR',*['    '+a+' --> '+b for a,b in sorted(set(edges)) if a!=b],'```'])


def graph():
    edges = re.findall(r'^\s*br\.com\.fooddelivery\.(\w+)\s+-> br\.com\.fooddelivery\.(\w+)\s+classes\s*$',output('jdeps','-verbose:package','-filter:none','--multi-release','21','Backend/target/classes'),re.M)
    mods = json.loads(output('scripts/docs/tools/node_modules/.bin/madge','--json','Frontend/src'))
    def group(path):
        return path.split('/')[0] if '/' in path else ('main' if path=='main.js' else 'componentes')
    if not edges or 'main.js' not in mods:
        raise ValueError('Compile o backend e confira as entradas do madge.')
    return '\n\n'.join(['# Dependências internas','[EXECUTADO] Cada seta indica que a origem referencia o destino. O JDK lê o bytecode compilado. Madge lê os imports JavaScript. A chamada HTTP entre processos aparece no diagrama de arquitetura.','## Pacotes Java',diagram(edges),'## Módulos JavaScript agrupados',diagram((group(a),group(b)) for a,deps in mods.items() for b in deps)])+'\n'


if __name__=='__main__':
    import sys
    from formato import gravar
    gravar(Path(sys.argv[1]), graph())
