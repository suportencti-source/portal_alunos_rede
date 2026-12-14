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