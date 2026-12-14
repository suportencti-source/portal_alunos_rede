"""Carrega as configurações do arquivo config.json."""

import json
import logging
from dataclasses import dataclass

logger = logging.getLogger("portal")


@dataclass(frozen=True)
class Configuracao:
    """Valores de configuração usados pelo programa."""
    caminho_rede_cursos: str
    formato_nome_pasta: str
    tamanho_maximo_nome: int


PADRAO = {
    "caminho_rede_cursos": r"\\servidor\compartilhado\cursos",
    "formato_nome_pasta": "{matricula} - {nome}",
    "tamanho_maximo_nome": 120,
}


def carregar_configuracao(caminho_arquivo: str) -> Configuracao:
    """
    Lê o config.json. Se o arquivo não existir ou tiver erro de formato,
    usa os valores padrão e registra o problema no log.
    """
    dados = dict(PADRAO)
    try:
        with open(caminho_arquivo, encoding="utf-8") as arquivo:
            dados.update(json.load(arquivo))
    except FileNotFoundError:
        logger.warning(
            "config.json não encontrado em %s. Usando valores padrão. "
            "Caminho de cursos: %s", caminho_arquivo, PADRAO["caminho_rede_cursos"]
        )
    except (OSError, ValueError) as erro:
        logger.error(
            "config.json inválido em %s (%s). Usando valores padrão.",
            caminho_arquivo, erro,
        )

    return Configuracao(
        caminho_rede_cursos=str(dados["caminho_rede_cursos"]),
        formato_nome_pasta=str(dados["formato_nome_pasta"]),
        tamanho_maximo_nome=int(dados["tamanho_maximo_nome"]),
    )