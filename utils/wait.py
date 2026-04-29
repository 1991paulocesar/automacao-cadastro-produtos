"""
Funções utilitárias para controle de tempo e espera.
"""
import time


def esperar(segundos):
    """
    Pausa simples
    """
    time.sleep(segundos)


def esperar_curto():
    time.sleep(0.3)


def esperar_medio():
    time.sleep(1)


def esperar_longo():
    time.sleep(3)
