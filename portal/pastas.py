"""Montagem de nomes e criação das pastas de alunos."""

import os

from portal.config import Configuracao
from portal.erros import ErroAplicacao
from portal.rede import listar_pastas
from portal.texto import limpar, normalizar

# Nomes que o Windows não aceita como pasta
NOMES_RESERVADOS = {
    "CON", "PRN", "AUX", "NUL",
    *(f"COM{i}" for i in range(1, 10)),
    *(f"LPT{i}" for i in range(1, 10)),
}


def montar_nome_pasta_aluno(nome: str, matricula: str, config: Configuracao) -> str:
    """Monta o nome padronizado da pasta do aluno."""
    nome_limpo = limpar(nome)
    matricula_limpa = limpar(matricula)

    if not nome_limpo or not matricula_limpa:
        raise ErroAplicacao(
            "Nome ou matrícula contém apenas símbolos não permitidos. "
            "Use letras e números."
        )

    nome_pasta = config.formato_nome_pasta.format(
        matricula=matricula_limpa, nome=nome_limpo
    )
    nome_pasta = nome_pasta[: config.tamanho_maximo_nome].strip(" .")

    if nome_pasta.upper() in NOMES_RESERVADOS:
        raise ErroAplicacao("Estes dados não podem ser usados para criar uma pasta.")
    return nome_pasta


def previsualizar_nome(nome: str, matricula: str, config: Configuracao) -> str:
    """
    Devolve o nome que a pasta terá, ou texto vazio se os dados ainda estiverem incompletos.
    Usa a mesma regra da criação, então a prévia nunca diverge do nome real.
    """
    if not nome.strip() or not matricula.strip():
        return ""
    try:
        return montar_nome_pasta_aluno(nome, matricula, config)
    except ErroAplicacao:
        return ""


def criar_pasta_aluno(
    nome: str, matricula: str, curso: str, config: Configuracao
) -> tuple[str, bool]:
    """
    Cria a pasta do aluno dentro da pasta do curso.
    Retorna (nome_da_pasta, ja_existia). Nunca apaga nada.
    """
    if not nome.strip():
        raise ErroAplicacao("Por favor, digite seu nome completo.")
    if not matricula.strip():
        raise ErroAplicacao("Por favor, digite sua matrícula.")
    if not curso:
        raise ErroAplicacao("Por favor, selecione seu curso.")

    caminho_curso = os.path.join(config.caminho_rede_cursos, curso)
    nome_pasta = montar_nome_pasta_aluno(nome, matricula, config)

    # Evita duplicar a pasta, ignorando acentos e maiúsculas
    alvo = normalizar(nome_pasta)
    for existente in listar_pastas(caminho_curso):
        if normalizar(existente) == alvo:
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