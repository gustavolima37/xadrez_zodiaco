# ============================================================
# PAINEL LATERAL
# Título, turno, caixa de mensagens, capturadas e botões.
# Não sabe regra: recebe os dados prontos e só mostra.
# ============================================================

import customtkinter as ctk
#import chess

from app.tema import TEMA, SIMBOLOS

class Painel(ctk.CTkFrame):
    def __init__(self, master, ao_novo_jogo, ao_desfazer, ao_menu, ao_sair, ao_desistir):
        super().__init__(
            master,
            fg_color=TEMA["painel"],
            corner_radius=12,
            border_width=1,
            border_color=TEMA["dourado"],
        )

        titulo = ctk.CTkLabel(
            self, text="♞  Xadrez do Zodíaco",
            font=("DejaVu Serif", 24, "bold"),
            text_color=TEMA["texto"],
        )
        titulo.pack(padx=20, pady=(24, 4), anchor="w")

        # ----------------------------------------------------
        # CARTÃO DO JOGO: identificação + placar + turno
        # Cada informação uma vez só: nome, pontos e o ●
        # marca de quem é a vez
        # ----------------------------------------------------
        cartao = ctk.CTkFrame(
            self, fg_color=TEMA["fundo"], corner_radius=10,
            border_width=1, border_color=TEMA["dourado"],
        )
        cartao.pack(padx=20, pady=(0, 18), fill="x")
        cartao.grid_columnconfigure(0, weight=1)

        self.rotulo_dourados = ctk.CTkLabel(
            cartao, text="♟  Gustavo · Dourados",
            font=("DejaVu Sans", 14, "bold"),
            text_color=TEMA["dourado_claro"],
        )
        self.rotulo_dourados.grid(row=0, column=0, padx=14,
                                  pady=(10, 0), sticky="w")

        self.pontos_dourados = ctk.CTkLabel(
            cartao, text="0",
            font=("DejaVu Sans", 16, "bold"),
            text_color=TEMA["texto"],
        )
        self.pontos_dourados.grid(row=0, column=1, padx=(0, 6),
                                  pady=(10, 0))

        self.vez_dourados = ctk.CTkLabel(
            cartao, text="●",
            font=("DejaVu Sans", 14),
            text_color=TEMA["dourado_claro"],
        )
        self.vez_dourados.grid(row=0, column=2, padx=(0, 8),
                               pady=(10, 0))
        
        self.desfazer_dourados = ctk.CTkLabel(
            cartao, text="↩3",
            font=("DejaVu Sans", 12),
            text_color=TEMA["texto_suave"],
        )
        self.desfazer_dourados.grid(row=0, column=3, padx=(0, 14),
                                    pady=(10, 0))

        self.rotulo_escuros = ctk.CTkLabel(
            cartao, text="♟  Seguidor de Hades · Escuros",
            font=("DejaVu Sans", 14, "bold"),
            text_color=TEMA["texto_suave"],
        )
        self.rotulo_escuros.grid(row=1, column=0, padx=14, sticky="w")

        self.pontos_escuros = ctk.CTkLabel(
            cartao, text="0",
            font=("DejaVu Sans", 16, "bold"),
            text_color=TEMA["texto"],
        )
        self.pontos_escuros.grid(row=1, column=1, padx=(0, 6))

        self.vez_escuros = ctk.CTkLabel(
            cartao, text="",
            font=("DejaVu Sans", 14),
            text_color=TEMA["texto_suave"],
        )
        self.vez_escuros.grid(row=1, column=2, padx=(0, 8))

        self.desfazer_escuros = ctk.CTkLabel(
            cartao, text="↩3",
            font=("DejaVu Sans", 12),
            text_color=TEMA["texto_suave"],
        )
        self.desfazer_escuros.grid(row=1, column=3, padx=(0, 14))

        self.rotulo_partida = ctk.CTkLabel(
            cartao, text="Partida 1 de 3",
            font=("DejaVu Sans", 11),
            text_color=TEMA["texto_suave"],
        )
        self.rotulo_partida.grid(row=2, column=0, padx=14,
                                 pady=(2, 10), sticky="w")

        # ----------------------------------------------------
        # CAIXA DE MENSAGENS
        # Por enquanto frase fixa. As frases dinâmicas por
        # tipo de lance entram no bloco final da V1.
        # ----------------------------------------------------
        caixa = ctk.CTkFrame(
            self, fg_color=TEMA["fundo"], corner_radius=10,
            border_width=1, border_color=TEMA["dourado"],
        )
        caixa.pack(padx=20, pady=(0, 18), fill="x")

        self.rotulo_mensagem = ctk.CTkLabel(
            caixa,
            text="Que comece a batalha pelo Santuário.",
            font=("DejaVu Serif", 15, "italic"),
            text_color=TEMA["texto"],
            wraplength=280,
            justify="left",
        )
        self.rotulo_mensagem.pack(padx=14, pady=14, anchor="w")


        # ----------------------------------------------------
        # CAIXA DE JOGADA ESPECIAL
        # Registro do último golpe especial da partida
        # ----------------------------------------------------
        caixa_especial = ctk.CTkFrame(
            self, fg_color=TEMA["fundo"], corner_radius=10,
            border_width=1, border_color=TEMA["dourado_claro"],
        )
        caixa_especial.pack(padx=20, pady=(0, 18), fill="x")

        self.historico_especial = ctk.CTkTextbox(
            caixa_especial,
            height=150,
            font=("DejaVu Sans", 13),
            text_color=TEMA["dourado_claro"],
            fg_color="transparent",
            wrap="word",
        )
        self.historico_especial.pack(padx=8, pady=8, fill="x")
        self.historico_especial.insert("1.0", "⚡ Jogadas especiais:\nnenhuma ainda")
        self.historico_especial.configure(state="disabled")


        # Capturadas: uma caixa só, some quando tá vazia
        self.rotulo_capturadas = ctk.CTkLabel(
            self, text="",
            wraplength=290,
            justify="left",
            font=("DejaVu Sans", 15),
            text_color=TEMA["texto"],
        )
        self.rotulo_capturadas.pack(padx=20, pady=(0, 18), anchor="w")

        # ----------------------------------------------------
        # BOTÕES
        # Novo Jogo em destaque, Desfazer e Menu lado a lado,
        # Sair vermelho fechando embaixo
        # ----------------------------------------------------
        self.caixa_botoes = ctk.CTkFrame(self, fg_color="transparent")
        self.caixa_botoes.pack(padx=20, fill="x")
        self.caixa_botoes.grid_columnconfigure(0, weight=1, uniform="botoes")
        self.caixa_botoes.grid_columnconfigure(1, weight=1, uniform="botoes")

        botao_novo = ctk.CTkButton(
            self.caixa_botoes, text="⟳  Novo Jogo",
            font=("DejaVu Sans", 15, "bold"),
            fg_color=TEMA["dourado"], hover_color=TEMA["dourado_claro"],
            text_color="#10182E",
            command=ao_novo_jogo,
        )
        botao_novo.grid(row=0, column=0, columnspan=2,
                        pady=(0, 8), sticky="ew")

        self.botao_desfazer = ctk.CTkButton(
            self.caixa_botoes, text="↩  Desfazer",
            font=("DejaVu Sans", 15),
            fg_color="transparent", hover_color=TEMA["fundo"],
            border_width=1, border_color=TEMA["dourado"],
            text_color=TEMA["texto"],
            command=ao_desfazer,
        )
        self.botao_desfazer.grid(row=1, column=0, padx=(0, 4),
                            pady=(0, 8), sticky="ew")

        botao_menu = ctk.CTkButton(
            self.caixa_botoes, text="☰  Menu",
            font=("DejaVu Sans", 15),
            fg_color="transparent", hover_color=TEMA["fundo"],
            border_width=1, border_color=TEMA["dourado"],
            text_color=TEMA["texto"],
            command=ao_menu,
        )
        botao_menu.grid(row=1, column=1, padx=(4, 0),
                        pady=(0, 8), sticky="ew")

        # Desistir: contorno vermelho, pede confirmação na janela
        botao_desistir = ctk.CTkButton(
            self.caixa_botoes, text="🏳  Desistir",
            font=("DejaVu Sans", 15),
            fg_color="transparent", hover_color=TEMA["fundo"],
            border_width=1, border_color="#A4262C",
            text_color="#E57373",
            command=ao_desistir,
        )
        botao_desistir.grid(row=2, column=0, columnspan=2,
                            pady=(0, 8), sticky="ew")

        # Sair: vermelho e último, como combinado
        botao_sair = ctk.CTkButton(
            self.caixa_botoes, text="✕  Sair",
            font=("DejaVu Sans", 15, "bold"),
            fg_color="#A4262C", hover_color="#C42B32",
            text_color="#FFFFFF",
            command=ao_sair,
        )
        botao_sair.grid(row=3, column=0, columnspan=2, sticky="ew")


    # --------------------------------------------------------
    # ATUALIZAÇÃO: a janela chama isso a cada redesenho
    # --------------------------------------------------------
    
    def mostrar_mensagem(self, texto):
        self.rotulo_mensagem.configure(text=texto)

    def mostrar_especial(self, texto):
        # None = lance comum, histórico não muda
        if not texto:
            return

        self.historico_especial.configure(state="normal")

        # Primeiro golpe apaga o "nenhuma ainda"
        if "nenhuma ainda" in self.historico_especial.get("1.0", "end"):
            self.historico_especial.delete("1.0", "end")
            self.historico_especial.insert("1.0", "⚡ Jogadas especiais:")

        self.historico_especial.insert("end", f"\n{texto}")
        self.historico_especial.see("end")  # rola pro golpe mais recente
        self.historico_especial.configure(state="disabled")

    def limpar_especial(self):
        self.historico_especial.configure(state="normal")
        self.historico_especial.delete("1.0", "end")
        self.historico_especial.insert("1.0", "⚡ Jogadas especiais:\nnenhuma ainda")
        self.historico_especial.configure(state="disabled")

    def atualizar(self, vez_douradas, capturadas_douradas,
                  capturadas_escuras):
        # O ● marca a vez, sem precisar de linha própria
        self.vez_dourados.configure(text="●" if vez_douradas else "")
        self.vez_escuros.configure(text="" if vez_douradas else "●")

        linhas = []
        if capturadas_douradas:
            linhas.append("♟ Douradas: "
                          + self._simbolos(capturadas_douradas))
        if capturadas_escuras:
            linhas.append("♟ Escuras: "
                          + self._simbolos(capturadas_escuras))

        if linhas:
            self.rotulo_capturadas.configure(text="\n".join(linhas))
            self.rotulo_capturadas.pack(
                padx=20, pady=(0, 18), anchor="w",
                before=self.caixa_botoes,
            )
        else:
            self.rotulo_capturadas.pack_forget()

    def atualizar_nomes(self, nome_dourados, nome_escuras):
        self.rotulo_dourados.configure(
            text=f"♟  {nome_dourados} · Dourados")
        self.rotulo_escuros.configure(
            text=f"♟  {nome_escuras} · Escuros")

    def atualizar_placar(self, pontos_dourados, pontos_escuras,
                         partida, total):
        def formatar(pontos):
            inteiro = int(pontos)
            if pontos == inteiro:
                return str(inteiro)
            return f"{inteiro}½" if inteiro else "½"

        self.pontos_dourados.configure(text=formatar(pontos_dourados))
        self.pontos_escuros.configure(text=formatar(pontos_escuras))
        self.rotulo_partida.configure(
            text=f"Partida {partida} de {total}")

    def atualizar_desfazer(self, restantes_dourados,
                           restantes_escuros, habilitado):
        self.desfazer_dourados.configure(text=f"↩{restantes_dourados}")
        self.desfazer_escuros.configure(text=f"↩{restantes_escuros}")
        self.botao_desfazer.configure(
            state="normal" if habilitado else "disabled")
    
    def _simbolos(self, tipos):
        if not tipos:
            return "—"
        return " ".join(SIMBOLOS[tipo] for tipo in tipos)