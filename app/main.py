# ============================================================
# PONTO DE ENTRADA
# Só liga o programa. Nada de lógica aqui.
# ============================================================

import customtkinter as ctk
from app.janela import JogoXadrez

if __name__ == "__main__":
    ctk.set_appearance_mode("dark")
    app = JogoXadrez()
    app.mainloop()