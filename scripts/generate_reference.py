"""Gera índices portáveis de funções e inventário bilateral da árvore da aplicação."""
from docs.formato import gravar
from fnmatch import fnmatchcase
from functools import cache
import subprocess
import argparse
import ast
import re
from pathlib import Path
from tree_sitter import Language, Parser
import tree_sitter_java
import tree_sitter_javascript

ROOT = Path(__file__).resolve().parents[1]
JAVA = Path('Backend/src/main/java')
JS = Path('Frontend/src')
DB = Path('Backend/src/main/resources/db')
KINDS = {'method_declaration', 'constructor_declaration', 'compact_constructor_declaration',
         'function_declaration', 'arrow_function', 'function_expression', 'method_definition',
         'generator_function_declaration'}


def walk(node):
    yield node
    for child in node.named_children:
        yield from walk(child)


def citation(path, number):
    return f'[LIDO {path.name}:{number}](../{path}#L{number})'


def symbols(parser, path):
    body = (ROOT/path).read_bytes()
    tree = parser.parse(body)
    if tree.root_node.has_error:
        raise ValueError(f'Árvore sintática inválida em {path}')
    for node in walk(tree.root_node):
        if node.type not in KINDS:
            continue
        line = node.start_point.row + 1
        name = node.child_by_field_name('name')
        if not name and node.parent and node.parent.type == 'variable_declarator':
            name = node.parent.child_by_field_name('name')
        yield (name.text.decode() if name else f'callback {line}.{node.start_point.column+1}', line)


@cache
def arquivos():
    names = subprocess.check_output(['git','ls-files','-coz','--exclude-standard'],cwd=ROOT,text=True)
    return [Path(name) for name in names.split('\0') if name and (ROOT/name).is_file()]


def paths(folder, glob):
    return sorted(path for path in arquivos() if path.is_relative_to(folder) and fnmatchcase(path.name,glob))


def reference(folder, glob, language):
    parser = Parser(Language(language.language()))
    result = ['# Índice de funções', '', '[EXECUTADO] Índice da árvore sintática. O número em cada link abre a declaração. As chamadas, retornos e rejeições locais também constam no artefato de documentação da CI.', '']
    for path in paths(folder, glob):
        result += [f'## {path.relative_to(folder)}', '', citation(path, 1), '']
        result += [f'- [{name}](../{path}#L{line})' for name, line in symbols(parser, path)]
        result.append('')
    return '\n'.join(result)


def routes():
    # Na árvore atual os mapeamentos usam valores literais. Falhar em novas formas,
    # em vez de silenciosamente emitir um contrato parcial.
    map_re = re.compile(r'@(Request|Get|Post|Put|Delete|Patch)Mapping\b(?:\s*\(([^)]*)\))?')
    for path in paths(JAVA, '*.java'):
        source = (ROOT/path).read_text()
        prefix = ''
        for m in map_re.finditer(source):
            kind, args = m[1], m[2] or ''
            values = re.findall(r'"([^"]*)"', args)
            if args and not values or '{' in args.split('"')[0] or re.search(r'\bmethod\s*=', args):
                raise ValueError(f'Mapeamento exige revisão em {path}: {m[0]}')
            suffix = values[0] if values else ''
            if kind == 'Request':
                prefix = suffix
            else:
                yield f'{kind.upper()} {prefix}{suffix}', path, source.count('\n', 0, m.start()) + 1


def environment():
    configs = paths('Backend/src/main/resources', 'application*.yml') + [
        Path('render.yaml'), Path('deploy/persistente.py'), *paths('Backend', 'Dockerfile'), *paths('deploy', 'Dockerfile*')]
    for p in configs:
        source = (ROOT/p).read_text()
        if p.suffix == '.py':
            for node in ast.walk(ast.parse(source)):
                if isinstance(node, ast.Constant) and isinstance(node.value, str) and re.fullmatch('[A-Z][A-Z_0-9]+', node.value) and node.value not in ('POST','GET','PUT','PATCH','DELETE'):
                    yield node.value, p, node.lineno
                if isinstance(node, ast.keyword) and node.arg and node.arg.isupper():
                    yield node.arg, p, node.lineno
        for n, line in enumerate(source.splitlines(),1):
            for m in re.finditer(r'\$\{([A-Z_][A-Z0-9_]+)|(?:- key:|^ENV|^ARG)\s+([A-Z_][A-Z0-9_]*)',line):
                yield m[1] or m[2],p,n


def inventory():
    out = ['# Inventário de interfaces e operação', '', '[EXECUTADO] Lista derivada das declarações versionadas. O contrato OpenAPI detalhado é exportado no job de documentação.', '']
    migrations = paths(DB, 'V*.sql')
    tables = []
    for p in migrations:
        source = (ROOT/p).read_text()
        for m in re.finditer(r'\bCREATE\s+TABLE\s+(?:IF\s+NOT\s+EXISTS\s+)?(\w+)',source,re.I):
            tables.append((m[1],p,source.count('\n',0,m.start())+1))
    scripts = [p for base in ('scripts','Backend/scripts','Frontend/scripts') for p in paths(base,'*') if not ({'__pycache__','node_modules'} & set(p.parts)) and p.suffix in {'.py','.sh','.java','.js','.mjs','.sql'}]
    ui = {}
    for p in paths(JS,'*.js'):
        for n,line in enumerate((ROOT/p).read_text().splitlines(),1):
            for name in re.findall(r'\bdata-[a-z][a-z0-9-]*',line):
                ui.setdefault(name, (p,n))
    for title,rows in [('Rotas por controlador',routes()),('Variáveis sem valores',environment()),('Migrações por variante',[(p.name,p,1) for p in migrations]),('Tabelas declaradas pelas migrações',tables),('Scripts',[(str(p),p,1) for p in scripts]),('Workflows',[(p.name,p,1) for p in paths('.github/workflows','*.y*ml')]),('Seletores da interface',[(k,*v) for k,v in ui.items()])]:
        out += [f'## {title}', '', '| Identificador | Fonte |','|---|---|']
        for key,p,n in sorted(set(rows)):
            out.append(f'| `{key}` | {citation(p,n)} |')
        out.append('')
    return '\n'.join(out)


def generated():
    return {'Referencia_Backend.md':reference(JAVA,'*.java',tree_sitter_java),
            'Referencia_Frontend.md':reference(JS,'*.js',tree_sitter_javascript),
            'Inventario_Interfaces_e_Dados.md':inventory()}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,default=ROOT/'Documentacao')
    args=parser.parse_args()
    args.output.mkdir(parents=True,exist_ok=True)
    for filename,body in generated().items():
        gravar(args.output/filename, body.rstrip()+'\n')
