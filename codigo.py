# ======================================================
# BIBLIOTECAS
# ======================================================

import pyautogui

from config.settings import PAUSE_PADRAO, FAILSAFE_ATIVO

from automation.browser import abrir_navegador
from automation.login import realizar_login
from automation.cadastro import cadastrar_produtos


# ======================================================
# FUNÇÃO PRINCIPAL
# ======================================================

def main():
    # Configurações globais do PyAutoGUI
    pyautogui.FAILSAFE = FAILSAFE_ATIVO
    pyautogui.PAUSE = PAUSE_PADRAO

    # Fluxo da automação
    abrir_navegador()
    realizar_login()
    cadastrar_produtos()


# ======================================================
# PONTO DE ENTRADA
# ======================================================

if __name__ == "__main__":
    main()
