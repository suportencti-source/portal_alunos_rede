"""Widgets reutilizáveis: rótulos, botões, campos e mensagens."""

import tkinter as tk

from portal.interface import estilos as e


def rotulo(quadro, texto, fonte=e.FONTE_ROTULO, cor=e.COR_TEXTO) -> tk.Label:
    label = tk.Label(quadro, text=texto, font=fonte, bg=e.COR_FUNDO, fg=cor)
    label.pack(anchor="w")
    return label


def botao(quadro, texto, comando, cor=e.COR_PRIMARIA, cor_ativa=e.COR_PRIMARIA_ATIVA):
    b = tk.Button(
        quadro, text=texto, font=e.FONTE_BOTAO, bg=cor, fg="white",
        activebackground=cor_ativa, activeforeground="white",
        relief="flat", cursor="hand2", pady=10, command=comando,
    )
    b.pack(fill="x", pady=(0, 10))
    return b


def campo_texto(quadro) -> tk.Entry:
    campo = tk.Entry(quadro, font=e.FONTE_CAMPO, relief="solid", bd=1)
    campo.pack(fill="x", ipady=6, pady=(4, 12))
    return campo


def caixa_lista(quadro, altura: int) -> tk.Listbox:
    lista = tk.Listbox(
        quadro, font=e.FONTE_LISTA, height=altura, exportselection=False,
        selectmode="browse", relief="solid", bd=1,
    )
    lista.pack(fill="x")
    return lista


def area_mensagem(quadro) -> tk.Label:
    label = tk.Label(
        quadro, text="", font=e.FONTE_MENSAGEM, bg=e.COR_FUNDO,
        fg=e.COR_TEXTO, wraplength=540, justify="left",
    )
    label.pack(anchor="w", fill="x", pady=(8, 0))
    return label


def mostrar_mensagem(label: tk.Label, texto: str, tipo: str) -> None:
    """Mostra uma mensagem colorida: 'sucesso', 'aviso' ou 'erro'."""
    label.config(text=texto, fg=e.CORES_MENSAGEM.get(tipo, e.COR_TEXTO))


def quadro_tela(janela) -> tk.Frame:
    return tk.Frame(janela, bg=e.COR_FUNDO, padx=40, pady=25)