"""
Módulo responsável por abrir o navegador com o link do sistema.

⚠️ Compatibilidade:
- Linux/macOS: utiliza o comando 'google-chrome'
- Windows: utilize 'start chrome' ou o caminho completo do Chrome,
  por exemplo: os.system('start chrome "URL"')
"""
import os
from config.settings import LINK_SISTEMA
from utils.wait import esperar_longo


def abrir_navegador():
    os.system(f'google-chrome "{LINK_SISTEMA}"')
    esperar_longo()