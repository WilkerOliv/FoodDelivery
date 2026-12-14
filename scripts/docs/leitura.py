"""Prepara as perguntas e uma seleção de guias numerados sem revelar o gabarito."""
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
DOC = ROOT / 'Documentacao'
GUIAS = (
    'README.md', 'Documentacao/Arquitetura.md', 'Documentacao/Jornadas.md',
    'Documentacao/Modelo_de_Dados.md', 'Documentacao/Estados.md',
    'Documentacao/Seguranca.md', 'Documentacao/Testes_e_operacao.md',
    'Documentacao/Recuperacao_e_banco_de_producao.md', 'Documentacao/Glossario.md',
)


def perguntas(gabarito, guias):
    blocos = re.split(r'^## (\d+)\. (.+)$', gabarito, flags=re.M)
    numeros = [int(valor) for valor in blocos[1::3]]
    if numeros != list(range(1, 21)):
        raise ValueError('A sequência de perguntas deve ir de 1 a 20.')
    questoes = []
    for numero, titulo, resposta in zip(blocos[1::3], blocos[2::3], blocos[3::3], strict=True):
        guia = re.search(r'\[Guia, linha (\d+)\]\(([^)#]+)#L(\d+)\)', resposta)
        if not guia or guia[1] != guia[3]:
            raise ValueError(f'Pergunta {numero} sem citação consistente do guia')
        linhas = guias.get('Documentacao/' + guia[2], [])
        n = int(guia[1])
        if not 1 <= n <= len(linhas) or not linhas[n-1].strip():
            raise ValueError(f'Pergunta {numero} aponta para uma linha vazia ou fora da seleção')
        fonte = re.search(r'^\[LIDO ([^:\]]+):(\d+)\]', resposta.strip())
        link = re.search(r'\[Implementação, linha (\d+)\]\(([^)#]+)#L(\d+)\)', resposta)
        if not fonte or not link or Path(link[2]).name != fonte[1] or not fonte[2] == link[1] == link[3]:
            raise ValueError(f'Pergunta {numero} com referência de implementação inconsistente')
        # Os dois links podem ser válidos separadamente e citar operações diferentes.
        alvo = f'[LIDO {fonte[1]}:{fonte[2]}]({link[2]}#L{link[3]})'
        if alvo not in linhas[n-1]:
            raise ValueError(f'Pergunta {numero} com divergência entre guia e implementação')
        questoes.append(f'{numero}. {titulo}')
    return questoes


def preparar():
    fontes = {nome: (ROOT/nome).read_text().splitlines() for nome in GUIAS}
    questoes = perguntas((DOC/'Perguntas_de_leitura.md').read_text(), fontes)
    sha = subprocess.check_output(['git','rev-parse','HEAD'], text=True, cwd=ROOT).strip()
    saida = [
        'FoodDelivery — ensaio de leitura independente',
        f'[EXECUTADO] Guias extraídos da revisão {sha}.',
        'Use apenas este texto. Responda a cada pergunta citando o nome do guia e a linha.',
        'Se faltar informação, escreva “não encontrei”. Não abra o código nem outras fontes.',
        '', *questoes,
    ]
    for nome, linhas in fontes.items():
        saida.extend(['', nome, ''])
        # A numeração permanece igual à do Git mesmo sem a ficha e os destinos dos links.
        if linhas[0] != '---':
            raise ValueError(f'Ficha ausente em {nome}')
        inicio = linhas.index('---',1) + 1
        for n, linha in enumerate(linhas[inicio:], inicio+1):
            texto = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', linha)
            if texto.strip():
                saida.append(f'{n:4d}  {texto}')
    return '\n'.join(saida) + '\n'


if __name__ == '__main__':
    Path(sys.argv[1]).write_text(preparar())
