"""
Ponto de entrada da automacao de cadastro de produtos.

Fluxo geral:
1. Configurar ambiente (PAUSE e FAILSAFE)
2. Abrir navegador com o sistema ProductManager
3. Carregar base de produtos do CSV
4. Executar cadastro automatico de todos os produtos
"""

# =====================================================
# IMPORTACAO DO CODIGO PRINCIPAL

from codigo import main

if __name__ == "__main__":
    main()