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


def campo_texto(quadro, variavel: tk.StringVar | None = None) -> tk.Entry:
    campo = tk.Entry(
        quadro, font=e.FONTE_CAMPO, relief="solid", bd=1, textvariable=variavel,
    )
    campo.pack(fill="x", ipady=6, pady=(4, 12))
    return campo


def campo_pesquisa(quadro, dica: str, ao_mudar):
    """
    Campo de pesquisa com texto de dica (placeholder).
    Retorna (campo, obter, limpar):
      obter()  -> texto digitado ("" enquanto a dica estiver aparecendo)
      limpar() -> volta a mostrar a dica
    ao_mudar() é chamada a cada alteração feita pelo aluno.
    """
    variavel = tk.StringVar()
    estado = {"dica": True}

    campo = tk.Entry(
        quadro, font=e.FONTE_CAMPO, relief="solid", bd=1,
        textvariable=variavel, fg=e.COR_DICA,
    )
    campo.pack(fill="x", ipady=6, pady=(4, 12))

    def mostrar_dica() -> None:
        estado["dica"] = True
        variavel.set(dica)
        campo.config(fg=e.COR_DICA)

    def esconder_dica() -> None:
        estado["dica"] = False
        variavel.set("")
        campo.config(fg=e.COR_SECUNDARIA)

    def ao_entrar(_evento) -> None:
        if estado["dica"]:
            esconder_dica()

    def ao_sair(_evento) -> None:
        if not variavel.get():
            mostrar_dica()

    def ao_digitar(*_) -> None:
        if not estado["dica"]:
            ao_mudar()

    campo.bind("<FocusIn>", ao_entrar)
    campo.bind("<FocusOut>", ao_sair)
    variavel.trace_add("write", ao_digitar)
    mostrar_dica()

    def obter() -> str:
        return "" if estado["dica"] else variavel.get()

    return campo, obter, mostrar_dica


def caixa_lista(quadro, altura: int) -> tk.Listbox:
    lista = tk.Listbox(
        quadro, font=e.FONTE_LISTA, height=altura, exportselection=False,
        selectmode="browse", relief="solid", bd=1,
    )
    lista.pack(fill="x")
    return lista


def area_mensagem(quadro, fonte=e.FONTE_MENSAGEM, cor=e.COR_TEXTO) -> tk.Label:
    """Texto que quebra linha conforme a largura da janela."""
    label = tk.Label(
        quadro, text="", font=fonte, bg=e.COR_FUNDO,
        fg=cor, wraplength=340, justify="left",
    )
    label.pack(anchor="w", fill="x", pady=(8, 0))
    label.bind(
        "<Configure>",
        lambda evento: label.config(wraplength=max(evento.width - 4, 150)),
    )
    return label


def mostrar_mensagem(label: tk.Label, texto: str, tipo: str) -> None:
    """Mostra uma mensagem colorida: 'sucesso', 'aviso' ou 'erro'."""
    label.config(text=texto, fg=e.CORES_MENSAGEM.get(tipo, e.COR_TEXTO))


def quadro_tela(janela) -> tk.Frame:
    return tk.Frame(janela, bg=e.COR_FUNDO, padx=40, pady=25)