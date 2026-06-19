"""
Comunicação com a API de cancelamento de vales (VRLs).

Este módulo não sabe nada sobre interface gráfica ou Excel — só fala HTTP.
"""

import requests

import config


def autenticar() -> str:
    """Faz login na API e retorna o token Bearer.

    Lança ConnectionError em caso de falha de autenticação.
    """
    headers = {"accept": "*/*", "Content-Type": "application/json"}
    payload = {"email": config.EMAIL, "password": config.PASSWORD}

    resp = requests.post(config.LOGIN_URL, json=payload, headers=headers, timeout=15)

    if resp.status_code != 200:
        raise ConnectionError(f"Erro ao autenticar na API (status {resp.status_code}).")

    token = resp.json().get("data", {}).get("token")
    if not token:
        raise ConnectionError("Token não encontrado no retorno do login.")

    return token


def cancelar_vrl(token: str, codigo: int) -> tuple[bool, str]:
    """Cancela um único VRL. Retorna (sucesso, mensagem)."""
    headers = {
        "accept": "*/*",
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json",
    }
    try:
        resp = requests.put(
            config.CANCELAR_URL, json={"codigoVrl": codigo}, headers=headers, timeout=15
        )
    except requests.RequestException as e:
        return False, f"[FALHA NA CONEXÃO] VRL {codigo}: {e}"

    if resp.status_code == 200:
        return True, f"[OK] VRL {codigo} cancelado"
    elif resp.status_code == 400:
        return False, f"[ERRO 400] VRL {codigo}"
    else:
        return False, f"[ERRO {resp.status_code}] VRL {codigo}"