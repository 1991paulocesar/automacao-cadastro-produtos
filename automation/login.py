"""
Módulo responsável pelo fluxo de login no sistema.
"""
from config.credentials import USUARIO, SENHA
from utils.mouse import pressionar, escrever
from utils.wait import esperar_medio


def realizar_login():
    pressionar("tab")
    esperar_medio()
    escrever(USUARIO)

    pressionar("tab")
    esperar_medio()
    escrever(SENHA)

    pressionar("tab")
    pressionar("enter")
    esperar_medio()