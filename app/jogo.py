# ============================================================
# JOGO
# Estado e regras ficam no python-chess.
# A interface só desenha o que este arquivo diz.
# ============================================================

import chess

class Jogo:
    def __init__(self):
        self.tabuleiro = chess.Board()

    # --------------------------------------------------------
    # CONSULTAS
    # --------------------------------------------------------
    def peca_em(self, casa):
        return self.tabuleiro.piece_at(casa)

    def eh_vez_da_peca(self, casa):
        peca = self.peca_em(casa)
        return peca is not None and peca.color == self.tabuleiro.turn

    def destinos_legais(self, casa):
        # Filtra só os lances legais que saem dessa casa
        return [lance.to_square for lance in self.tabuleiro.legal_moves
                if lance.from_square == casa]

    # --------------------------------------------------------
    # AÇÃO
    # --------------------------------------------------------
    def tentar_mover(self, origem, destino):
        lance = chess.Move(origem, destino)
        promocao = False

        if lance not in self.tabuleiro.legal_moves:
            lance = chess.Move(origem, destino, promotion=chess.QUEEN)
            promocao = True

        if lance not in self.tabuleiro.legal_moves:
            return None

        # Tudo isso precisa ser lido ANTES do push,
        # depois que move, a peça capturada já sumiu
        peca = self.tabuleiro.piece_at(origem)
        capturada = self.tabuleiro.piece_at(destino)

        # Valores pra detectar sacrifício depois
        valores = {chess.PAWN: 1, chess.KNIGHT: 3, chess.BISHOP: 3,
                   chess.ROOK: 5, chess.QUEEN: 9, chess.KING: 0}

        info = {
            "peca": peca.symbol().upper(),
            "capturada": capturada.symbol().upper() if capturada else None,
            "roque": self.tabuleiro.is_castling(lance),
            "promocao": promocao,
            "en_passant": self.tabuleiro.is_en_passant(lance),
            "douradas": peca.color == chess.WHITE, 
            "valor_peca": valores[peca.piece_type],
            "valor_capturada": valores[capturada.piece_type] if capturada else 0,
        }

        # No en passant a casa de destino tá vazia,
        # então a gente corrige o relatório na mão
        if info["en_passant"]:
            info["capturada"] = "P"
            info["valor_capturada"] = 1

        # Peças inimigas já cravadas ANTES do lance,
        # pra gente só comemorar cravada nova
        cravadas_antes = {
            casa for casa in chess.SQUARES
            if self.tabuleiro.piece_at(casa)
            and self.tabuleiro.piece_at(casa).color != peca.color
            and self.tabuleiro.is_pinned(not peca.color, casa)
        }

        self.tabuleiro.push(lance)

        # ----------------------------------------------------
        # LEITURA DE BATALHA
        # Depois do push, o turno já trocou: tabuleiro.turn
        # agora é o inimigo de quem acabou de mover
        # ----------------------------------------------------
        inimigo = self.tabuleiro.turn
        meu_lado = not inimigo

        # Garfo: quantas peças valiosas a peça movida ataca
        alvos = []
        for casa_atacada in self.tabuleiro.attacks(destino):
            alvo = self.tabuleiro.piece_at(casa_atacada)
            if alvo and alvo.color == inimigo and alvo.piece_type in (
                chess.QUEEN, chess.ROOK, chess.KING,
            ):
                alvos.append(alvo.piece_type)
        info["garfo"] = len(alvos) >= 2

        # Invasão: chegou nas duas últimas fileiras do inimigo
        fileira = chess.square_rank(destino)
        info["invasao"] = fileira >= 6 if meu_lado == chess.WHITE else fileira <= 1

        # Em perigo: mais atacantes inimigos que defensores teus
        atacantes = len(self.tabuleiro.attackers(inimigo, destino))
        defensores = len(self.tabuleiro.attackers(meu_lado, destino))
        info["em_perigo"] = atacantes > defensores

        # Xeque, mate e empate
        info["xeque"] = self.tabuleiro.is_check()
        info["mate"] = self.tabuleiro.is_checkmate()
        info["empate"] = (
            self.tabuleiro.is_stalemate()
            or self.tabuleiro.is_insufficient_material()
            or self.tabuleiro.is_seventyfive_moves()
            or self.tabuleiro.is_fivefold_repetition()
        )

        # Cravada nova: peça inimiga que não pode sair do lugar
        # porque atrás dela tá o rei
        cravadas_depois = {
            casa for casa in chess.SQUARES
            if self.tabuleiro.piece_at(casa)
            and self.tabuleiro.piece_at(casa).color == inimigo
            and self.tabuleiro.is_pinned(inimigo, casa)
        }
        info["cravada"] = len(cravadas_depois - cravadas_antes) > 0

        # Xeque descoberto: deu xeque, mas quem ataca o rei
        # não é a peça que acabou de mover
        casa_rei = self.tabuleiro.king(inimigo)
        atacantes_rei = self.tabuleiro.attackers(meu_lado, casa_rei)
        info["xeque_descoberto"] = info["xeque"] and destino not in atacantes_rei

        # Sacrifício: peça valiosa entregue em perigo,
        # valendo mais do que capturou
        info["sacrificio"] = (
            info["em_perigo"]
            and info["valor_peca"] >= 3
            and info["valor_peca"] > info["valor_capturada"]
        )

        return info

    def acabou(self):
        return self.tabuleiro.is_game_over()

    # --------------------------------------------------------
    # BOTÕES DO PAINEL
    # --------------------------------------------------------
    def novo_jogo(self):
        self.tabuleiro.reset()

    def desfazer(self):
        if self.tabuleiro.move_stack:
            self.tabuleiro.pop()

    # --------------------------------------------------------
    # CONSULTAS PRO PAINEL
    # --------------------------------------------------------
    def vez_das_douradas(self):
        return self.tabuleiro.turn == chess.WHITE

    def pecas_capturadas(self):
        # Quantas peças de cada tipo existem no começo,
        # já com a letra que o tema usa pra achar o símbolo
        inicial = [
            (chess.QUEEN, "Q", 1),
            (chess.ROOK, "R", 2),
            (chess.BISHOP, "B", 2),
            (chess.KNIGHT, "N", 2),
            (chess.PAWN, "P", 8),
        ]

        capturadas = {}
        for cor in (chess.WHITE, chess.BLACK):
            faltando = []
            for tipo, letra, quantidade in inicial:
                no_tabuleiro = len(self.tabuleiro.pieces(tipo, cor))
                for _ in range(max(0, quantidade - no_tabuleiro)):
                    faltando.append(letra)
            capturadas[cor] = faltando

        # O que falta das escuras foi capturado pelas douradas, e vice-versa
        return capturadas[chess.BLACK], capturadas[chess.WHITE]