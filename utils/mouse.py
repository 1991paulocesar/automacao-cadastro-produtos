"""
Funções utilitárias relacionadas ao controle do mouse.
"""
import pyautogui


def clicar(posicao):
    """
    Clica em uma posição (x, y)
    """
    pyautogui.click(*posicao)


def escrever(texto):
    """
    Digita um texto convertido para string
    """
    pyautogui.write(str(texto))


def pressionar(tecla):
    """
    Pressiona uma tecla do teclado
    """
    pyautogui.press(tecla)


def rolar(quantidade):
    """
    Rola a página para cima (positivo) ou para baixo (negativo)
    """
    pyautogui.scroll(quantidade)