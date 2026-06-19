"""
Validação do login do usuário que está abrindo o app, contra o próprio
banco de usuários do SB.

Importante: este módulo NÃO tem relação com a credencial usada para
cancelar vales (essa continua fixa em config.py, na conta do Moacir,
que é a única com a role de cancelamento). Aqui usamos o mesmo endpoint
de login do SB só para CONFIRMAR que a pessoa tem uma conta válida no
sistema antes de liberar o uso do app — é uma "porta de entrada", não
uma troca de quem executa o cancelamento.

O campo esperado pelo /auth/login para usuário/senha é "login" (não
"email" como na credencial do Moacir) — confirmado com o time.

MODO DEBUG: defina DEBUG = True abaixo para exibir, na mensagem de erro,
o status code e o corpo bruto da resposta da API. Use isso temporariamente
para descobrir o motivo real de uma rejeição antes de reverter para False.
"""

import requests

import config

DEBUG = False  # mantenha False; ligue temporariamente só se precisar investigar outro erro


def validar_login_usuario(usuario: str, senha: str) -> tuple[bool, str]:
    """Tenta autenticar no SB com usuário/senha informados na tela de login.

    Retorna (sucesso, mensagem). Não retorna nem usa o token: o objetivo
    aqui é só confirmar que a credencial é válida no SB.
    """
    if not usuario or not usuario.strip():
        return False, "Informe o usuário."
    if not senha:
        return False, "Informe a senha."

    headers = {"accept": "*/*", "Content-Type": "application/json"}
    payload = {config.CAMPO_LOGIN_API: usuario.strip(), "password": senha}

    try:
        resp = requests.post(config.LOGIN_URL, json=payload, headers=headers, timeout=15)
    except requests.RequestException as e:
        return False, f"Não foi possível conectar ao servidor: {e}"

    if resp.status_code == 200:
        return True, "Login validado com sucesso."

    if DEBUG:
        corpo = resp.text[:500]  # limita o tamanho pra não poluir a tela
        return False, f"[DEBUG] status={resp.status_code} | corpo={corpo}"

    if resp.status_code in (400, 401, 403):
        return False, "Usuário ou senha inválidos."
    else:
        return False, f"Erro inesperado ao validar login (status {resp.status_code})."