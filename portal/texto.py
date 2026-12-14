"""Funções de tratamento de texto."""

import re
import unicodedata

CARACTERES_INVALIDOS = r'[/\\:*?"<>|]'


def normalizar(texto: str) -> str:
    """Minúsculas e sem acentos, para comparar nomes com segurança."""
    sem_acento = unicodedata.normalize("NFKD", texto)
    sem_acento = "".join(c for c in sem_acento if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", sem_acento).strip().lower()


def limpar(texto: str) -> str:
    """Troca caracteres proibidos em nomes de pastas e remove espaços sobrando."""
    texto = re.sub(CARACTERES_INVALIDOS, " ", texto)
    texto = re.sub(r"\s+", " ", texto)
    return texto.strip(" .")

def filtrar_por_matricula(nomes: list[str], termo: str) -> list[str]:
    """
    Filtra as pastas pelo início da matrícula, usando só os dígitos digitados.
    Ex.: "202" mostra "20231045 - Maria" e "20240012 - João", mas não "1202 - Ana".
    """
    digitos = "".join(c for c in termo if c.isdigit())
    if not digitos:
        return list(nomes)
    padrao = re.compile(rf"(?<!\d){re.escape(digitos)}")
    return [nome for nome in nomes if padrao.search(nome)]