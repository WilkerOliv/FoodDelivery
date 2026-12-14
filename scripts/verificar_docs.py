"""Confronta os guias com o Git, os contratos HTTP, o banco migrado e os diagramas."""
import argparse
from datetime import date
from functools import cache
import json
from pathlib import Path
import re
import shlex
import subprocess
import sys
from urllib.parse import unquote

import yaml
import generate_reference as ref
from docs.claude import outputs
from docs.formato import separar

ROOT = ref.ROOT
DOC = ROOT/'Documentacao'
LINK = re.compile(r'\]\((?:<([^>]+)>|([^()\n]+))\)')
LOCAL = re.compile(r'(?:/(?:home|Users)/[^/\s]+/|[A-Za-z]:\\(?:Users|Documents and Settings)\\)')
# Arquivos privados ou de execução nunca são esperados em um checkout limpo.
GERADOS_LOCAIS = {
    'Backend/.env': ('Backend/scripts/setup-local-postgres.sh', '.env'),
    'Backend/.postgres-data': ('scripts/dev.py', '.postgres-data'),
    'Backend/data/store-assets': ('Backend/src/main/resources/application.yml', './data/store-assets'),
    'Backend/data/homologacao': ('Backend/src/main/resources/application-homologacao.yml', './data/homologacao'),
}
SMOKES = {('npm', '--prefix', 'Frontend', 'run', 'check')}


def git(*args):
    return subprocess.check_output(['git', *args], cwd=ROOT, text=True)


def documentos():
    return [ROOT/name for name in git('ls-files', '-coz', '--exclude-standard', '--', '*.md').split('\0') if name]


@cache
def linhas(path):
    return path.read_text().splitlines()


@cache
def ancoras(path):
    result = set()
    for line in linhas(path):
        if not re.match(r'^#{1,6} ', line):
            continue
        base = re.sub(r'[^\w\- ]', '', line.lstrip('# ').strip().lower()).replace(' ', '-')
        name = base
        n = 0
        while name in result:
            n += 1
            name = f'{base}-{n}'
        result.add(name)
    return result


def destino(path, target):
    if re.match(r'^(?:https?://|mailto:)', target):
        return
    name, _, anchor = unquote(target).partition('#')
    final = (path.parent/name).resolve() if name else path
    if name.startswith('/') or not final.is_relative_to(ROOT) or not final.exists():
        return f'destino inexistente ou fora do projeto: {target}'
    if not anchor:
        return
    match = re.fullmatch(r'L(\d+)(?:-L(\d+))?', anchor)
    if match and final.is_file():
        if 1 <= int(match[1]) <= int(match[2] or match[1]) <= len(linhas(final)):
            return
    elif final.suffix == '.md' and anchor in ancoras(final):
        return
    return f'âncora inexistente: {target}'


@cache
def revisao(sha):
    return subprocess.run(['git','cat-file','-e',sha+'^{commit}'], cwd=ROOT, capture_output=True).returncode == 0


def mudou(sha, paths):
    return bool(git('diff','--name-only',sha,'--',*paths).strip())


def ficha(path, raw):
    try:
        data = yaml.safe_load(raw)
        if not isinstance(data, dict):
            raise ValueError('ficha ausente')
        estado, sha, fontes = data['status'], str(data['commit']), data['fontes']
        if estado not in ('atual','histórico','rascunho'):
            raise ValueError('status inválido')
        date.fromisoformat(str(data['verificado_em']))
        if not re.fullmatch('[a-f0-9]{40}',sha) or not revisao(sha):
            raise ValueError('commit inválido ou indisponível')
        if not isinstance(fontes,list) or not fontes:
            raise ValueError('fontes vazias')
        for name in fontes:
            if not isinstance(name,str) or Path(name).is_absolute() or '..' in Path(name).parts or not (ROOT/name).exists():
                raise ValueError(f'fonte inexistente: {name}')
        if estado == 'histórico':
            if 'arquivo' not in path.parts or 'Retrato de ' not in separar(path.read_text())[1]:
                raise ValueError('retrato sem faixa ou fora do arquivo')
        elif mudou(sha, fontes):
            name = str(path.relative_to(ROOT))
            last = git('log','-1','--format=%H','--',name).strip()
            if last and mudou(last,fontes) and not mudou(last,[name]):
                raise ValueError('fonte modificada desde a última revisão do documento')
    except (KeyError, TypeError, ValueError, yaml.YAMLError) as error:
        return str(error)


@cache
def rotas_compiladas():
    return [(method,re.compile(re.sub(r'\{[^}]+\}',r'[^/]+',path)))
            for info,_,_ in ref.routes() for method,path in [info.split(' ',1)]]


def rotas_citadas(token):
    match = re.fullmatch(r'((?:GET|PUT|POST|PATCH|DELETE)(?:/(?:GET|PUT|POST|PATCH|DELETE))*) (/api/v1/[\w./{}-]+)(?:\?[^ ]*)?', token)
    if match:
        for verb in match[1].split('/'):
            if not any(verb == method and pattern.fullmatch(match[2]) for method,pattern in rotas_compiladas()):
                yield 'operação HTTP inexistente: '+verb+' '+match[2]


def validar_exemplo(line, directory):
    """Valida as entradas declaradas, sem executar exemplos operacionais."""
    if not line.strip() or line.lstrip().startswith('#'):
        return directory,None
    try:
        argv=shlex.split(line,comments=True)
    except ValueError:
        return directory,None  # Trecho de várias linhas, validado quando marcado smoke.
    while argv and re.fullmatch('[A-Z_][A-Z0-9_]*=.*',argv[0]):
        argv.pop(0)
    if not argv:
        return directory,None
    if argv[:1]==['cd'] and len(argv)==2 and not argv[1].startswith(('$','~','/')):
        target=(directory/argv[1]).resolve()
        if target.is_relative_to(ROOT) and target.is_dir():
            return target,None
        return directory,'diretório do exemplo inexistente: '+argv[1]
    cmd=argv[0]
    if cmd in ('bash','sh','python','python3') and len(argv)>1 and argv[1].endswith(('.py','.sh')):
        if not (directory/argv[1]).is_file():
            return directory,'arquivo do comando inexistente: '+argv[1]
    if cmd=='mvn':
        if '-f' in argv:
            idx=argv.index('-f')+1
            pom=directory/argv[idx] if idx<len(argv) else directory
        else:
            pom=directory/'pom.xml'
        if not pom.is_file():
            return directory,'pom.xml do exemplo inexistente'
    if cmd=='npm':
        args=argv[1:]
        package=directory/'package.json'
        if len(args)>2 and args[0]=='--prefix':
            package=directory/args[1]/'package.json'
            args=args[2:]
        script=(args[1] if len(args)>1 and args[0]=='run' else
                (args[0] if args and args[0] in {'test','start'} else None))
        if script and (not package.is_file() or script not in json.loads(package.read_text()).get('scripts',{})):
            return directory,'script npm do exemplo inexistente: '+script
    return directory,None


def marcacoes(path, corpo):
    cercado = False
    shell = False
    directory = ROOT
    for n, line in enumerate(corpo.splitlines(),1):
        if LOCAL.search(line):
            yield n, 'caminho pessoal absoluto'
        if line.lstrip().startswith('```'):
            cercado = not cercado
            shell = cercado and line.strip()[3:].split(' ')[0] in {'sh','shell','bash','console'}
            directory = ROOT
            continue
        if cercado:
            if shell and 'arquivo' not in path.parts:
                directory,error=validar_exemplo(line,directory)
                if error:
                    yield n,error
            continue
        for m in LINK.finditer(line):
            error = destino(path, (m[1] or m[2]).strip())
            if error:
                yield n,error
        for token in re.findall(r'`([^`\n]+)`',line):
            if 'arquivo' not in path.parts:
                for error in rotas_citadas(token):
                    yield n,error
            # Só são caminhos isolados de projeto. URLs do site e do contêiner são outros espaços.
            if re.fullmatch(r'(?:Backend|Frontend|scripts|deploy|Documentacao|\.github)/[\w./-]+(?::\d+)?',token):
                name = token.split(':')[0].rstrip('.')
                regra = GERADOS_LOCAIS.get(name.rstrip('/'))
                criado = regra and regra[1] in (ROOT/regra[0]).read_text()
                if not (ROOT/name).exists() and not criado:
                    yield n,'caminho citado inexistente: '+name
            comandos = re.fullmatch(r'npm (?:--prefix (Frontend|Backend) )?run ([\w:-]+)',token)
            if comandos and not any(comandos[2] in json.loads(p.read_text()).get('scripts',{}) for p in
                                     ([ROOT/comandos[1]/'package.json'] if comandos[1] else [ROOT/'package.json',ROOT/'Frontend/package.json']) if p.exists()):
                yield n,'script npm inexistente: '+token
            py = re.match(r'(?:python3?|bash) ((?:scripts|Backend/scripts|Frontend/scripts)/[\w./-]+)',token)
            if py and not (ROOT/py[1]).is_file():
                yield n,'comando inexistente: '+py[1]


def iguais(tema, expected, actual):
    if expected != actual:
        raise ValueError(f'{tema}: ausentes={sorted(expected-actual)}; extras={sorted(actual-expected)}')


def contratos(pasta):
    reais = set()
    for perfil in ('homologacao','dev-h2'):
        data = json.loads((pasta/f'openapi-{perfil}.json').read_text())
        for rota, valores in data['paths'].items():
            reais.update(f'{metodo.upper()} {rota}' for metodo in valores if metodo in {'post','get','put','delete','patch'})
    esperados = {rota for rota,_,_ in ref.routes()}
    iguais('rotas do Spring e dos controladores',esperados,reais)
    print(f'{len(reais)} operações HTTP conferidas nos dois perfis.')


def gerados():
    for name, value in ref.generated().items():
        if separar((DOC/name).read_text())[1].rstrip() != value.rstrip():
            raise ValueError('índice diferente da árvore: '+name)
    for path, value in outputs():
        if separar(path.read_text())[1].rstrip() != value.rstrip():
            raise ValueError('cópia para o Claude diverge: '+path.name)


def artefatos(pasta):
    contratos(pasta)
    for name in ('Grafos.md','Catalogo_PostgreSQL.md'):
        if separar((DOC/name).read_text())[1].rstrip() != (pasta/name).read_text().rstrip():
            raise ValueError('extração diferente: '+name)
    catalogo = (pasta/'Catalogo_PostgreSQL.md').read_text()
    tabelas = set(re.findall(r'^## public\.(\w+)$',catalogo,re.M))
    sql = [p.read_text() for p in (ROOT/ref.DB).rglob('V*.sql')]
    declaradas = {t.lower() for texto in sql for t in re.findall(r'CREATE\s+TABLE\s+(?:IF\s+NOT\s+EXISTS\s+)?(\w+)',texto,re.I)}
    iguais('tabelas SQL e PostgreSQL',declaradas | {'flyway_schema_history'},tabelas)
    print(f'{len(tabelas)} tabelas conferidas com o PostgreSQL.')


def principal():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--artefatos',type=Path)
    parser.add_argument('--smoke',action='store_true')
    args = parser.parse_args()
    files = documentos()
    errors = []
    smoke = set()
    for p in files:
        raw, corpo = separar(p.read_text())
        error = ficha(p, raw)
        if error:
            errors.append(f'{p.relative_to(ROOT)}: {error}')
        for n, error in marcacoes(p,corpo):
            offset = len(p.read_text().splitlines()) - len(corpo.splitlines())
            errors.append(f'{p.relative_to(ROOT)}:{n+offset}: {error}')
        for block in re.findall(r'^```sh smoke\n(.*?)^```',corpo,re.S|re.M):
            for command in block.splitlines():
                argv=tuple(shlex.split(command))
                if argv not in SMOKES:
                    errors.append('comando smoke desconhecido: '+command)
                else:
                    smoke.add(argv)
    if errors:
        sys.exit('\n'.join(errors))
    gerados()
    if args.artefatos:
        artefatos(args.artefatos)
    if args.smoke:
        if not smoke:
            sys.exit('Nenhum exemplo smoke encontrado')
        for argv in sorted(smoke):
            subprocess.run(argv,check=True,cwd=ROOT)
    print(f'{len(files)} documentos verificados. Fichas, destinos locais e índices conferidos.')


if __name__ == '__main__':
    principal()
