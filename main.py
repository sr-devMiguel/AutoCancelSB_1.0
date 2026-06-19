"""
Ponto de entrada da aplicação Cancelamento de Vales.

Rode este arquivo para abrir a interface gráfica:
    python main.py

Fluxo:
1. Abre a tela de login, pedindo usuário/senha do SB.
2. Valida contra o /auth/login do SB (auth_login_usuario.py).
3. Se válido, troca o conteúdo da janela para a tela principal de
   cancelamento (gui/app.py), que por sua vez usa a credencial fixa do
   Moacir (config.py) só na hora de chamar a API de cancelamento.
"""

import os
import sys

# Garante que a pasta raiz do projeto (onde este arquivo está) esteja no
# caminho de busca de módulos do Python, independente de como o script for
# executado (terminal, botão Run do VS Code, duplo clique, etc.). Sem isso,
# os imports feitos dentro de gui/ (como "import config" ou
# "import auth_login_usuario") podem falhar com ModuleNotFoundError em
# alguns ambientes.
PASTA_RAIZ = os.path.dirname(os.path.abspath(__file__))
if PASTA_RAIZ not in sys.path:
    sys.path.insert(0, PASTA_RAIZ)

import tkinter as tk

from gui.tela_login import TelaLogin
from gui.app import CancelaValeApp


def main():
    root = tk.Tk()
    try:
        # Em alguns Windows, melhora a nitidez da fonte
        root.call("tk", "scaling", 1.2)
    except Exception:
        pass

    def abrir_tela_principal():
        # Remove os widgets da tela de login e restaura o tamanho da janela
        # antes de montar a tela principal na mesma janela.
        for widget in root.winfo_children():
            widget.destroy()
        root.unbind("<Return>")
        CancelaValeApp(root)

    TelaLogin(root, on_sucesso=abrir_tela_principal)
    root.mainloop()


if __name__ == "__main__":
    main()