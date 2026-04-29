# 🤖 Automação de Cadastro de Produtos

![Status](https://img.shields.io/badge/status-conclu%C3%ADdo-success)
![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![PyAutoGUI](https://img.shields.io/badge/PyAutoGUI-automa%C3%A7%C3%A3o-orange)
![License](https://img.shields.io/badge/license-MIT-green)

> Automação desenvolvida em Python com **PyAutoGUI** para realizar o cadastro automático de produtos em um sistema web a partir de uma base de dados em CSV — inspirada no projeto do **Intensivão de Python da [Hashtag Treinamentos](https://www.hashtagtreinamentos.com)**, com refatoração completa de arquitetura, segurança e performance.

---

## 💡 O Que Este Projeto Faz?

Imagina ter uma lista com centenas de produtos para cadastrar manualmente em um sistema web — campo por campo, linha por linha. Essa automação resolve isso em segundos.

O script lê uma base de dados em CSV, abre o navegador automaticamente, faz login no sistema e preenche cada produto sem nenhuma intervenção humana.

**O que a automação faz:**

- ✅ Abre o navegador e acessa o sistema automaticamente
- ✅ Realiza login com credenciais protegidas via `.env`
- ✅ Lê a base de produtos do arquivo CSV
- ✅ Preenche todos os campos de cada produto automaticamente
- ✅ Navega entre campos com Tab e confirma com Enter
- ✅ Rola a página e inicia o próximo cadastro

**O que esta automação NÃO faz:**

- ❌ Não acessa dados bancários ou sistemas críticos
- ❌ Não armazena senhas em texto puro no código
- ❌ Não depende de cliques manuais durante a execução

---

## 🎬 Diferenciais em Relação ao Projeto Original

| Item | Original (Hashtag) | Esta Versão |
|---|---|---|
| Estrutura | ❌ 1 arquivo único (`codigo.py`) | ✅ Arquitetura modular com 10+ arquivos |
| Credenciais | ❌ Hard-coded no código | ✅ Protegidas via `.env` |
| Configurações | ❌ Espalhadas no código | ✅ Centralizadas em `config/` |
| Coordenadas de tela | ❌ Inline no código | ✅ Centralizadas em `positions.py` |
| Funções utilitárias | ❌ Nenhuma | ✅ `utils/mouse.py` e `utils/wait.py` |
| Documentação | ❌ Comentários excessivos | ✅ Docstrings em todos os módulos |
| `PAUSE` entre comandos | ❌ `1.0` segundo | ✅ `0.03` segundos (~33x mais rápido) |
| Scroll da página | ❌ `scroll(5000)` — travava | ✅ `scroll(500)` — fluido e eficiente |
| Separação de dados | ❌ CSV na raiz | ✅ CSV isolado em `data/` |
| Padrão de variáveis | ❌ `Tabela` (maiúsculo) | ✅ `tabela` (PEP8) |

---

## ⚡ Ganho de Performance

A principal otimização foi reduzir o `PAUSE` padrão do PyAutoGUI:

```python
# Original da Hashtag
pyautogui.PAUSE = 1.0  # 1 segundo entre cada comando

# Esta versão
pyautogui.PAUSE = 0.03  # 0.03 segundos entre cada comando
```

Para uma base com **100 produtos e 7 campos cada** (700 comandos):

| Versão | Tempo estimado |
|---|---|
| Original (PAUSE = 1.0) | ~12 minutos |
| Esta versão (PAUSE = 0.03) | ~21 segundos |

> **~33x mais rápido** — mesmo resultado, fração do tempo.

---

## 🏗️ Arquitetura do Projeto

```text
automacao/
├── main.py                     # Ponto de entrada da aplicação
├── codigo.py                   # Orquestrador principal do fluxo
│
├── automation/                 # Módulos de automação
│   ├── browser.py              # Abertura do navegador
│   ├── login.py                # Fluxo de login
│   └── cadastro.py             # Cadastro automático de produtos
│
├── config/                     # Configurações centralizadas
│   ├── settings.py             # Link, pausas e flags
│   ├── credentials.py          # Credenciais via .env
│   └── positions.py            # Coordenadas de tela (x, y)
│
├── utils/                      # Funções utilitárias
│   ├── mouse.py                # Controle de mouse e teclado
│   └── wait.py                 # Controle de tempo e espera
│
├── data/
│   └── produtos.csv            # Base de produtos para cadastro
│
├── scripts/                    # Ferramentas auxiliares
│   ├── auxiliar_posicao.py     # Captura coordenadas da tela
│   └── teste_tela.py           # Testa resolução da tela
│
├── .env.example                # Exemplo de configuração
├── .gitignore                  # Arquivos ignorados pelo Git
├── requirements.txt            # Dependências do projeto
└── README.md                   # Este arquivo
```

---

## 🚀 Como Executar

### 1. Clonar o repositório

```bash
git clone https://gitlab.com/1991paulocesar/automacao-cadastro-produtos.git
cd automacao-cadastro-produtos
```

### 2. Criar e ativar o ambiente virtual

```bash
# Criar
python -m venv .venv

# Ativar — Windows
.venv\Scripts\activate

# Ativar — Linux/macOS
source .venv/bin/activate
```

### 3. Instalar as dependências

```bash
pip install -r requirements.txt
```

### 4. Configurar as credenciais

Crie um arquivo `.env` na raiz do projeto baseado no `.env.example`:

```env
USUARIO=seu_usuario_aqui
SENHA=sua_senha_aqui
```

> ⚠️ **Nunca suba o arquivo `.env` para o repositório!** Ele já está no `.gitignore`.

### 5. Conferir as coordenadas de tela

Se necessário, ajuste as coordenadas em `config/positions.py` para a sua resolução.
Use o script auxiliar para descobrir as posições corretas:

```bash
python scripts/auxiliar_posicao.py
```

> O script aguarda 5 segundos — posicione o mouse no campo desejado e a posição será exibida no terminal.

### 6. Executar a automação

```bash
python main.py
```

> ⚠️ **Compatibilidade do navegador:**
> - **Linux/macOS:** usa `google-chrome` via `os.system`
> - **Windows:** edite `browser.py` e substitua por `start chrome` ou o caminho completo do executável

---

## 📦 Dependências

```
pyautogui       # Automação de mouse e teclado
pandas          # Leitura e manipulação do CSV
openpyxl        # Suporte a arquivos Excel (opcional)
python-dotenv   # Leitura de variáveis de ambiente (.env)
```

Instale tudo com:

```bash
pip install -r requirements.txt
```

---

## 📋 Formato da Base de Dados

O arquivo `data/produtos.csv` deve conter as seguintes colunas:

| Coluna | Descrição | Exemplo |
|---|---|---|
| `codigo` | Código do produto | `ABC123` |
| `marca` | Marca do produto | `Nike` |
| `tipo` | Tipo do produto | `Tênis` |
| `categoria` | Categoria | `Esportivo` |
| `preco_unitario` | Preço de venda | `299.90` |
| `custo` | Custo do produto | `150.00` |
| `obs` | Observações (opcional) | `Lançamento 2025` |

---

## 🔮 Melhorias Futuras

- **Selenium/Playwright** — substituir PyAutoGUI por automação via DOM, eliminando dependência de coordenadas fixas de tela
- **Log de execução** — registrar produtos cadastrados com sucesso e falhas em arquivo de log
- **Tratamento de erros** — retry automático em caso de falha no cadastro de um produto
- **Interface CLI** — menu interativo para escolher o arquivo CSV antes de executar
- **Relatório final** — exibir resumo ao final da execução (total cadastrado, tempo gasto, erros)

---

## 📝 Sobre o Projeto

Este projeto foi desenvolvido como exercício prático de automação com Python, tendo como base o **Intensivão de Python da [Hashtag Treinamentos](https://www.hashtagtreinamentos.com)**. O código original foi completamente refatorado com foco em arquitetura modular, boas práticas de segurança e ganho de performance.

Faz parte do meu portfólio de transição de carreira para a área de dados e tecnologia.

---

*Desenvolvido por [Paulo César](https://www.linkedin.com/in/paulocesar1991/) ☕*