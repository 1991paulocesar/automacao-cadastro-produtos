"""
Módulo responsável pelo cadastro automático de produtos no sistema.
"""
import pandas as pd
from config.positions import CAMPO_CODIGO_PRODUTO
from utils.mouse import clicar, escrever, pressionar, rolar
from utils.wait import esperar_curto


def cadastrar_produtos():
    tabela = pd.read_csv("data/produtos.csv")

    for linha in tabela.index:
        clicar(CAMPO_CODIGO_PRODUTO)

        escrever(tabela.loc[linha, "codigo"])
        pressionar("tab")

        escrever(tabela.loc[linha, "marca"])
        pressionar("tab")

        escrever(tabela.loc[linha, "tipo"])
        pressionar("tab")

        escrever(tabela.loc[linha, "categoria"])
        pressionar("tab")

        escrever(tabela.loc[linha, "vencimento"])
        pressionar("tab")
        pressionar("tab")

        escrever(tabela.loc[linha, "preco_unitario"])
        pressionar("tab")

        escrever(tabela.loc[linha, "custo"])
        pressionar("tab")

        escrever(tabela.loc[linha, "quantidade"])
        pressionar("tab")

        obs = str(tabela.loc[linha, "obs"])
        if obs != "nan":
            escrever(obs)

        pressionar("tab")
        pressionar("enter")
        rolar(500)
        esperar_curto()