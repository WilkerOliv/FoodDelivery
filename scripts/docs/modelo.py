"""Transforma o catálogo do tbls em documentação estável, sem a URL da conexão."""
import json
import sys
from pathlib import Path


def render(schema):
    tables = sorted(schema['tables'], key=lambda t: t['name'])
    result = ['# Catálogo PostgreSQL', '', f'[EXECUTADO] {len(tables)} tabelas, incluindo o histórico do Flyway. Extração por tbls após aplicar as migrações em banco descartável.', '']
    edges = set()
    for table in tables:
        name = table['name']
        result += [f'## {name}', '', '| Coluna | Tipo | Aceita nulo |', '|---|---|---|']
        for col in table['columns']:
            result.append(f"| `{col['name']}` | `{col['type']}` | {'sim' if col.get('nullable') else 'não'} |")
        result += ['', 'Restrições do banco', '']
        for rule in sorted(table.get('constraints', []), key=lambda x: x['name']):
            rule_text = rule.get('def', '').replace('|', '\\|').replace('\n', ' ')
            result.append(f"- `{rule['name']}` — {rule_text}")
        result.append('')
    for relation in schema.get('relations', []):
        if not relation.get('virtual'):
            edges.add((relation['table'], relation['parent_table']))
    result += ['## Relações por chave estrangeira', '', '[EXECUTADO] Cada seta vai da tabela que guarda a chave à tabela referenciada.', '', '```mermaid', 'flowchart LR']
    result.extend(f'    {a} --> {b}' for a,b in sorted(edges))
    return '\n'.join(result + ['```', ''])


if __name__ == '__main__':
    data, output = map(Path, sys.argv[1:])
    (output/'Catalogo_PostgreSQL.md').write_text(render(json.loads(data.read_text())))
