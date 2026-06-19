"""
Configurações da aplicação.

Centraliza tudo que pode precisar ser ajustado no futuro: endereços da API,
credenciais, nomes de coluna esperados e caminhos de arquivo.
"""

import os
import sys

# =========================
# API
# =========================
LOGIN_URL = "http://10.0.0.10:5050/auth/login"
CANCELAR_URL = "http://10.0.0.10:5050/vrls/cancelar"

# Credencial usada para validar o ACESSO AO APP. Cada pessoa loga com o
# próprio usuário/senha do SB nesta tela. Não é usada para cancelar vales.
# Confirmado: o /auth/login espera o campo "email" (mesmo quando a pessoa
# digita o "usuário", esse valor é enviado no campo email).
CAMPO_LOGIN_API = "email"

# Credencial usada nas CHAMADAS DE CANCELAMENTO. Fixa, pois é a única conta
# com a role necessária para cancelar VRLs. O usuário final nunca vê isso.
EMAIL = "moacir.junior@cadmus.com.br"
PASSWORD = "123456"

# =========================
# EXCEL
# =========================
COLUNA_VRL = "codigoVrl"

# =========================
# COMPORTAMENTO
# =========================
INTERVALO_ENTRE_CHAMADAS = 1  # segundos entre cada cancelamento

# =========================
# CAMINHOS
# =========================
# Usa o diretório do executável/script principal (sys.argv[0]), e não deste
# arquivo, para que funcione corretamente tanto rodando via "python main.py"
# quanto empacotado em um .exe (PyInstaller).
BASE_DIR = os.path.dirname(os.path.abspath(sys.argv[0]))

ARQUIVO_ERROS = os.path.join(BASE_DIR, "erros.txt")
CAMINHO_LOGO = os.path.join(BASE_DIR, "imgs", "logomulti.png")