# ============================================================
# TEMA E MEDIDAS
# Na V2, troca cor/fonte aqui sem mexer no resto do código
# ============================================================

TEMA = {
    "fundo": "#0B1226",
    "painel": "#101A33",
    "casa_clara": "#E8DCC0",
    "casa_escura": "#22345E",
    "dourado": "#C9A227",
    "dourado_claro": "#E3C766",
    "texto": "#E8DCC0",
    "texto_suave": "#9AA7C7",
}

# Medidas do tabuleiro: casa de 80px x 8 = 640px
TAMANHO_CASA = 80
TAMANHO_TABULEIRO = TAMANHO_CASA * 8
MARGEM_ESQUERDA = 36
MARGEM_TOPO = 44
MARGEM_DIREITA = 36
MARGEM_BAIXO = 36

LARGURA_CANVAS = MARGEM_ESQUERDA + TAMANHO_TABULEIRO + MARGEM_DIREITA
ALTURA_CANVAS = MARGEM_TOPO + TAMANHO_TABULEIRO + MARGEM_BAIXO

SIGNOS = ["♈", "♉", "♊", "♋", "♌", "♍", "♎", "♏", "♐", "♑", "♒", "♓"]
COLUNAS = ["a", "b", "c", "d", "e", "f", "g", "h"]

# ------------------------------------------------------------
# PEÇAS
# Símbolo preenchido pros dois lados, quem diferencia é a cor:
# douradas embaixo (brancas), escuras em cima (pretas)
# ------------------------------------------------------------
SIMBOLOS = {
    "K": "♚",  # rei
    "Q": "♛",  # dama
    "R": "♜",  # torre
    "B": "♝",  # bispo
    "N": "♞",  # cavalo
    "P": "♟",  # peão
}

COR_PECA_DOURADA = "#C9A227"
COR_PECA_ESCURA = "#10182E"
FONTE_PECA = ("DejaVu Sans", 52)

# Destaque da casa selecionada e bolinha de destino
COR_DESTAQUE = "#E3C766"
COR_BOLINHA = "#0B1226"