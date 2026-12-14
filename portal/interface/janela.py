import os
import tkinter as tk
from tkinter import ttk, messagebox

from portal import rede, pastas, sistema
from portal.config import Configuracao
from portal.erros import ErroAplicacao
from portal.interface import componentes as w
from portal.interface import estilos as e
from portal.texto import filtrar_por_matricula


class PortalPastasAlunos:
    """
    Três telas:
      1. Escolher o curso
      2. Escolher a pasta do aluno (ou criar uma nova)
      3. Criar a pasta do aluno
    """

    TAMANHO_INICIAL = "460x640"
    TAMANHO_MINIMO = (400, 560)

    def __init__(self, janela: tk.Tk, config: Configuracao):
        self.janela = janela
        self.config = config
        self.curso_selecionado: str | None = None
        self.cursos: list[str] = []
        self.alunos: list[str] = []
        self.alunos_visiveis: list[str] = []

        self.janela.title("Minha pasta na rede")
        self.janela.geometry(self.TAMANHO_INICIAL)
        self.janela.minsize(*self.TAMANHO_MINIMO)
        self.janela.resizable(True, True)
        self.janela.configure(bg=e.COR_FUNDO)

        self.janela.option_add("*TCombobox*Listbox.font", e.FONTE_CAMPO)
        ttk.Style().configure("Grande.TCombobox", font=e.FONTE_CAMPO)

        self.area = tk.Frame(janela, bg=e.COR_FUNDO)
        self.area.pack(fill="both", expand=True)

        self.tela_cursos = self._montar_tela_cursos()
        self.tela_alunos = self._montar_tela_alunos()
        self.tela_criar = self._montar_tela_criar()

        self.janela.bind("<Return>", self._tecla_enter)
        self._ir_para(self.tela_cursos)
        self._carregar_cursos()

    # ----- navegação --------------------------------------------------------

    def _ir_para(self, tela: tk.Frame) -> None:
        for t in (self.tela_cursos, self.tela_alunos, self.tela_criar):
            t.pack_forget()
        tela.pack(fill="both", expand=True)

    def _tecla_enter(self, evento=None) -> None:
        if self.tela_cursos.winfo_ismapped():
            self._avancar_curso()
        elif self.tela_criar.winfo_ismapped():
            self._criar()

    # ----- tela 1: cursos ---------------------------------------------------

    def _montar_tela_cursos(self) -> tk.Frame:
        quadro = w.quadro_tela(self.area)
        w.rotulo(quadro, "1. Selecione o seu curso", e.FONTE_TITULO)
        w.rotulo(quadro, "Clique no curso e depois em Continuar.",
                 e.FONTE_MENSAGEM, e.COR_SECUNDARIA)
        tk.Frame(quadro, bg=e.COR_FUNDO, height=12).pack()

        self.lista_cursos = w.caixa_lista(quadro, altura=8)
        self.lista_cursos.bind("<Double-Button-1>", lambda evento: self._avancar_curso())

        tk.Frame(quadro, bg=e.COR_FUNDO, height=12).pack()
        w.botao(quadro, "Continuar", self._avancar_curso)
        self.msg_cursos = w.area_mensagem(quadro)
        return quadro

    def _carregar_cursos(self) -> None:
        self.lista_cursos.delete(0, tk.END)
        w.mostrar_mensagem(self.msg_cursos, "", "")
        try:
            self.cursos = rede.listar_pastas(self.config.caminho_rede_cursos)
        except ErroAplicacao as erro:
            self.cursos = []
            w.mostrar_mensagem(self.msg_cursos, str(erro), "erro")
            return

        if not self.cursos:
            w.mostrar_mensagem(
                self.msg_cursos,
                "Nenhum curso foi encontrado na rede.\n"
                "Verifique com a coordenação se os cursos já foram cadastrados.",
                "erro",
            )
            return

        for curso in self.cursos:
            self.lista_cursos.insert(tk.END, curso)

    def _avancar_curso(self) -> None:
        selecao = self.lista_cursos.curselection()
        if not selecao:
            w.mostrar_mensagem(self.msg_cursos, "Selecione um curso na lista.", "aviso")
            return
        self.curso_selecionado = self.cursos[selecao[0]]
        self._carregar_alunos()
        self._ir_para(self.tela_alunos)

    # ----- tela 2: pastas dos alunos ----------------------------------------

    def _montar_tela_alunos(self) -> tk.Frame:
        quadro = w.quadro_tela(self.area)
        w.rotulo(quadro, "2. Selecione a sua pasta", e.FONTE_TITULO)
        self.rotulo_curso = w.rotulo(quadro, "", e.FONTE_MENSAGEM, e.COR_SECUNDARIA)
        tk.Frame(quadro, bg=e.COR_FUNDO, height=8).pack()

        _campo, self._obter_busca, self._limpar_busca = w.campo_pesquisa(
            quadro, "Pesquise pela sua matrícula", self._mostrar_alunos,
        )

        self.lista_alunos = w.caixa_lista(quadro, altura=7)
        self.lista_alunos.bind("<Double-Button-1>", lambda evento: self._abrir_aluno())

        tk.Frame(quadro, bg=e.COR_FUNDO, height=12).pack()
        w.botao(quadro, "Abrir minha pasta", self._abrir_aluno,
                e.COR_SUCESSO, e.COR_SUCESSO_ATIVA)
        w.botao(quadro, "Não tem sua pasta criada? Crie aqui", self._ir_criar,
                e.COR_ROXA, e.COR_ROXA_ATIVA)
        w.botao(quadro, "Voltar e escolher outro curso",
                lambda: self._ir_para(self.tela_cursos),
                e.COR_NEUTRA, e.COR_NEUTRA_ATIVA)

        self.msg_alunos = w.area_mensagem(quadro)
        return quadro

    def _carregar_alunos(self, selecionar: str | None = None) -> None:
        self._limpar_busca()
        w.mostrar_mensagem(self.msg_alunos, "", "")
        self.rotulo_curso.config(text=f"Curso: {self.curso_selecionado}")
        self.alunos = []
        try:
            self.alunos = rede.listar_pastas(self._caminho_curso())
        except ErroAplicacao as erro:
            self.lista_alunos.delete(0, tk.END)
            self.alunos_visiveis = []
            w.mostrar_mensagem(self.msg_alunos, str(erro), "erro")
            return

        if not self.alunos:
            self.lista_alunos.delete(0, tk.END)
            self.alunos_visiveis = []
            w.mostrar_mensagem(
                self.msg_alunos,
                "Ainda não há pastas de alunos neste curso.\n"
                "Clique em \"Não tem sua pasta criada? Crie aqui\".",
                "aviso",
            )
            return

        self._mostrar_alunos(selecionar)

    def _mostrar_alunos(self, selecionar: str | None = None) -> None:
        """Preenche a lista conforme a pesquisa por matrícula."""
        termo = self._obter_busca()
        self.alunos_visiveis = filtrar_por_matricula(self.alunos, termo)

        self.lista_alunos.delete(0, tk.END)
        for nome in self.alunos_visiveis:
            self.lista_alunos.insert(tk.END, nome)

        if not self.alunos_visiveis:
            w.mostrar_mensagem(
                self.msg_alunos,
                "Nenhuma pasta encontrada com essa matrícula.\n"
                "Confira o número ou apague a pesquisa.",
                "aviso",
            )
            return

        w.mostrar_mensagem(self.msg_alunos, "", "")
        if selecionar and selecionar in self.alunos_visiveis:
            indice = self.alunos_visiveis.index(selecionar)
            self.lista_alunos.selection_set(indice)
            self.lista_alunos.see(indice)

    def _caminho_curso(self) -> str:
        return os.path.join(self.config.caminho_rede_cursos, self.curso_selecionado)

    def _abrir_aluno(self) -> None:
        selecao = self.lista_alunos.curselection()
        if not selecao:
            w.mostrar_mensagem(self.msg_alunos, "Selecione a sua pasta na lista.", "aviso")
            return
        caminho = os.path.join(self._caminho_curso(), self.alunos_visiveis[selecao[0]])
        try:
            sistema.abrir_pasta(caminho)
            w.mostrar_mensagem(self.msg_alunos, "Sua pasta foi aberta.", "sucesso")
        except ErroAplicacao as erro:
            messagebox.showwarning("Atenção", str(erro))

    def _ir_criar(self) -> None:
        self.combo_curso["values"] = self.cursos
        self.combo_curso.set(self.curso_selecionado)
        w.mostrar_mensagem(self.msg_criar, "", "")
        self._atualizar_previa()
        self._ir_para(self.tela_criar)

    # ----- tela 3: criar pasta ----------------------------------------------

    def _montar_tela_criar(self) -> tk.Frame:
        quadro = w.quadro_tela(self.area)
        w.rotulo(quadro, "Criar minha pasta", e.FONTE_TITULO)
        w.rotulo(quadro, "Preencha os campos abaixo e clique em Criar pasta.",
                 e.FONTE_MENSAGEM, e.COR_SECUNDARIA)
        tk.Frame(quadro, bg=e.COR_FUNDO, height=10).pack()

        self.var_nome = tk.StringVar()
        self.var_matricula = tk.StringVar()
        self.var_nome.trace_add("write", self._atualizar_previa)
        self.var_matricula.trace_add("write", self._atualizar_previa)

        w.rotulo(quadro, "Insira seu nome:")
        self.campo_nome = w.campo_texto(quadro, self.var_nome)

        w.rotulo(quadro, "Insira sua matrícula:")
        self.campo_matricula = w.campo_texto(quadro, self.var_matricula)

        w.rotulo(quadro, "Selecione seu curso:")
        self.combo_curso = ttk.Combobox(quadro, state="readonly", style="Grande.TCombobox")
        self.combo_curso.pack(fill="x", ipady=6, pady=(4, 16))

        w.rotulo(quadro, "Sua pasta será:")
        self.rotulo_previa = w.area_mensagem(quadro, e.FONTE_PREVIA, e.COR_TEXTO)
        self.rotulo_previa.pack_configure(pady=(4, 16))

        w.botao(quadro, "Criar pasta", self._criar)
        w.botao(quadro, "Voltar", lambda: self._ir_para(self.tela_alunos),
                e.COR_NEUTRA, e.COR_NEUTRA_ATIVA)

        self.msg_criar = w.area_mensagem(quadro)
        self._atualizar_previa()
        return quadro

    def _atualizar_previa(self, *_) -> None:
        nome_final = pastas.previsualizar_nome(
            self.var_nome.get(), self.var_matricula.get(), self.config,
        )
        self.rotulo_previa.config(
            text=nome_final or "Preencha o nome e a matrícula para ver o nome da pasta.",
        )

    def _criar(self) -> None:
        curso = self.combo_curso.get()
        try:
            nome_pasta, ja_existia = pastas.criar_pasta_aluno(
                self.campo_nome.get(),
                self.campo_matricula.get(),
                curso,
                self.config,
            )
        except ErroAplicacao as erro:
            w.mostrar_mensagem(self.msg_criar, str(erro), "erro")
            return

        # Volta para a lista do curso escolhido e seleciona a pasta
        self.curso_selecionado = curso
        self._carregar_alunos(selecionar=nome_pasta)
        self._ir_para(self.tela_alunos)

        if ja_existia:
            w.mostrar_mensagem(
                self.msg_alunos,
                "Sua pasta já existia e foi selecionada na lista. Nenhum arquivo foi apagado.",
                "aviso",
            )
        else:
            w.mostrar_mensagem(
                self.msg_alunos,
                "Pronto! Sua pasta foi criada. Ela já está selecionada na lista.",
                "sucesso",
            )