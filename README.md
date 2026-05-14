# 🤖 Automação de Cadastro de Produtos

![Status](https://img.shields.io/badge/status-concluído-success)
![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![PyAutoGUI](https://img.shields.io/badge/PyAutoGUI-automação-orange)
![Pandas](https://img.shields.io/badge/pandas-dados-green)
![Site Próprio](https://img.shields.io/badge/sistema-site_próprio-purple)
![License](https://img.shields.io/badge/license-MIT-lightgrey)

> Automação de ponta a ponta desenvolvida **100% do zero** em Python com **PyAutoGUI** — desde o sistema web próprio até o cadastro automático de produtos via CSV. Projeto de portfólio autoral com arquitetura modular, sistema web próprio hospedado e performance otimizada.

---

## 💡 O Que Este Projeto Faz?

Imagina ter uma lista com dezenas de produtos para cadastrar manualmente em um sistema — campo por campo, produto por produto. Esse projeto resolve isso em segundos, de forma totalmente automática.

O fluxo completo é:

```
produtos.csv  →  Python (PyAutoGUI)  →  Sistema Web Próprio (ProductManager)
```

**O que a automação faz:**
- ✅ Abre o navegador e acessa o sistema automaticamente
- ✅ Lê a base de produtos do arquivo CSV com Pandas
- ✅ Preenche todos os campos de cada produto automaticamente
- ✅ Navega entre campos com Tab e confirma com Enter
- ✅ Rola a página e inicia o próximo cadastro sem intervenção humana

**O que esta automação NÃO faz:**
- ❌ Não depende de sistema de terceiros — o site é próprio
- ❌ Não armazena credenciais em texto puro no código
- ❌ Não precisa de cliques manuais durante a execução

---

## 🌐 Sistema Web Próprio — ProductManager

O **sistema de destino foi desenvolvido do zero** como parte do portfólio — tornando o projeto completamente autoral e independente de plataformas externas.

🔗 **[Acesse o ProductManager ao vivo](https://1991paulocesar.gitlab.io/product-manager)**

![Dashboard ProductManager](./assets/preview.png)

O sistema foi construído em HTML/CSS/JavaScript puro e inclui:
- Formulário completo de cadastro de produtos
- Dashboard em tempo real com 4 KPIs
- Gráficos de preço médio e margem por categoria
- Tabela com coluna de margem colorida (verde/amarelo/vermelho)
- Validação de código duplicado
- Resumo financeiro (valor total em estoque e margem média)

---

## 🏗️ Arquitetura do Projeto

```mermaid
flowchart TD
    A[data/produtos.csv] --> B[main.py]
    B --> C[codigo.py]
    C --> D[browser.py]
    C --> E[cadastro.py]
    D --> F[ProductManager\nhttps://1991paulocesar.gitlab.io/product-manager]
    E --> F
    G[config/settings.py] --> C
    H[config/positions.py] --> E
    I[utils/mouse.py] --> E
    J[utils/wait.py] --> E

    subgraph Scripts Auxiliares
        K[scripts/auxiliar_posicao.py]
        L[scripts/teste_tela.py]
    end
```

### Estrutura de Arquivos

```text
automacao-cadastro-produtos/
├── main.py                     # Ponto de entrada da aplicação
├── codigo.py                   # Orquestrador principal do fluxo
│
├── assets/
│   └── preview.png             # Screenshot do sistema em execução
│
├── automation/                 # Módulos de automação
│   ├── browser.py              # Abertura do navegador
│   └── cadastro.py             # Cadastro automático de produtos
│
├── config/                     # Configurações centralizadas
│   ├── settings.py             # Link do sistema, pausas e flags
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
│   └── teste_tela.py           # Verifica resolução da tela
│
├── .gitignore
├── requirements.txt
└── README.md
```

---

## ⚡ Performance

O projeto foi construído com foco em velocidade, utilizando `PAUSE = 0.03` entre os comandos do PyAutoGUI:

```python
pyautogui.PAUSE = 0.03  # 0.03 segundos entre cada comando
```

Para uma base com **64 produtos e 8 campos cada** (512 comandos):

| Configuração | Tempo estimado |
|---|---|
| PAUSE = 1.0 (padrão) | ~8,5 minutos |
| PAUSE = 0.03 (este projeto) | ~15 segundos |

> **~33x mais rápido** com o mesmo resultado.

---

## 🚀 Como Executar

### 1. Pré-requisitos

- Python 3.10 ou superior
- Google Chrome instalado
- Resolução de tela: **1920x1080** (se diferente, remapeie as coordenadas)

### 2. Clonar o repositório

```bash
git clone https://gitlab.com/1991paulocesar/automacao-cadastro-produtos.git
cd automacao-cadastro-produtos
```

### 3. Criar e ativar o ambiente virtual

```bash
# Criar o ambiente
python3 -m venv .venv

# Ativar — Linux/macOS
source .venv/bin/activate

# Ativar — Windows
.venv\Scripts\activate
```

### 4. Instalar as dependências

```bash
pip install -r requirements.txt
```

### 5. Verificar a resolução da sua tela

```bash
python scripts/teste_tela.py
```

> Se o resultado for diferente de `Size(width=1920, height=1080)`, siga para o passo 6. Caso contrário, pule direto para o passo 7.

### 6. Remapear as coordenadas (se necessário)
 
Abra o sistema no navegador: [https://1991paulocesar.gitlab.io/product-manager](https://1991paulocesar.gitlab.io/product-manager)
 
> ⚠️ **Atenção — Barra de Favoritos do Chrome:** as coordenadas deste projeto foram capturadas com a **barra de favoritos oculta**. Se a sua barra estiver visível, os campos do formulário estarão deslocados verticalmente e a automação vai errar os cliques. Você tem duas opções:
> - **Opção A (recomendada):** oculte a barra de favoritos antes de executar — `Ctrl+Shift+B` no Windows/Linux ou `Cmd+Shift+B` no macOS.
> - **Opção B:** mantenha a barra visível, mas recapture todas as coordenadas com o `auxiliar_posicao.py` e atualize o `config/positions.py`.
 
Deixe o navegador **maximizado** e rode o script auxiliar para cada campo:
 
```bash
python scripts/auxiliar_posicao.py
```
 
> O script aguarda **5 segundos** — posicione o mouse no campo desejado e a posição `(x, y)` será exibida no terminal.
 
Repita para cada campo e atualize o arquivo `config/positions.py`:
 
```python
# Coordenadas na ordem do formulário
CAMPO_CODIGO_PRODUTO = (x, y)   # Campo "Código do produto"
CAMPO_MARCA          = (x, y)   # Campo "Marca"
CAMPO_TIPO           = (x, y)   # Campo "Tipo"
CAMPO_CATEGORIA      = (x, y)   # Campo "Categoria" (dropdown)
CAMPO_VENCIMENTO     = (x, y)   # Campo "Vencimento"
CAMPO_PRECO          = (x, y)   # Campo "Preço unitário"
CAMPO_CUSTO          = (x, y)   # Campo "Custo"
CAMPO_QUANTIDADE     = (x, y)   # Campo "Quantidade"
CAMPO_OBS            = (x, y)   # Campo "Observações"
BOTAO_CADASTRAR      = (x, y)   # Botão "Cadastrar produto"
```

### 7. Executar a automação

```bash
python main.py
```

> ⚠️ **Não mova o mouse** durante a execução — o PyAutoGUI controla o cursor. Para interromper de emergência, mova o mouse para o **canto superior esquerdo** da tela (FAILSAFE ativo).

---

## 📋 Formato da Base de Dados

O arquivo `data/produtos.csv` contém os dados reais do projeto **Power BI Dashboard Comercial** (mesmo portfólio), conectando os dois projetos em um pipeline completo.

| Coluna | Tipo | Exemplo |
|---|---|---|
| `codigo` | texto | `PRD001` |
| `marca` | texto | `Nestle` |
| `tipo` | texto | `UHT 1L` |
| `categoria` | texto | `alimento` |
| `vencimento` | data (YYYY-MM-DD) | `2026-08-05` |
| `preco_unitario` | número | `4.80` |
| `custo` | número | `3.31` |
| `quantidade` | inteiro | `400` |
| `obs` | texto (opcional) | `Verificar validade` |

> 💡 O CSV não usa acentos ou cedilha para garantir compatibilidade total com o PyAutoGUI em qualquer sistema.

---

## 📦 Dependências

```
pyautogui       # Automação de mouse e teclado
pandas          # Leitura e manipulação do CSV
openpyxl        # Suporte a arquivos Excel
python-dotenv   # Leitura de variáveis de ambiente
```

```bash
pip install -r requirements.txt
```

---

## 🔮 Melhorias Futuras

- **Selenium/Playwright** — substituir PyAutoGUI por automação via DOM, eliminando dependência de coordenadas fixas de tela
- **Log de execução** — registrar produtos cadastrados com sucesso e falhas em arquivo `.log`
- **Tratamento de erros** — retry automático em caso de falha no cadastro de um produto
- **Interface CLI** — menu interativo para escolher o arquivo CSV antes de executar
- **Relatório final** — exibir resumo ao final (total cadastrado, tempo gasto, erros)
- **Integração com Power BI** — exportar os dados cadastrados diretamente para atualizar o dashboard

---

## 🔗 Projetos Relacionados

Este projeto faz parte de um portfólio integrado:

| Projeto | Tecnologias | Link |
|---|---|---|
| **Dashboard Comercial** | SQL · Power BI · DBeaver | [Ver repositório](https://gitlab.com/1991paulocesar/Projeto-de-Power-Bi) |
| **ProductManager (sistema web)** | HTML · CSS · JavaScript | [Ver ao vivo](https://1991paulocesar.gitlab.io/product-manager) |
| **Automação de Cadastro** | Python · PyAutoGUI · Pandas | Este repositório |
