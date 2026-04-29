import os

IGNORAR = {
    ".venv",
    "venv",
    "__pycache__",
    ".git",
    ".idea",
    ".vscode",
    "site-packages"
}


def gerar_arvore(diretorio, arquivo, prefixo=""):
    itens = [
        i for i in sorted(os.listdir(diretorio))
        if i not in IGNORAR
    ]

    total = len(itens)

    for indice, item in enumerate(itens):
        caminho = os.path.join(diretorio, item)
        ultimo = indice == total - 1

        conector = "└── " if ultimo else "├── "
        novo_prefixo = prefixo + ("    " if ultimo else "│   ")

        arquivo.write(prefixo + conector + item + "\n")

        if os.path.isdir(caminho):
            gerar_arvore(caminho, arquivo, novo_prefixo)


def main():
    raiz = "automacao"  # 👈 SUA PASTA DE PROJETO

    with open("estrutura.md", "w", encoding="utf-8") as f:
        f.write("```text\n")
        f.write(f"{raiz}/\n")
        gerar_arvore(raiz, f)
        f.write("```\n")


if __name__ == "__main__":
    main()
