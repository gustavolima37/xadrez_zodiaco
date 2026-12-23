# ============================================================
# JANELA PRINCIPAL
# Monta o layout e junta as peças: Canvas + Painel + rodapé
# ============================================================

import tkinter as tk
import customtkinter as ctk

from app.tema import TEMA, LARGURA_CANVAS, ALTURA_CANVAS
from app.tabuleiro import (
    desenhar_tabuleiro, desenhar_pecas, casa_do_clique,
    desenhar_destaque, desenhar_destinos,
)
from app.painel import Painel
from app.jogo import Jogo
from app.mensagens import gerar_mensagem, texto_especial
from app.computador import escolher_lance

class JogoXadrez(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Xadrez do Zodíaco — Versão 1.7")
        self.geometry("1150x800")
        self.minsize(1150, 800)
        self.configure(fg_color=TEMA["fundo"])

        self.jogo = Jogo()
        self.selecionada = None
        self.modo_computador = True
        self.nome_dourados = "Jogador 1"
        self.nome_escuras = "Seguidor de Hades"
        self.destinos = []

        # Série: melhor de 3, 5 ou 7
        self.serie_total = 3
        self.partida_atual = 1
        self.pontos_dourados = 0
        self.pontos_escuras = 0
        self.partida_contada = False
        self.desistiu = False
        self.desfazer_restantes = {"douradas": 3, "escuras": 3}

        # Rastro do último lance e jogada pendente do computer
        self.rastro = None
        self.rastro_destino_visivel = True
        self._rastro_ids = []
        self._computador_id = None

        # Quem abre primeiro é o menu, não o tabuleiro
        self.criar_menu()

    # --------------------------------------------------------
    # MENU DE ABERTURA: modo de jogo e nomes
    # --------------------------------------------------------
    def criar_menu(self):
        self.menu = ctk.CTkFrame(
            self, fg_color=TEMA["painel"], corner_radius=12,
            border_width=1, border_color=TEMA["dourado"],
        )
        self.menu.place(relx=0.5, rely=0.5, anchor="center")

        titulo = ctk.CTkLabel(
            self.menu, text="♞  Xadrez do Zodíaco",
            font=("DejaVu Serif", 28, "bold"),
            text_color=TEMA["texto"],
        )
        titulo.pack(padx=40, pady=(30, 20))

        self.seletor_modo = ctk.CTkSegmentedButton(
            self.menu,
            values=["Vs Computer", "2 Players"],
            font=("DejaVu Sans", 14, "bold"),
            selected_color=TEMA["dourado"],
            selected_hover_color=TEMA["dourado_claro"],
            command=self._trocar_modo_menu,
        )
        self.seletor_modo.set(
            "Vs Computer" if self.modo_computador else "2 Players"
        )
        self.seletor_modo.pack(padx=40, pady=(0, 20), fill="x")

        rotulo_serie = ctk.CTkLabel(
            self.menu, text="Série:",
            font=("DejaVu Sans", 14), text_color=TEMA["dourado_claro"],
        )
        rotulo_serie.pack(padx=40, anchor="w")

        self.seletor_serie = ctk.CTkSegmentedButton(
            self.menu,
            values=["Melhor de 3", "Melhor de 5", "Melhor de 7"],
            font=("DejaVu Sans", 13, "bold"),
            selected_color=TEMA["dourado"],
            selected_hover_color=TEMA["dourado_claro"],
        )
        self.seletor_serie.set("Melhor de 3")
        self.seletor_serie.pack(padx=40, pady=(4, 20), fill="x")

        rotulo1 = ctk.CTkLabel(
            self.menu, text="Dourados - Jogador 1:",
            font=("DejaVu Sans", 14), text_color=TEMA["dourado_claro"],
        )
        rotulo1.pack(padx=40, anchor="w")

        self.campo_jogador1 = ctk.CTkEntry(
            self.menu, placeholder_text="Digite o nome",
            font=("DejaVu Sans", 15), width=320,
        )
        self.campo_jogador1.pack(padx=40, pady=(4, 14), fill="x")

        rotulo2 = ctk.CTkLabel(
            self.menu, text="Escuros - Jogador 2:",
            font=("DejaVu Sans", 14), text_color=TEMA["texto_suave"],
        )
        rotulo2.pack(padx=40, anchor="w")

        self.campo_jogador2 = ctk.CTkEntry(
            self.menu, placeholder_text="Digite o nome",
            font=("DejaVu Sans", 15), width=320,
        )
        self.campo_jogador2.pack(padx=40, pady=(4, 24), fill="x")

        botao_jogar = ctk.CTkButton(
            self.menu, text="Jogar",
            font=("DejaVu Sans", 17, "bold"),
            fg_color=TEMA["dourado"], hover_color=TEMA["dourado_claro"],
            text_color="#10182E",
            command=self.iniciar_jogo,
        )
        botao_jogar.pack(padx=40, pady=(0, 30), fill="x")

        # Aplica o modo atual nos campos
        self._trocar_modo_menu(self.seletor_modo.get())

    def _trocar_modo_menu(self, modo):
        # Vs Computer: jogador 2 é o Seguidor de Hades, campo trava
        self.campo_jogador2.configure(state="normal")
        self.campo_jogador2.delete(0, "end")
        if modo == "Vs Computer":
            self.campo_jogador2.insert(0, "Seguidor de Hades")
            self.campo_jogador2.configure(state="disabled")

    def iniciar_jogo(self):
        self.modo_computador = self.seletor_modo.get() == "Vs Computer"
        self.nome_dourados = self.campo_jogador1.get().strip() or "Jogador 1"
        self.nome_escuras = self.campo_jogador2.get().strip() or "Jogador 2"

        self.serie_total = int(self.seletor_serie.get().split()[-1])
        self.partida_atual = 1
        self.pontos_dourados = 0
        self.pontos_escuras = 0
        self.partida_contada = False
        self.desistiu = False
        self.desfazer_restantes = {"douradas": 3, "escuras": 3}

        self.menu.destroy()
        self.jogo.novo_jogo()
        self.selecionada = None
        self.destinos = []
        self.criar_layout()
        self.canvas.bind("<Button-1>", self.ao_clicar)
        self.redesenhar()

    def voltar_menu(self):
        if self._computador_id is not None:
            self.after_cancel(self._computador_id)
            self._computador_id = None
        self._cancelar_rastro()
        self.canvas.destroy()
        self.painel.destroy()
        self.rodape.destroy()
        self.criar_menu()

    # --------------------------------------------------------
    # LAYOUT DO JOGO: tabuleiro + painel + rodapé
    # --------------------------------------------------------
    def criar_layout(self):
        self.grid_columnconfigure(0, weight=0)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=0)

        self.canvas = tk.Canvas(
            self,
            width=LARGURA_CANVAS,
            height=ALTURA_CANVAS,
            bg=TEMA["fundo"],
            highlightthickness=0,
        )
        self.canvas.grid(row=0, column=0, padx=(16, 8), pady=16, sticky="n")

        self.painel = Painel(
            self, self.novo_jogo, self.desfazer,
            self.voltar_menu, self.destroy, self.desistir,
        )
        self.painel.atualizar_nomes(self.nome_dourados, self.nome_escuras)

        self.painel.atualizar_placar(
            self.pontos_dourados, self.pontos_escuras,
            self.partida_atual, self.serie_total,
        )

        self.painel.grid(row=0, column=1, padx=(8, 16), pady=16, sticky="nsew")

        self.rodape = ctk.CTkLabel(
            self,
            text="Python • CustomTkinter"
                 "          Tabuleiro 8x8 • Regras básicas",
            font=("DejaVu Sans", 12),
            text_color=TEMA["texto_suave"],
        )
        self.rodape.grid(row=1, column=0, columnspan=2,
                         padx=20, pady=(0, 12), sticky="w")

    # --------------------------------------------------------
    # REDESENHO COMPLETO, sempre nesta ordem
    # --------------------------------------------------------
    def redesenhar(self):
        self.canvas.delete("all")
        desenhar_tabuleiro(self.canvas)

        if self.rastro is not None:
            origem, destino = self.rastro
            desenhar_destaque(self.canvas, origem)
            if self.rastro_destino_visivel:
                desenhar_destaque(self.canvas, destino)

        if self.selecionada is not None:
            desenhar_destaque(self.canvas, self.selecionada)
            desenhar_destinos(self.canvas, self.destinos, self.jogo.tabuleiro)

        desenhar_pecas(self.canvas, self.jogo.tabuleiro)

        capturadas_douradas, capturadas_escuras = self.jogo.pecas_capturadas()
        self.painel.atualizar(
            self.jogo.vez_das_douradas(),
            capturadas_douradas,
            capturadas_escuras,
        )
        self.painel.atualizar_desfazer(
            self.desfazer_restantes["douradas"],
            self.desfazer_restantes["escuras"],
            self._pode_desfazer(),
        )

    # --------------------------------------------------------
    # CLIQUE NO TABULEIRO
    # --------------------------------------------------------
    def ao_clicar(self, evento):
        if self.jogo.acabou() or self.desistiu:
            return

        # Na vez do computador, clique não faz nada
        if self.modo_computador and not self.jogo.vez_das_douradas():
            return

        casa = casa_do_clique(evento.x, evento.y)

        # Clicou fora: cancela seleção
        if casa is None:
            self.selecionada = None
            self.destinos = []
            self.redesenhar()
            return

        # Já tinha peça selecionada e clicou num destino: move
        if self.selecionada is not None and casa in self.destinos:
            captura = self.jogo.tabuleiro.piece_at(casa) is not None
            origem = self.selecionada
            info = self.jogo.tentar_mover(self.selecionada, casa)
            if info:
                self._mostrar_rastro(origem, casa, captura)
                tipo, texto = gerar_mensagem(info)
                self.painel.mostrar_mensagem(texto)
                self.painel.mostrar_especial(
                    texto_especial(tipo, info["douradas"])
                )
                self.registrar_fim(info)

            self.selecionada = None
            self.destinos = []
            self.redesenhar()

            # Jogou, agora é a vez do Seguidor de Hades
            if self.modo_computador and not self.jogo.acabou():
                self._computador_id = self.after(
                    1300, self.jogada_computador
                )
            return

        # Clicou numa peça da vez: seleciona (ou troca a seleção)
        if self.jogo.eh_vez_da_peca(casa) and casa != self.selecionada:
            self.selecionada = casa
            self.destinos = self.jogo.destinos_legais(casa)
        else:
            # Clicou na mesma peça, em peça inimiga ou casa vazia
            self.selecionada = None
            self.destinos = []

        self.redesenhar()

    # --------------------------------------------------------
    # VEZ DO COMPUTADOR
    # --------------------------------------------------------
    def jogada_computador(self):
        self._computador_id = None
        lance = escolher_lance(self.jogo.tabuleiro)
        captura = (self.jogo.tabuleiro.piece_at(lance.to_square) is not None)
        info = self.jogo.tentar_mover(lance.from_square, lance.to_square)

        if info:
            self._mostrar_rastro(lance.from_square,
                                 lance.to_square, captura)
            tipo, texto = gerar_mensagem(info)
            self.painel.mostrar_mensagem(texto)
            self.painel.mostrar_especial(
                texto_especial(tipo, info["douradas"])
            )
            self.registrar_fim(info)

        self.redesenhar()

    # --------------------------------------------------------
    # FIM DE PARTIDA: pontua, confere a série, anuncia
    # --------------------------------------------------------
    def registrar_fim(self, info):
        if self.partida_contada or not self.jogo.acabou():
            return
        self.partida_contada = True

        # Mate: quem moveu por último venceu. Senão, empate
        if self.jogo.tabuleiro.is_checkmate():
            if info["douradas"]:
                self.pontos_dourados += 1
            else:
                self.pontos_escuras += 1
        else:
            self.pontos_dourados += 0.5
            self.pontos_escuras += 0.5

        self.painel.atualizar_placar(
            self.pontos_dourados, self.pontos_escuras,
            self.partida_atual, self.serie_total,
        )

        # Fez mais da metade dos pontos possíveis: campeão
        metade = self.serie_total / 2
        if self.pontos_dourados > metade:
            self.painel.mostrar_mensagem(
                f"🏆 {self.nome_dourados} venceu a série "
                f"e ergueu o troféu do Santuário!"
            )
        elif self.pontos_escuras > metade:
            self.painel.mostrar_mensagem(
                f"🏆 {self.nome_escuras} venceu a série "
                f"e ergueu o troféu do Santuário!"
            )
        elif self.partida_atual >= self.serie_total:
            if self.pontos_dourados == self.pontos_escuras:
                self.painel.mostrar_mensagem(
                    "⚖ Série empatada! Os cosmos ficaram em equilíbrio."
                )
            else:
                campeao = (self.nome_dourados
                           if self.pontos_dourados > self.pontos_escuras
                           else self.nome_escuras)
                self.painel.mostrar_mensagem(
                    f"🏆 {campeao} venceu a série "
                    f"e ergueu o troféu do Santuário!"
                )
        else:
            self.painel.mostrar_mensagem(
                "Fim da partida! Clique em Novo Jogo "
                "para a próxima batalha da série."
            )

    # --------------------------------------------------------
    # BOTÕES DO PAINEL
    # --------------------------------------------------------
    def novo_jogo(self):
        self._cancelar_rastro()
        acabou = self.jogo.acabou() or self.desistiu
        metade = self.serie_total / 2
        serie_acabou = (
            self.pontos_dourados > metade
            or self.pontos_escuras > metade
            or self.partida_atual >= self.serie_total
        )

        if acabou and serie_acabou:
            # Série encerrada: Novo Jogo começa uma série nova
            self.partida_atual = 1
            self.pontos_dourados = 0
            self.pontos_escuras = 0
        elif acabou:
            # Partida encerrada: avança pra próxima da série
            self.partida_atual += 1
        # Se a partida não acabou, Novo Jogo só reinicia ela

        self.partida_contada = False
        self.desistiu = False
        self.jogo.novo_jogo()
        self.selecionada = None
        self.destinos = []
        self.painel.atualizar_placar(
            self.pontos_dourados, self.pontos_escuras,
            self.partida_atual, self.serie_total,
        )
        self.desfazer_restantes = {"douradas": 3, "escuras": 3}
        self.painel.mostrar_mensagem("Que comece a batalha pelo Santuário.")
        self.painel.limpar_especial()
        self.redesenhar()

    def _dono_do_desfazer(self):
        # Contra o computer, o desfazer é sempre do jogador.
        # No 2 Players, é de quem fez o último lance.
        if self.modo_computador:
            return "douradas"
        return "escuras" if self.jogo.vez_das_douradas() else "douradas"

    def _pode_desfazer(self):
        if self.jogo.acabou() or self.desistiu:
            return False
        if not self.jogo.tabuleiro.move_stack:
            return False
        # Na espera do computer, não desfaz no meio da rodada
        if self.modo_computador and not self.jogo.vez_das_douradas():
            return False
        return self.desfazer_restantes[self._dono_do_desfazer()] > 0

    def desfazer(self):
        if not self._pode_desfazer():
            return
        self._cancelar_rastro()
        self.desfazer_restantes[self._dono_do_desfazer()] -= 1
        self.jogo.desfazer()
        # Contra o computador, volta a rodada inteira
        if self.modo_computador:
            self.jogo.desfazer()
        self.selecionada = None
        self.destinos = []
        self.redesenhar()

    # --------------------------------------------------------
    # DESISTÊNCIA: confirma, pontua pro outro lado
    # --------------------------------------------------------
    def desistir(self):
        if self.jogo.acabou() or self.desistiu:
            return
        # Na vez do computer, quem desiste é o jogador
        if self.modo_computador and not self.jogo.vez_das_douradas():
            return

        perdedor = (self.nome_dourados if self.jogo.vez_das_douradas()
                    else self.nome_escuras)

        janela = ctk.CTkToplevel(self)
        janela.title("Desistir da partida?")
        janela.geometry("360x180")
        janela.configure(fg_color=TEMA["painel"])
        janela.transient(self)
        janela.grab_set()

        ctk.CTkLabel(
            janela,
            text=f"{perdedor}, desistir desta partida?\n"
                 "O ponto vai para o adversário.",
            font=("DejaVu Sans", 14),
            text_color=TEMA["texto"],
        ).pack(padx=24, pady=(28, 20))

        caixa = ctk.CTkFrame(janela, fg_color="transparent")
        caixa.pack(padx=24, fill="x")
        caixa.grid_columnconfigure(0, weight=1)
        caixa.grid_columnconfigure(1, weight=1)

        ctk.CTkButton(
            caixa, text="Continuar lutando",
            font=("DejaVu Sans", 13, "bold"),
            fg_color=TEMA["dourado"],
            hover_color=TEMA["dourado_claro"],
            text_color="#10182E",
            command=janela.destroy,
        ).grid(row=0, column=0, padx=(0, 4), sticky="ew")

        ctk.CTkButton(
            caixa, text="Desistir",
            font=("DejaVu Sans", 13, "bold"),
            fg_color="#A4262C", hover_color="#C42B32",
            text_color="#FFFFFF",
            command=lambda: self._confirmar_desistencia(janela),
        ).grid(row=0, column=1, padx=(4, 0), sticky="ew")

    def _confirmar_desistencia(self, janela):
        janela.destroy()
        self.desistiu = True
        self.partida_contada = True

        if self.jogo.vez_das_douradas():
            perdedor, vencedor = self.nome_dourados, self.nome_escuras
            self.pontos_escuras += 1
        else:
            perdedor, vencedor = self.nome_escuras, self.nome_dourados
            self.pontos_dourados += 1

        self.painel.atualizar_placar(
            self.pontos_dourados, self.pontos_escuras,
            self.partida_atual, self.serie_total,
        )
        self.painel.mostrar_mensagem(
            f"🏳 {perdedor} desistiu! {vencedor} venceu a partida. "
            "Clique em Novo Jogo para a próxima batalha da série."
        )
        self.redesenhar()

    # --------------------------------------------------------
    # RASTRO: origem e destino por 3s, captura pisca
    # --------------------------------------------------------
    def _mostrar_rastro(self, origem, destino, captura):
        self._cancelar_rastro()
        self.rastro = (origem, destino)
        self.rastro_destino_visivel = True
        if captura:
            self._piscar_destino(6)
        self._rastro_ids.append(
            self.after(3000, self._limpar_rastro))

    def _piscar_destino(self, restantes):
        if restantes == 0:
            self.rastro_destino_visivel = True
            self.redesenhar()
            return
        self.rastro_destino_visivel = not self.rastro_destino_visivel
        self.redesenhar()
        self._rastro_ids.append(self.after(
            200, lambda: self._piscar_destino(restantes - 1)))

    def _limpar_rastro(self):
        self.rastro = None
        self.rastro_destino_visivel = True
        self.redesenhar()

    def _cancelar_rastro(self):
        for id_agendado in self._rastro_ids:
            self.after_cancel(id_agendado)
        self._rastro_ids = []
        self.rastro = None
        self.rastro_destino_visivel = True