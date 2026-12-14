"""Confronta as antigas referências com as fontes do mesmo commit, sem executá-las."""
from collections import defaultdict
from dataclasses import dataclass
import hashlib
import re

import generate_reference as ref


def compact(text):
    return ' '.join(text.split())


@dataclass
class Funcao:
    nome: str
    linha: int
    assinatura: str
    corpo: str
    chamadas: list


def funcoes(path, text):
    grammar = ref.tree_sitter_java if path.endswith('.java') else ref.tree_sitter_javascript
    tree = ref.Parser(ref.Language(grammar.language())).parse(text.encode())
    if tree.root_node.has_error:
        raise ValueError('Não foi possível analisar ' + path)
    for node in ref.walk(tree.root_node):
        if node.type not in ref.KINDS:
            continue
        name = node.child_by_field_name('name')
        if not name and node.parent and node.parent.type == 'variable_declarator':
            name = node.parent.child_by_field_name('name')
        line, col = node.start_point
        label = name.text.decode() if name else f'callback@{line+1}:{col+1}'
        body = node.child_by_field_name('body')
        size = body.start_byte - node.start_byte if body else len(node.text)
        calls = []
        if body:
            for child in ref.walk(body):
                if child.type in ('method_invocation','call_expression'):
                    call = child.text.decode().split('(', 1)[0]
                    if call not in calls:
                        calls.append(call)
        yield Funcao(label, line+1, compact(node.text[:size].decode()),
                     compact(node.text.decode()), list(map(compact,calls)))


class Extracao:
    def __init__(self, files, read):
        self.read = read
        self.files = files
        self.blocos = defaultdict(list)
        self.totais = {}
        self.migracoes = set()
        self.tabelas = set()
        for path in files:
            sql = re.search(r'^Backend/src/main/resources/db/[^/]+/V(\d+)__.*\.sql$', path)
            if sql:
                self.migracoes.add(int(sql[1]))
                self.tabelas.update(re.findall(r'CREATE\s+TABLE\s+(?:IF\s+NOT\s+EXISTS\s+)?(\w+)', read(path), re.I))
        for area, prefix, ext in [('Backend','Backend/src/main/java/','.java'),('Frontend','Frontend/src/','.js')]:
            digest = hashlib.sha256()
            total = 0
            sources = sorted(f for f in files if f.startswith(prefix) and f.endswith(ext))
            for path in sources:
                text = read(path)
                digest.update(path.encode()+text.encode())
                for function in funcoes(path, text):
                    self.blocos[path,function.nome,function.linha].append(function)
                    total += 1
            self.totais[area] = len(sources),total,digest.hexdigest()

    def referencias(self, area, lines):
        source = None
        candidates = []
        fence = False
        block = ''
        for n, line in enumerate(lines, 1):
            line = line.strip()
            if line.startswith('## '):
                source = line[3:]
                candidates = []
                block = ''
            if line.startswith('### '):
                title = re.fullmatch(r'### (.+) — linha (\d+)', line)
                candidates = self.blocos.get((source,title[1],int(title[2])),[]) if title else []
                yield n, 'nome e linha da função na árvore sintática', bool(candidates)
                block = 'assinatura'
            if line.startswith('```'):
                fence = not fence
                continue
            totals = re.search(r'\*\*(\d+) arquivos e (\d+) funções explícitas\*\*.*`([a-f0-9]{64})`',line)
            if totals:
                count,functions,digest = self.totais[area]
                yield n, f'arquivos da área no Git ({count})', count == int(totals[1])
                yield n, f'funções na árvore sintática ({functions})', functions == int(totals[2])
                yield n, 'hash agregado de caminhos e conteúdo', digest == totals[3]
            if not line or source not in self.files:
                continue
            if line.startswith('**'):
                block = line.split(':',1)[0].strip('*')
            if line.startswith('**Colaborações:'):
                actual = ['**Colaborações:** '+'; '.join('`'+call+'`' for call in c.chamadas)+'.' for c in candidates]
                yield n, 'lista de chamadas da função citada, na ordem da árvore', line in actual
            elif fence and block == 'assinatura':
                yield n, 'assinatura na função citada', any(line == c.assinatura for c in candidates)
            elif fence and block.startswith('Contrato de dados'):
                yield n, 'declaração de dados ou enumeração no arquivo', line in self.read(source)
            elif fence or line.startswith('- `'):
                literal = line if fence else line[3:-1].replace('\\`','`')
                yield n, 'trecho na função citada, incluindo funções internas', any(compact(literal) in c.corpo for c in candidates)

    def inventario(self, lines):
        source = None
        for n, line in enumerate(lines, 1):
            hit = re.search(r'/(Backend/[^:)]+|Frontend/[^:)]+):(\d+)\)', line)
            if hit:
                source = hit[1]
                if source not in self.files:
                    yield n, 'arquivo da entrada do inventário',False
                    continue
                attr = re.search(r'\| `(data-[\w-]+)`',line)
                method = re.match(r'- \[(\w+)\]',line)
                if attr:
                    content = self.read(source).splitlines()
                    yield n, 'seletor na linha indicada', 0 < int(hit[2]) <= len(content) and attr[1] in content[int(hit[2])-1]
                if method:
                    yield n, 'método do controlador na linha indicada', (source,method[1],int(hit[2])) in self.blocos
            decl = re.search(r'- (Classe|Método): `(.+)`$',line)
            if decl and source in self.files:
                yield n, 'declaração HTTP no controlador', decl[2] in compact(self.read(source))
            ddl = re.search(r'/(Backend/src/main/resources/db/[^)]*\.sql)\) \| (\d+) instruções',line)
            if ddl:
                sql = self.read(ddl[1]) if ddl[1] in self.files else ''
                yield n, 'segmentos SQL separados por ponto e vírgula', sum(bool(s.strip()) for s in sql.split(';')) == int(ddl[2])
            latest = re.search(r'Flyway executa a sequência V1–V(\d+)',line)
            if latest:
                yield n,'versões SQL na árvore', self.migracoes == set(range(1,int(latest[1])+1))

    def verificar(self, path, lines):
        if path.stem in ('Referencia_Backend','Referencia_Frontend'):
            yield from self.referencias(path.stem.split('_')[1], lines)
        elif path.stem == 'Inventario_Interfaces_e_Dados':
            yield from self.inventario(lines)
        elif path.stem == 'Modelo_de_Dados':
            for n,line in enumerate(lines, 1):
                if line.startswith('**Banco:**') and 'versões comuns' in line:
                    upper = re.findall(r'–V(\d+)',line)
                    if upper and self.migracoes:
                        yield n, 'última migração disponível V'+str(max(self.migracoes)), int(upper[-1]) == max(self.migracoes)
                table = re.match(r'^\| `(\w+)` \|',line)
                if table and table[1] == 'flyway_schema_history':
                    yield n, 'histórico mantido pelo Flyway, fora do DDL de negócio', None
                elif table:
                    yield n, 'tabela declarada na migração', table[1] in self.tabelas
