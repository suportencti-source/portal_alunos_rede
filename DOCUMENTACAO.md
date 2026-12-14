# Portal de Pastas dos Alunos

Aplicação desktop em Python (Tkinter) que permite ao aluno acessar um diretório compartilhado da rede, localizar seu curso e criar (ou abrir) a sua pasta pessoal, identificada pelo nome e pela matrícula.

---

## 1. Visão geral

| Item | Descrição |
|---|---|
| Linguagem | Python 3 |
| Interface | Tkinter (biblioteca padrão) |
| Dependências externas | Nenhuma |
| Sistemas suportados | Windows (principal), macOS e Linux |
| Público | Alunos, que usam o programa nos computadores da instituição |

---

## 2. Fluxo do usuário

O programa possui três telas.

**Tela 1: Seleção de curso**
Lista as subpastas do diretório de cursos definido em `config.json`. O aluno seleciona um curso e clica em *Continuar* ou dá duplo clique.

**Tela 2: Seleção da pasta do aluno**
Lista as pastas de alunos dentro do curso escolhido. A partir daqui o aluno pode:
- abrir a própria pasta no Explorador de Arquivos;
- ir para a tela de criação, caso ainda não tenha pasta;
- voltar e escolher outro curso.

**Tela 3: Criação da pasta**
O aluno informa nome, matrícula e curso (campo somente leitura, pré-preenchido). A pasta é criada com o nome montado a partir do formato configurado. O padrão é `{matricula} - {nome}`, por exemplo `20231045 - Maria da Silva`.

A tecla **Enter** avança para a próxima etapa, conforme a tela visível.

---

## 3. Regras de negócio

- **Nunca apaga nada.** Se a pasta já existir, ela apenas é selecionada e o aluno recebe um aviso.
- **Evita duplicatas** comparando nomes normalizados: sem acentos e sem diferença entre maiúsculas e minúsculas.
- **Sanitização:** caracteres proibidos em nomes de pastas (`/ \ : * ? " < > |`) são trocados por espaço. Espaços repetidos são reduzidos e pontos e espaços nas extremidades são removidos.
- **Nomes reservados do Windows** (`CON`, `PRN`, `AUX`, `NUL`, `COM1`–`COM9`, `LPT1`–`LPT9`) são rejeitados.
- **Tamanho máximo** do nome final é controlado por `tamanho_maximo_nome`.
- Pastas que começam com `.` ou `$` são ocultadas das listas.
- As listas são ordenadas alfabeticamente, sem considerar acentos.

---

## 4. Configuração

O arquivo `config.json` é **opcional** e deve ficar na mesma pasta de onde o programa é executado. Se ele não existir ou tiver erro de formato, o programa usa os valores padrão.

```json
{
    "caminho_rede_cursos": "\\\\servidor\\compartilhado\\cursos",
    "formato_nome_pasta": "{matricula} - {nome}",
    "tamanho_maximo_nome": 120
}
```

| Chave | Padrão | Função |
|---|---|---|
| `caminho_rede_cursos` | `\\servidor\compartilhado\cursos` | Diretório de rede onde ficam as pastas dos cursos |
| `formato_nome_pasta` | `{matricula} - {nome}` | Modelo do nome da pasta. Aceita os marcadores `{matricula}` e `{nome}` |
| `tamanho_maximo_nome` | `120` | Número máximo de caracteres do nome da pasta |

> **Atenção:** o `.gitignore` do projeto ignora todos os arquivos `*.json`. Por isso, o `config.json` de produção deve ser mantido e distribuído separadamente do repositório.

---

## 5. Estrutura do projeto

```
projeto/
├── main.py                       # Ponto de entrada
├── requirements.txt              # Vazio (sem dependências externas)
├── .gitignore
├── config.json                   # Opcional, não versionado
└── portal/
    ├── __init__.py
    ├── config.py                 # Dataclass Configuracao e leitura do JSON
    ├── erros.py                  # Exceção ErroAplicacao
    ├── rede.py                   # Verificação de acesso e listagem de pastas
    ├── pastas.py                 # Montagem do nome e criação das pastas
    ├── sistema.py                # Abertura de pastas no sistema operacional
    ├── texto.py                  # Normalização e limpeza de texto
    └── interface/
        ├── __init__.py
        ├── janela.py             # Classe PortalPastasAlunos (telas e navegação)
        ├── componentes.py        # Widgets reutilizáveis
        └── estilos.py            # Cores e fontes centralizadas
```

### Responsabilidade de cada módulo

| Módulo | Responsabilidade |
|---|---|
| `main.py` | Carrega a configuração, cria a janela e inicia o loop principal |
| `config.py` | Lê o `config.json` e aplica valores padrão |
| `erros.py` | Define `ErroAplicacao`, cuja mensagem já está pronta para o aluno |
| `rede.py` | Confere se a rede está acessível e lista subpastas |
| `pastas.py` | Valida dados, monta o nome, evita duplicatas e cria a pasta |
| `sistema.py` | Abre a pasta no gerenciador de arquivos do sistema |
| `texto.py` | Sanitiza e normaliza textos |
| `interface/janela.py` | Monta as três telas e controla a navegação |
| `interface/componentes.py` | Funções que criam rótulos, botões, campos, listas e mensagens |
| `interface/estilos.py` | Concentra cores, fontes e cores de mensagens |

A separação entre **interface** (`interface/`) e **lógica** (`rede`, `pastas`, `sistema`, `texto`) deve ser mantida.

---

## 6. Tratamento de erros

Erros esperados são lançados como `ErroAplicacao`, com mensagens em português pensadas para o aluno.

| Situação | Comportamento |
|---|---|
| Rede indisponível | Mensagem orientando a verificar a conexão ou a VPN |
| Sem permissão de leitura | Mensagem orientando a procurar o setor de TI |
| Sem permissão de escrita | Mensagem orientando a procurar o setor de TI |
| Nenhum curso cadastrado | Mensagem pedindo à coordenação que verifique os cadastros |
| Campos vazios | Mensagem pedindo o preenchimento |
| Nome ou matrícula só com símbolos | Mensagem pedindo letras e números |
| Falha ao abrir o Explorador | Aviso com o caminho da pasta |

As mensagens são coloridas por tipo: **sucesso** (verde), **aviso** (âmbar) e **erro** (vermelho).

---

## 7. Diretrizes para contribuir

1. Manter todas as mensagens ao usuário em português.
2. Preservar a regra de **nunca apagar arquivos**.
3. Centralizar novas cores e fontes em `estilos.py`.
4. Lançar erros de usuário com `ErroAplicacao`, e não com exceções genéricas.
5. Manter a separação entre interface e lógica de negócio.
6. Não adicionar dependências externas sem necessidade, pois o projeto foi pensado para rodar com a biblioteca padrão.

---

## 8. Execução em ambiente de desenvolvimento

```bash
python main.py
```

Requisitos: Python 3.10 ou superior (a sintaxe `str | None` exige 3.10+). O Tkinter já vem incluído na instalação oficial do Python para Windows e macOS. No Linux, pode ser necessário instalar o pacote `python3-tk`.

Para instruções de compilação e distribuição aos computadores, consulte o arquivo **TUTORIAL_COMPILACAO_E_DISTRIBUICAO.md**.
