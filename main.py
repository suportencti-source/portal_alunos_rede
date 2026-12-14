"""
Ponto de entrada do Portal de Pastas dos Alunos.

Execute com:  python main.py
"""

import os
import sys
import tkinter as tk

from portal.config import carregar_configuracao
from portal.interface.janela import PortalPastasAlunos


def pasta_do_programa() -> str:
    """Pasta do .exe (quando empacotado) ou pasta deste arquivo (em desenvolvimento)."""
    if getattr(sys, "frozen", False):
        return os.path.dirname(sys.executable)
    return os.path.dirname(os.path.abspath(__file__))


def main() -> None:
    caminho_config = os.path.join(pasta_do_programa(), "config.json")
    configuracao = carregar_configuracao(caminho_config)

    janela = tk.Tk()
    PortalPastasAlunos(janela, configuracao)
    janela.mainloop()


if __name__ == "__main__":
    main()