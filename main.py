"""
Ponto de entrada do Portal de Pastas dos Alunos.

Execute com:  python main.py
"""

import tkinter as tk

from portal.config import carregar_configuracao
from portal.interface.janela import PortalPastasAlunos


def main() -> None:
    configuracao = carregar_configuracao("config.json")

    janela = tk.Tk()
    PortalPastasAlunos(janela, configuracao)
    janela.mainloop()


if __name__ == "__main__":
    main()