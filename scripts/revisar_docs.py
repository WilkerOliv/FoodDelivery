"""Aplica os pareceres editoriais às lacunas da matriz de 381a14b, sem alterar a matriz."""
import ast
from collections import Counter
import csv
from functools import cache
import hashlib
from pathlib import Path
import re
import sys

from auditar_docs import BASE, conteudo, git
from docs.auditoria_estrutural import funcoes, compact

FONTES = 'b61ac77ff4bca28f418053954d824e8b6863e70a'
GERADOR = 'scripts/generate_reference.py'
CATALOGO = 'Documentacao/Catalogo_PostgreSQL.md'
DADOS = Path(__file__).parent / 'docs'
# Hash dos pares (identificador, método) ordenados. O histórico não muda com a revisão.
UNIVERSO = '163e70be3767f233f3ce1e916baa0a8b8bedc14fb2140ea2ef9188088e99aa00'
ROTULOS = {'CONFERE', 'DIVERGE', 'PARCIAL', 'ESTRUTURA', 'ORIENTAÇÃO', 'SEM COMPROVAÇÃO', 'RETRATO'}
REFERENCIAS = {'Documentacao/Referencia_Backend.md', 'Documentacao/Referencia_Frontend.md'}


@cache
def linhas(sha, arquivo):
    return conteudo(sha, arquivo).splitlines()


def ler(nome):
    with (DADOS / nome).open(encoding='utf-8', newline='') as entrada:
        yield from csv.DictReader(entrada, delimiter='\t')


def indexar(registros, contextos=False):
    por_chave = {}
    for r in registros:
        for fonte in r['fontes'].split():
            caminho, n = fonte.rsplit(':', 1)
            texto = linhas(FONTES, caminho)
            if not 1 <= int(n) <= len(texto) or not texto[int(n)-1].strip():
                raise ValueError('Referência inválida no parecer ' + fonte)
        if not r['fontes'].strip() or not r['fundamento'].strip():
            raise ValueError('Parecer sem evidência ou fundamento')
        if contextos:
            chaves = [r['grupo']]
        else:
            if r['parecer'] not in ROTULOS:
                raise ValueError('Parecer desconhecido ' + r['parecer'])
            chaves = [(r['documento'], int(n)) for n in r['linhas'].split(',')]
        for chave in chaves:
            if chave in por_chave:
                raise ValueError(f'Parecer duplicado para {chave}')
            por_chave[chave] = r
    return por_chave


def universo(matriz):
    pendentes = [r for r in matriz if r['resultado'] == 'NÃO VERIFICÁVEL']
    resumo = hashlib.sha256()
    chaves = set()
    for r in pendentes:
        endereco = f"{BASE[:7]}:{r['documento']}:{r['linha']}"
        chave = endereco + '\t' + r['verificação']
        if endereco != r['afirmação ou referência'] or chave in chaves:
            raise ValueError('Identificador adulterado ou repetido ' + endereco)
        chaves.add(chave)
        resumo.update((chave+'\n').encode())
    if resumo.hexdigest() != UNIVERSO:
        raise ValueError('Conjunto de pendências diferente da base revisada')
    return pendentes


@cache
def legado():
    # Examinar as constantes sem importar ou executar o programa histórico.
    arvore = ast.parse(conteudo(BASE, GERADOR))
    mapa = next(n.value for n in arvore.body if isinstance(n, ast.Assign)
                and n.targets[0].id == 'CONTEXT')
    textos = ast.literal_eval(mapa)
    posicoes = {chave.value: chave.lineno for chave in mapa.keys}
    alternativas = next(n for n in ast.walk(arvore) if isinstance(n, ast.Dict) and n.lineno == 81)
    textos.update(ast.literal_eval(alternativas))
    for grupo in ('fooddelivery', 'outros'):
        textos[grupo] = next(n.value for n in ast.walk(arvore) if isinstance(n, ast.Constant)
                             and n.lineno == 81 and str(n.value).startswith('Inicialização'))
    textos['api-java'] = textos['api']
    posicoes['api-java'] = posicoes['api']
    return textos, posicoes


def grupo(caminho):
    p = Path(caminho)
    if p.suffix == '.java':
        return 'api-java' if p.parent.name == 'api' else p.parent.name
    if p.parent.name in ('views', 'features'):
        return p.parent.name
    return p.stem if p.stem in legado()[0] else 'outros'


@cache
def indice(nome):
    return {(f.nome, f.linha): f for f in funcoes(nome, conteudo(BASE, nome))}


def fonte(caminho, n):
    return f'{BASE[:7]}:{caminho}:{n}'


def gerado(doc, numero, contextos, usados):
    texto = linhas(BASE, doc)
    linha = texto[numero-1]
    if numero == 5:
        return 'PARCIAL', fonte(GERADOR,72), 'A referência cobre declarações explícitas. Não inventaria todo comportamento herdado.', ''
    cab = next(i for i in range(numero-2, -1, -1) if texto[i].startswith('## '))
    arquivo = texto[cab][3:]
    trecho = linhas(BASE, arquivo)
    bloco = texto[cab:numero-1]
    titulo = next((t for t in reversed(bloco) if t.startswith('### ')), '')
    declaracao = re.fullmatch(r'### (.+) — linha (\d+)', titulo)
    simbolo = indice(arquivo).get((declaracao[1],int(declaracao[2]))) if declaracao else None
    local = fonte(arquivo, simbolo.linha) if simbolo else ''
    decisao = linha.startswith('**Decisão de engenharia:**')
    if decisao or numero == cab + 3:
        chave = grupo(arquivo)
        usados.add(chave)
        textos, pos = legado()
        if linha != textos[chave] and not (decisao and linha.startswith('**Decisão de engenharia:** '+textos[chave]+' ')):
            raise ValueError(f'Contexto diferente em {doc}:{numero}')
        r = contextos[chave]
        provas = [fonte(GERADOR, pos.get(chave,81)), fonte(GERADOR,119 if decisao else 82)]
        if local:
            provas.append(local)
        if chave in {'api-java', 'outros'}:
            rotulo = 'DIVERGE'
        else:
            rotulo = 'CONTEXTO'
        motivo = r['fundamento'] + (' O gerador repete a regra da área como decisão da função.' if decisao else '')
        if decisao and not simbolo:
            rotulo = 'DIVERGE'
            motivo += ' Símbolo não localizado na posição indicada.'
        return rotulo, ' '.join(provas), motivo, r['fontes']
    if linha.startswith('Sem função explícita'):
        n = next(i for i,t in enumerate(trecho,1) if re.search(r'\b(enum|interface|record|class)\s+\w+',t))
        return ('DIVERGE' if indice(arquivo) else 'CONFERE', fonte(GERADOR,120)+' '+fonte(arquivo,n),
                'Contagem de funções explícitas na árvore sintática do arquivo: '+str(len(indice(arquivo)))+'.', '')
    if linha.startswith('Os componentes do record'):
        inicio = len(bloco) - 1 - bloco[::-1].index('```java')
        contrato = compact(' '.join(bloco[inicio+1:-1]))
        m = re.search(r'\b(record|enum)\s+(\w+)', contrato)
        n = next((i for i,t in enumerate(trecho,1) if m and m[0] in t), None)
        if not n or contrato not in compact(' '.join(trecho)):
            return 'DIVERGE', fonte(GERADOR,86), 'A declaração antiga não coincide com o contrato da fonte.', ''
        motivo = ('A enumeração delimita constantes. Não estabelece quais transições são permitidas.'
                  if m[1]=='enum' else 'O record declara campos. O cabeçalho sozinho não prova validação na entrada.')
        return 'PARCIAL', fonte(GERADOR,86)+' '+fonte(arquivo,n), motivo, ''
    modelos = (
        ('Executa a etapa',67,'O gerador divide o nome em palavras. Não explica o efeito nem o evento real.'),
        ('Consulta ou deriva',64,'O prefixo get ou is não garante leitura pura nem acesso público.'),
        ('Consulta persistência',65,'O prefixo não comprova persistência, ordenação ou bloqueio. Conferir a consulta.'),
        ('Constrói a instância',63,'Construtor identificado. A orientação de autorização não descreve sua implementação.'),
        ('Implementação fornecida',118,'Método sem corpo. O contrato da interface não determina sozinho a consulta executada.'),
    )
    n, motivo = next((n,m) for prefixo,n,m in modelos if linha.startswith(prefixo))
    if not simbolo:
        outras = [i for nome,i in indice(arquivo) if nome == declaracao[1]]
        provas = [fonte(GERADOR,n), fonte(doc,cab+1)]
        motivo = 'O nome e a posição citados não identificam uma função nessa versão do arquivo.'
        if outras:
            provas.extend(fonte(arquivo,i) for i in outras)
            motivo += ' Ver as ocorrências do mesmo nome, sem presumir equivalência de assinatura.'
        return 'DIVERGE', ' '.join(provas), motivo, ''
    if n == 118 and 'extends JpaRepository' not in '\n'.join(trecho):
        return 'DIVERGE', fonte(GERADOR,n)+' '+local, 'A interface de mídia não é um repositório Spring Data. O contrato não determina SQL.', ''
    if n == 65 and not arquivo.endswith('Repository.java'):
        return 'PARCIAL', fonte(GERADOR,n)+' '+local, 'O prefixo é usado fora de repositório. Não deduzir SQL a partir do nome.', ''
    return 'MODELO', fonte(GERADOR,n)+' '+local, motivo, ''


def provas(refs):
    return ' '.join(f'{FONTES[:7]}:{ref}' for ref in refs.split())


def detalhar(pendentes):
    arquivos = git('ls-tree','-r','--name-only',FONTES,'Backend/src/main/resources/db').splitlines()
    pareceres = indexar(ler('pareceres.tsv'))
    contextos = indexar(ler('contextos.tsv'), True)
    usados = set()
    tabelas = {t[10:]:i for i,t in enumerate(linhas(FONTES,CATALOGO),1) if t.startswith('## public.')}
    for r in pendentes:
        doc, n = r['documento'], int(r['linha'])
        texto = linhas(BASE,doc)[n-1]
        fontes = ''
        if doc in REFERENCIAS:
            rotulo, fontes, motivo, extras = gerado(doc, n, contextos, usados)
        elif r['verificação'].startswith('histórico mantido pelo Flyway'):
            rotulo, extras = 'CONFERE', f"{CATALOGO}:{tabelas['flyway_schema_history']}"
            motivo = 'Tabela mantida pelo Flyway no banco migrado, fora dos CREATE TABLE do domínio.'
        else:
            item = pareceres.pop((doc,n))
            rotulo, extras, motivo = item['parecer'], item['fontes'], item['fundamento']
            if doc.endswith('Modelo_de_Dados.md') and 28 <= n <= 47:
                nome = texto.split('|')[1].strip(' `')
                extras = f'{CATALOGO}:{tabelas[nome]}'
            if doc.endswith('Modelo_de_Dados.md') and (84 <= n <= 100 or n in (118,122,126) or 130 <= n <= 134):
                v = {118:24,122:25,126:26}.get(n, n-77 if n<101 else n-103)
                versoes = [f+':1' for f in arquivos if f'/V{v}__' in f]
                if not versoes:
                    raise ValueError(f'Falta a migração V{v}')
                extras += ' '+' '.join(versoes)
        evidencia = ' '.join(filter(None,(fontes,provas(extras))))
        etiqueta = '[NÃO VERIFICADO]' if rotulo in ('RETRATO','SEM COMPROVAÇÃO') else '[LIDO]'
        yield [doc,r['seção'],n,r['afirmação ou referência'],r['verificação'],r['decisão'],
               rotulo,etiqueta,evidencia,motivo,hashlib.sha256(texto.encode()).hexdigest()]
    if pareceres or set(contextos)!=usados:
        raise ValueError(f'Pareceres sem registro: {list(pareceres)[:3]} {set(contextos)-usados}')


def revisar(entrada, saida):
    dados = list(detalhar(universo(csv.DictReader(entrada,delimiter='\t'))))
    out = csv.writer(saida,delimiter='\t',lineterminator='\n')
    out.writerow(['documento','seção','linha','referência','verificação original','destino','parecer',
                  'etiqueta','fontes','fundamento','sha256 da linha UTF-8 sem quebra'])
    out.writerows(dados)
    return Counter(r[6] for r in dados)


def quadro(totais):
    tabela = ['| Parecer | Registros |','|---|---:|']
    tabela.extend(f'| {nome} | {n} |' for nome,n in sorted(totais.items()))
    tabela.append(f'| **Total revisado** | **{sum(totais.values())}** |')
    return '\n'.join(tabela)


if __name__ == '__main__':
    with open(sys.argv[1],encoding='utf-8') as entrada, open(sys.argv[2],'w',encoding='utf-8') as saida:
        totais = revisar(entrada, saida)
        print(quadro(totais))
