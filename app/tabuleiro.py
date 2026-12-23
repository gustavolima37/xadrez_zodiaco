# ============================================================
# TABULEIRO
# Só desenha. Não sabe regra de xadrez, não sabe de painel.
# Recebe o Canvas pronto e pinta nele.
# ============================================================

from app.tema import (
    TEMA, TAMANHO_CASA, TAMANHO_TABULEIRO,
    MARGEM_ESQUERDA, MARGEM_TOPO, SIGNOS, COLUNAS,
    SIMBOLOS, COR_PECA_DOURADA, COR_PECA_ESCURA, FONTE_PECA,
    COR_DESTAQUE, COR_BOLINHA,
)
import chess

def desenhar_tabuleiro(canvas):
    x0 = MARGEM_ESQUERDA
    y0 = MARGEM_TOPO
    x1 = x0 + TAMANHO_TABULEIRO
    y1 = y0 + TAMANHO_TABULEIRO

    # Signos do zodíaco no topo
    for i, signo in enumerate(SIGNOS):
        x = x0 + (TAMANHO_TABULEIRO / 12) * i + (TAMANHO_TABULEIRO / 24)
        canvas.create_text(x, 20, text=signo,
                           fill=TEMA["dourado_claro"],
                           font=("DejaVu Sans", 18))

    # As 64 casas
    for linha in range(8):
        for coluna in range(8):
            cor = TEMA["casa_clara"] if (linha + coluna) % 2 == 0 else TEMA["casa_escura"]
            xa = x0 + coluna * TAMANHO_CASA
            ya = y0 + linha * TAMANHO_CASA
            canvas.create_rectangle(xa, ya, xa + TAMANHO_CASA, ya + TAMANHO_CASA,
                                    fill=cor, outline="")

    # Moldura dourada dupla
    canvas.create_rectangle(x0 - 4, y0 - 4, x1 + 4, y1 + 4,
                            outline=TEMA["dourado"], width=2)
    canvas.create_rectangle(x0 - 9, y0 - 9, x1 + 9, y1 + 9,
                            outline=TEMA["dourado"], width=1)

    # Coordenadas a-h embaixo
    for coluna, letra in enumerate(COLUNAS):
        x = x0 + coluna * TAMANHO_CASA + TAMANHO_CASA // 2
        canvas.create_text(x, y1 + 20, text=letra,
                           fill=TEMA["dourado_claro"],
                           font=("DejaVu Sans", 13, "bold"))

    # Coordenadas 8-1 nas laterais
    for linha in range(8):
        numero = str(8 - linha)
        y = y0 + linha * TAMANHO_CASA + TAMANHO_CASA // 2
        canvas.create_text(x0 - 20, y, text=numero,
                           fill=TEMA["dourado_claro"],
                           font=("DejaVu Sans", 13, "bold"))
        canvas.create_text(x1 + 20, y, text=numero,
                           fill=TEMA["dourado_claro"],
                           font=("DejaVu Sans", 13, "bold"))

# ------------------------------------------------------------
# PEÇAS
# Pergunta casa por casa pro python-chess e desenha o símbolo
# ------------------------------------------------------------
def desenhar_pecas(canvas, tabuleiro):
    for linha in range(8):
        for coluna in range(8):
            # Converte nossa linha/coluna pra casa do python-chess
            # Nossa linha 0 é o topo (fileira 8), a dele é o contrário
            casa = chess.square(coluna, 7 - linha)
            peca = tabuleiro.piece_at(casa)

            if peca is None:
                continue

            simbolo = SIMBOLOS[peca.symbol().upper()]
            cor = COR_PECA_DOURADA if peca.color == chess.WHITE else COR_PECA_ESCURA

            # Centro da casa
            x = MARGEM_ESQUERDA + coluna * TAMANHO_CASA + TAMANHO_CASA // 2
            y = MARGEM_TOPO + linha * TAMANHO_CASA + TAMANHO_CASA // 2

            # Sombra só nas douradas, pra não sumirem na casa creme
            # Nas escuras ela só borra o contorno
            if peca.color == chess.WHITE:
                canvas.create_text(x + 2, y + 2, text=simbolo,
                                   fill="#000000", font=FONTE_PECA)
            canvas.create_text(x, y, text=simbolo,
                               fill=cor, font=FONTE_PECA)

# ------------------------------------------------------------
# CONVERSÃO: pixel do clique -> casa do python-chess
# Devolve None se clicou fora do tabuleiro
# ------------------------------------------------------------
def casa_do_clique(x, y):
    coluna = (x - MARGEM_ESQUERDA) // TAMANHO_CASA
    linha = (y - MARGEM_TOPO) // TAMANHO_CASA

    if 0 <= coluna < 8 and 0 <= linha < 8:
        return chess.square(coluna, 7 - linha)
    return None

# ------------------------------------------------------------
# AJUDANTE: onde a casa fica na tela, em pixels
# ------------------------------------------------------------
def canto_da_casa(casa):
    coluna = chess.square_file(casa)
    linha = 7 - chess.square_rank(casa)
    x = MARGEM_ESQUERDA + coluna * TAMANHO_CASA
    y = MARGEM_TOPO + linha * TAMANHO_CASA
    return x, y

# ------------------------------------------------------------
# DESTAQUE da peça selecionada: borda dourada grossa
# ------------------------------------------------------------
def desenhar_destaque(canvas, casa):
    x, y = canto_da_casa(casa)
    canvas.create_rectangle(x + 3, y + 3,
                            x + TAMANHO_CASA - 3, y + TAMANHO_CASA - 3,
                            outline=COR_DESTAQUE, width=4)

# ------------------------------------------------------------
# DESTINOS: bolinha no centro, anel se for captura
# ------------------------------------------------------------
def desenhar_destinos(canvas, destinos, tabuleiro):
    for casa in destinos:
        x, y = canto_da_casa(casa)
        centro_x = x + TAMANHO_CASA // 2
        centro_y = y + TAMANHO_CASA // 2

        if tabuleiro.piece_at(casa) is not None:
            # Tem peça inimiga: anel ao redor dela
            canvas.create_oval(x + 5, y + 5,
                               x + TAMANHO_CASA - 5, y + TAMANHO_CASA - 5,
                               outline=COR_DESTAQUE, width=4)
        else:
            # Casa vazia: bolinha no centro
            raio = 11
            canvas.create_oval(centro_x - raio, centro_y - raio,
                               centro_x + raio, centro_y + raio,
                               fill=COR_BOLINHA, outline="")