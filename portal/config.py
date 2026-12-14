"""Carrega as configurações do arquivo config.json."""

import json
import os
from dataclasses import dataclass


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
    usa os valores padrão para o programa continuar funcionando.
    """
    dados = dict(PADRAO)
    try:
        with open(caminho_arquivo, encoding="utf-8") as arquivo:
            dados.update(json.load(arquivo))
    except (OSError, ValueError):
        pass  # mantém os valores padrão

    return Configuracao(
        caminho_rede_cursos=str(dados["caminho_rede_cursos"]),
        formato_nome_pasta=str(dados["formato_nome_pasta"]),
        tamanho_maximo_nome=int(dados["tamanho_maximo_nome"]),
    )