"""Acesso à rede: verificar conexão, listar cursos e alunos."""

import os

from portal.erros import ErroAplicacao
from portal.texto import normalizar


def verificar_acesso(caminho: str) -> None:
    try:
        if not os.path.isdir(caminho):
            raise ErroAplicacao(
                "Não foi possível acessar a pasta da rede.\n\n"
                "Verifique se você está conectado à rede da escola/empresa e tente novamente"
            )
        os.listdir(caminho)
    except ErroAplicacao:
        raise
    except PermissionError:
        raise ErroAplicacao(
            "Você não tem permissão para acessar esta pasta da rede.\n\n"
            "Entre em contato com o setor de TI."
        )
    except OSError:
        raise ErroAplicacao(
            "Não foi possível acessar a pasta da rede.\n\n"
            "Verifique se você está conectado à rede."
        )


def listar_pastas(caminho: str) -> list[str]:
    """Retorna os nomes das subpastas, em ordem alfabética."""
    verificar_acesso(caminho)
    try:
        itens = os.listdir(caminho)
    except OSError:
        raise ErroAplicacao(
            "Não foi possível ler as pastas da rede.\n\n"
            "Verifique a conexão com a rede."
        )
    pastas = [
        item for item in itens
        if os.path.isdir(os.path.join(caminho, item))
        and not item.startswith((".", "$"))
    ]
    return sorted(pastas, key=normalizar)