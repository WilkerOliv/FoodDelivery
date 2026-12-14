"""Extrai assinaturas e trechos observados no código. Não executa as funções."""
from pathlib import Path
import hashlib
import re
from tree_sitter import Language, Parser
import tree_sitter_java
import tree_sitter_javascript

import subprocess
from datetime import date
import sys
ROOT=Path(__file__).resolve().parents[2]
OUTPUT=Path(sys.argv[1]); OUTPUT.mkdir(parents=True, exist_ok=True)
REVISAO = subprocess.check_output(['git', 'rev-parse', 'HEAD'], text=True, cwd=ROOT).strip()
def walk(node):
    yield node
    for child in node.named_children: yield from walk(child)

def compact(value): return re.sub(r'\s+',' ',value).strip()

def generate(language,files,filename):
    parser=Parser(Language((tree_sitter_java if language=='java' else tree_sitter_javascript).language()))
    title='backend Java' if language=='java' else 'frontend JavaScript'
    folder = 'Backend/src/main/java' if language == 'java' else 'Frontend/src'
    out = ['---', 'status: atual', f"verificado_em: '{date.today().isoformat()}'",
           f'commit: {REVISAO}', f'fontes: ["{folder}", "scripts/docs/referencia_detalhada.py"]',
           '---', '', f'# Referência de funções — {title}', '',
           '[EXECUTADO] A extração inclui os trechos de funções internas. As chamadas e condições descrevem o que está escrito. Para saber quem pode executar cada ação e como ela falha, consulte os [módulos](Modulos.md) e as [jornadas](Jornadas.md).', '',
           '[LIDO referencia_detalhada.py:1] Para gerar os detalhes, execute `python3 scripts/docs/referencia_detalhada.py caminho-de-saida` na raiz. Abra os arquivos em Documentacao na mesma revisão para usar os links.', '']
    count=0
    digest=hashlib.sha256()
    for path in files:
        data=path.read_bytes();digest.update(str(path.relative_to(ROOT)).encode()+data)
        tree=parser.parse(data)
        if tree.root_node.has_error: raise RuntimeError(f'Falha de análise: {path}')
        txt=lambda n: data[n.start_byte:n.end_byte].decode()
        rel=path.relative_to(ROOT)
        out += [f'## {rel}', '', f'[LIDO {path.name}:1](../{rel.as_posix()}#L1) · SHA-256 `{hashlib.sha256(data).hexdigest()}`','']
        declarations=[n for n in walk(tree.root_node) if n.type in ('record_declaration','enum_declaration')]
        for n in declarations:
            header=txt(n).split('{',1)[0]
            out += ['**Contrato de dados/estados:**',f'```{language}',header.strip(),'```','']
        types={'method_declaration','constructor_declaration','compact_constructor_declaration'} if language=='java' else {'function_declaration','arrow_function','function_expression','method_definition','generator_function_declaration'}
        funcs=[n for n in walk(tree.root_node) if n.type in types]
        for n in funcs:
            count+=1; body=n.child_by_field_name('body'); name_node=n.child_by_field_name('name')
            name=txt(name_node) if name_node else ''
            if not name and n.parent and n.parent.type=='variable_declarator':
                field=n.parent.child_by_field_name('name');name=txt(field) if field else ''
            if not name: name=f'callback@{n.start_point.row+1}:{n.start_point.column+1}'
            source=txt(n);signature=compact(data[n.start_byte:body.start_byte].decode() if body else source)
            children=list(walk(body)) if body else []
            calls=[]
            for c in children:
                if c.type in ('method_invocation','call_expression'):
                    call=txt(c).split('(',1)[0]
                    if call not in calls:calls.append(call)
            returns=[compact(txt(c)) for c in children if c.type=='return_statement']
            guards=[compact(txt(c)) for c in children if c.type=='throw_statement']
            conditions=[]
            for c in children:
                if c.type in ('if_statement','ternary_expression'):
                    condition=c.child_by_field_name('condition')
                    if condition is not None:
                        value=compact(txt(condition))
                        if value not in conditions:conditions.append(value)
            effects=[line.strip() for line in source.splitlines() if re.search(r'\.save\(|\.delete|\.set[A-Z]|\.update|\.send|\.transition|\.paid\(|\.advance|\.requestFullRefund|\.innerHTML\s*=|\.textContent\s*=|localStorage\.|sessionStorage\.|\.addEventListener|\.fetch\(|await api\(',line)]
            out += [f'### {name} — linha {n.start_point.row+1}', '', f'[LIDO {path.name}:{n.start_point.row+1}](../{rel.as_posix()}#L{n.start_point.row+1})', '',f'```{language}',signature,'```','']
            if calls:out += ['**Colaborações:** '+ '; '.join(f'`{compact(c)}`' for c in calls)+'.','']
            if guards:out += ['**Rejeições locais:**']+['- `'+g.replace('`','\\`')+'`' for g in guards]+['']
            if conditions:out += ['**Decisões condicionais examinadas:**']+['- `'+c.replace('`','\\`')+'`' for c in conditions]+['']
            if returns:out += ['**Saída declarada:**']+['- `'+r.replace('`','\\`')+'`' for r in returns]+['']
            if effects:out += ['**Efeitos identificados no corpo (inclui callbacks internos):**',f'```{language}', '\n'.join(dict.fromkeys(effects)),'```','']
            if not body:
                out += ['[EXECUTADO] Declaração sem corpo local.', '']
        if not funcs:
            out += ['[EXECUTADO] Nenhuma função explícita encontrada pelos tipos de declaração examinados.', '']
    out.insert(9, f'[EXECUTADO] **{len(files)} arquivos e {count} funções explícitas**. Hash agregado `{digest.hexdigest()}`.\n')
    (OUTPUT/filename).write_text('\n'.join(out)+'\n')
    print(filename,len(files),count)

generate('java',sorted((ROOT/'Backend/src/main/java').rglob('*.java')),'Detalhes_Backend.md')
generate('javascript',sorted((ROOT/'Frontend/src').rglob('*.js')),'Detalhes_Frontend.md')

