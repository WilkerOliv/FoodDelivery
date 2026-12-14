"""Preserva a ficha de verificação ao atualizar somente o corpo gerado."""
def separar(texto):
    if texto.startswith('---\n'):
        cabecalho, fim, corpo = texto[4:].partition('\n---\n')
        if fim:
            return cabecalho, corpo.lstrip('\n')
    return '', texto


def gravar(caminho, corpo):
    ficha = separar(caminho.read_text())[0] if caminho.exists() else ''
    caminho.write_text(('---\n' + ficha + '\n---\n\n' if ficha else '') + corpo)
