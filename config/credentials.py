"""
Credenciais de acesso ao sistema.

⚠️ Este arquivo não deve ser versionado em produção.
No futuro, substituir por .env.
"""
import os
from dotenv import load_dotenv

load_dotenv()

USUARIO = os.getenv("USUARIO")
SENHA = os.getenv("SENHA")
