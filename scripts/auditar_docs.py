"""Inventário reproduzível de uma revisão. Não lê credenciais nem consulta serviços."""
import argparse
from collections import Counter, defaultdict
import csv
from functools import cache
import hashlib
import json
from posixpath import normpath
from pathlib import PurePosixPath
import re
import subprocess
import sys
from docs.auditoria_estrutural import Extracao

BASE = '381a14b562cc7c15d9e0e17acaa7a82ba077487b'
REPORTS = {
    'Validacao_2026-11-04', 'Validacao_homologacao_publicada_2026-11-05',
    'Validacao_manual_complementar_2026-11-06', 'Ativacao_persistencia_2026-11-16',
    'Publicacao_persistente_2026-11-17', 'Modularizacao_e_validacao_2026-11-14',
    'Plano_de_conclusao', 'Engenharia_e_avaliacao', 'Fase4_banco',
}


def git(*args):
    return subprocess.check_output(['git', *args], text=True)


@cache
def conteudo(sha, path):
    return git('show',sha+':'+path)


def evidencias(sha, path, files, paths, source, line, fence):
    """Checagens de afirmações atômicas sobre o próprio snapshot, sem inferir resultados de campo."""
    if source and source in files:
        text = conteudo(sha,source)
        digest = re.search(r'SHA-256 `([a-f0-9]{64})`',line)
        if digest:
            yield 'hash do arquivo '+source, hashlib.sha256(text.encode()).hexdigest()==digest[1]
        if fence and line.strip() in text:
            yield 'trecho literal na implementação '+source, True
        for call in re.findall(r'`([A-Za-z_][\w.]*)`',line) if line.startswith('**Colaborações:') else ():
            yield 'chamada textual '+call+' em '+source, call in text
    if fence:
        return
    for n in re.findall(r'`((?:Backend|Frontend|scripts|deploy|Documentacao|\.github)/[\w./-]+)`',line):
        # Um caminho local relativo pode partir da raiz ou da pasta do manual.
        if n.rstrip('/') in {'Backend/.env','Backend/.postgres-data','Backend/data/homologacao','Backend/data/store-assets'}:
            origem = {'Backend/.env':'Backend/scripts/setup-local-postgres.sh','Backend/.postgres-data':'scripts/dev.py','Backend/data/homologacao':'scripts/homologacao.py','Backend/data/store-assets':'Backend/src/main/resources/application.yml'}[n.rstrip('/')]
            chave = n.rstrip('/').split('/')[-1]
            yield 'artefato de execução declarado em '+origem, chave in conteudo(sha,origem)
        else:
            yield 'referência de arquivo ou pasta '+n, n.rstrip('/') in paths or normpath(str(path.parent/n)) in paths
    for cmd in re.findall(r'`(?:python3?|bash) ([\w./-]+\.(?:py|sh))',line):
        yield 'entrada do comando '+cmd, cmd in files or normpath(str(path.parent/cmd)) in files
    for prefix,script in re.findall(r'`npm (?:--prefix (Frontend) )?run ([\w:-]+)`',line):
        packages = ['Frontend/package.json'] if prefix else ['package.json','Frontend/package.json']
        yield 'script npm '+script, any(script in json.loads(conteudo(sha,f)).get('scripts',{}) for f in packages if f in files)
    for target in re.findall(r'\]\(([^)]+)\)',line):
        # Na base antiga, conferir o trecho citado separadamente do defeito de portabilidade.
        match=re.search(r'/(Backend/[^:)#]+|Frontend/[^:)#]+)(?::|#L)(\d+)$',target)
        if match and match[1] in files:
            yield 'linha na fonte '+match[1]+':'+match[2], 1<=int(match[2])<=len(conteudo(sha,match[1]).splitlines())


def disposition(path):
    if PurePosixPath(path).stem in REPORTS:
        return 'ARQUIVAR'
    if path.endswith('LEIA_PRIMEIRO_REVISAO.md'):
        return 'FUNDIR'
    if 'Evidencias_' in path:
        return 'MANTER'
    return 'ATUALIZAR'


def audit(revision, out):
    sha = git('rev-parse', '--verify', revision + '^{commit}').strip()
    files = set(git('ls-tree', '-rz', '--name-only', sha).split('\0')) - {''}
    paths = files | {str(parent) for f in files for parent in PurePosixPath(f).parents}
    analise = Extracao(files, lambda path: conteudo(sha,path))
    writer = csv.writer(out, delimiter='\t', lineterminator='\n')
    writer.writerow(('documento', 'seção', 'linha', 'afirmação ou referência', 'verificação', 'resultado', 'decisão'))
    for name in sorted(paths):
        path = PurePosixPath(name)
        if not (name.startswith('Documentacao/') or name in ('Documentacao', 'README.md', 'Backend/README.md', 'Frontend/README.md', 'SECURITY.md', '.github/pull_request_template.md')):
            continue
        decision = disposition(name)
        writer.writerow((name, '', '', 'presença', 'git ls-tree ' + sha[:7], 'CONFERE', decision))
        if path.suffix not in ('.md', '.mmd') or name not in files:
            continue
        section = ''
        source = None
        fence = False
        lines = conteudo(sha,name).splitlines()
        fatos = defaultdict(list)
        for n,metodo,confere in analise.verificar(path, lines):
            fatos[n].append((metodo,confere))
        for number, raw in enumerate(lines, 1):
            line = raw.strip()
            if line.startswith('```'):
                fence = not fence
                continue
            if not line:
                continue
            if not fence and line.startswith('#'):
                if line.startswith('## '):
                    candidate=line[3:].strip()
                    source=candidate if candidate in files else None
                section = line.lstrip('# ').strip()
                if number not in fatos:
                    continue
            # O identificador permite recuperar o texto exato sem duplicar dados pessoais ou exemplos privados.
            reference = f'{sha[:7]}:{name}:{number}'
            items = fatos[number]
            items.extend(evidencias(sha,path,files,paths,source,line,fence))
            if not fence:
                for target in re.findall(r'\]\(([^)]+)\)', line):
                    if '://' in target or target.startswith(('mailto:', '#')):
                        continue
                    file = target.split('#')[0]
                    found = not file.startswith('/') and normpath(str(path.parent / file)) in paths
                    items.append(('alvo local no Git', found))
            # Um link ou comando correto não demonstra a afirmação em prosa que o acompanha.
            ref_antiga = path.stem in ('Referencia_Backend','Referencia_Frontend')
            # Rótulos de grupos não são afirmações. Os trechos que os seguem são
            # confrontados com a função correspondente e não com o arquivo inteiro.
            if ref_antiga and re.fullmatch(r'\*\*[^*]+:\*\*',line):
                continue
            if ref_antiga and line.startswith(('**Decisão de engenharia:', 'Executa a etapa ',
                                              'Consulta ou deriva ', 'Consulta persistência ',
                                              'Constrói a instância ', 'Implementação fornecida ',
                                              'Os componentes do record ')):
                items.append(('modelo de texto do gerador antigo, sem prova do comportamento',None))
            elif not items or (not ref_antiga and path.stem != 'Inventario_Interfaces_e_Dados'
                               and not fence and not line.startswith('#')):
                items.append(('texto original, exige revisão de sentido',None))
            for item, ok in items:
                status = 'NÃO VERIFICÁVEL' if ok is None else ('CONFERE' if ok else 'DIVERGE')
                writer.writerow((name,section,number,reference,item,status,decision))


def resumo(rows):
    counts = defaultdict(Counter)
    for row in rows:
        name = row['documento']
        if name.endswith(('.md','.mmd')):
            counts[name][row['resultado']] += 1
    yield '| Documento na base | Confere | Diverge | Sem prova automática | Destino |'
    yield '|---|---:|---:|---:|---|'
    for name,c in sorted(counts.items()):
        yield f"| `{BASE[:7]}:{name}` | {c['CONFERE']} | {c['DIVERGE']} | {c['NÃO VERIFICÁVEL']} | {disposition(name)} |"
    total = sum(counts.values(), Counter())
    yield f"| **Total** | {total['CONFERE']} | {total['DIVERGE']} | {total['NÃO VERIFICÁVEL']} | |"


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--revisao', default=BASE)
    parser.add_argument('--resumo',type=argparse.FileType('r', encoding='utf-8'),metavar='TSV',
                        help='imprime a tabela de resultados por documento a partir da matriz')
    parser.add_argument('--conferir-atual',type=str,metavar='DIRETORIO',help='executa também as comparações com API, banco e índices da árvore atual')
    args = parser.parse_args()
    if args.resumo:
        print('\n'.join(resumo(csv.DictReader(args.resumo,delimiter='\t'))))
    elif args.conferir_atual:
        import verificar_docs as atual
        from pathlib import Path
        atual.gerados()
        atual.artefatos(Path(args.conferir_atual))
    else:
        audit(args.revisao, sys.stdout)
