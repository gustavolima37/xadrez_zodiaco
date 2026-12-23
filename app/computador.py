# ============================================================
# COMPUTADOR
# O Seguidor de Hades. Olha todos os lances legais,
# simula cada um numa cópia do tabuleiro e escolhe
# o que deixa ele em melhor situação de material.
# ============================================================

import random

import chess

VALORES = {
    chess.PAWN: 1, chess.KNIGHT: 3, chess.BISHOP: 3,
    chess.ROOK: 5, chess.QUEEN: 9, chess.KING: 0,
}

def _material(tabuleiro, cor):
    total = 0
    for tipo, valor in VALORES.items():
        total += valor * len(tabuleiro.pieces(tipo, cor))
    return total

def escolher_lance(tabuleiro):
    melhor_pontuacao = None
    melhores = []

    for lance in tabuleiro.legal_moves:
        # Simula o lance numa cópia, sem mexer no jogo de verdade
        copia = tabuleiro.copy()
        copia.push(lance)

        if copia.is_checkmate():
            return lance  # achou mate, nem pensa mais

        # Quanto material ele tem a mais que tu depois do lance
        pontuacao = _material(copia, chess.BLACK) - _material(copia, chess.WHITE)

        # Bônus pequeno por dar xeque, pra ele ser agressivo
        if copia.is_check():
            pontuacao += 0.5

        # Empate de pontuação: guarda todos e sorteia depois,
        # pra ele não jogar sempre igual
        if melhor_pontuacao is None or pontuacao > melhor_pontuacao:
            melhor_pontuacao = pontuacao
            melhores = [lance]
        elif pontuacao == melhor_pontuacao:
            melhores.append(lance)

    return random.choice(melhores)