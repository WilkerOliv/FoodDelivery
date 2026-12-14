"""Inventário reproduzível de uma revisão. Não lê credenciais nem consulta serviços."""
import argparse
import csv
from pathlib import PurePosixPath
import re
import subprocess
import sys

BASE = '381a14b562cc7c15d9e0e17acaa7a82ba077487b'
REPORTS = {
    'Validacao_2026-11-04', 'Validacao_homologacao_publicada_2026-11-05',
    'Validacao_manual_complementar_2026-11-06', 'Ativacao_persistencia_2026-11-16',
    'Publicacao_persistente_2026-11-17', 'Modularizacao_e_validacao_2026-11-14',
    'Plano_de_conclusao',
}


def git(*args):
    return subprocess.check_output(['git', *args], text=True)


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
        fence = False
        for number, raw in enumerate(git('show', sha + ':' + name).splitlines(), 1):
            line = raw.strip()
            if line.startswith('```'):
                fence = not fence
                continue
            if not line:
                continue
            if not fence and line.startswith('#'):
                section = line.lstrip('# ').strip()
                continue
            # O identificador permite recuperar o texto exato sem duplicar dados pessoais ou exemplos privados.
            reference = f'{sha[:7]}:{name}:{number}'
            writer.writerow((name, section, number, reference, 'texto original; exige revisão de sentido', 'NÃO VERIFICÁVEL', decision))
            if fence:
                continue
            for target in re.findall(r'\]\(([^)]+)\)', line):
                if '://' in target or target.startswith(('mailto:', '#')):
                    continue
                from posixpath import normpath
                file = target.split('#')[0]
                found = not file.startswith('/') and normpath(str(path.parent / file)) in paths
                writer.writerow((name, section, number, reference, 'alvo local no Git', 'CONFERE' if found else 'DIVERGE', decision))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--revisao', default=BASE)
    args = parser.parse_args()
    audit(args.revisao, sys.stdout)
