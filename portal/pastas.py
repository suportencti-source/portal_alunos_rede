"""Montagem de nomes e criação das pastas de alunos."""

import os
import re

from portal.config import Configuracao
from portal.erros import ErroAplicacao
from portal.rede import listar_pastas
from portal.texto import normalizar

# Nomes que o Windows não aceita como pasta
NOMES_RESERVADOS = {
    "CON", "PRN", "AUX", "NUL",
    *(f"COM{i}" for i in range(1, 10)),
    *(f"LPT{i}" for i in range(1, 10)),
}

DIGITOS = "0123456789"


def _nome_valido(nome: str) -> bool:
    """Aceita somente letras, números e espaços."""
    return all(c.isalpha() or c in DIGITOS or c == " " for c in nome)


def _matricula_valida(matricula: str) -> bool:
    """Aceita somente dígitos."""
    return all(c in DIGITOS for c in matricula)


def validar_dados(nome: str, matricula: str, curso: str) -> tuple[str, str]:
    """
    Confere os dados digitados pelo aluno.
    Retorna (nome, matricula) já sem espaços sobrando.
    """
    nome_limpo = " ".join(nome.split())
    matricula_limpa = matricula.strip()

    if not nome_limpo:
        raise ErroAplicacao("Por favor, digite seu nome completo.")
    if not matricula_limpa:
        raise ErroAplicacao("Por favor, digite sua matrícula.")
    if not curso:
        raise ErroAplicacao("Por favor, selecione seu curso.")
    if not _matricula_valida(matricula_limpa):
        raise ErroAplicacao(
            "A matrícula deve conter somente números.\n"
            "Confira o número digitado."
        )
    if not _nome_valido(nome_limpo):
        raise ErroAplicacao(
            "O nome pode conter somente letras e números.\n"
            "Retire os símbolos e tente novamente."
        )
    return nome_limpo, matricula_limpa


def montar_nome_pasta_aluno(nome: str, matricula: str, config: Configuracao) -> str:
    """Monta o nome padronizado da pasta do aluno."""
    nome_limpo, matricula_limpa = validar_dados(nome, matricula, curso="x")

    nome_pasta = config.formato_nome_pasta.format(
        matricula=matricula_limpa, nome=nome_limpo
    )
    nome_pasta = nome_pasta[: config.tamanho_maximo_nome].strip(" .")

    if nome_pasta.upper() in NOMES_RESERVADOS:
        raise ErroAplicacao("Estes dados não podem ser usados para criar uma pasta.")
    return nome_pasta


def previsualizar_nome(nome: str, matricula: str, config: Configuracao) -> str:
    """
    Devolve o nome que a pasta terá, ou texto vazio se os dados ainda estiverem incompletos
    ou inválidos. Usa a mesma regra da criação, então a prévia nunca diverge do nome real.
    """
    if not nome.strip() or not matricula.strip():
        return ""
    try:
        return montar_nome_pasta_aluno(nome, matricula, config)
    except ErroAplicacao:
        return ""


def encontrar_pasta_por_matricula(caminho_curso: str, matricula: str) -> str | None:
    """
    Procura uma pasta que contenha a matrícula como número inteiro.
    Ex.: "20231045 - Maria" contém a matrícula "20231045", mas não "2023".
    """
    for pasta in listar_pastas(caminho_curso):
        if matricula in re.findall(r"\d+", pasta):
            return pasta
    return None


def criar_pasta_aluno(
    nome: str, matricula: str, curso: str, config: Configuracao
) -> tuple[str, bool]:
    """
    Cria a pasta do aluno dentro da pasta do curso.
    Se já existir pasta com a mesma matrícula, não cria outra e devolve a existente.
    Retorna (nome_da_pasta, ja_existia). Nunca apaga nada.
    """
    _nome, matricula_limpa = validar_dados(nome, matricula, curso)

    caminho_curso = os.path.join(config.caminho_rede_cursos, curso)
    nome_pasta = montar_nome_pasta_aluno(nome, matricula, config)

    # Duplicidade verificada pela matrícula, não pelo nome
    existente = encontrar_pasta_por_matricula(caminho_curso, matricula_limpa)
    if existente:
        return existente, True

    try:
        os.makedirs(os.path.join(caminho_curso, nome_pasta))
    except FileExistsError:
        return nome_pasta, True
    except PermissionError:
        raise ErroAplicacao(
            "Você não tem permissão para criar pastas neste curso.\n\n"
            "Entre em contato com o setor de TI."
        )
    except OSError:
        raise ErroAplicacao(
            "Não foi possível criar a sua pasta na rede.\n\n"
            "Verifique a conexão com a rede ou a VPN e tente novamente."
        )
    return nome_pasta, False