"""Ações no sistema operacional, como abrir uma pasta no Explorador."""

import subprocess
import sys

from portal.erros import ErroAplicacao


def abrir_pasta(caminho: str) -> None:
    """Abre a pasta no gerenciador de arquivos do sistema."""
    try:
        if sys.platform.startswith("win"):
            import os
            os.startfile(caminho)
        elif sys.platform == "darwin":
            subprocess.Popen(["open", caminho])
        else:
            subprocess.Popen(["xdg-open", caminho])
    except OSError:
        raise ErroAplicacao(
            "A pasta foi encontrada, mas não foi possível abri-la automaticamente.\n\n"
            f"Caminho da pasta:\n{caminho}"
        )