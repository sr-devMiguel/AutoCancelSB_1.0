"""
Tela de login exibida antes da tela principal do app.

Cada pessoa entra com o próprio usuário e senha do SB. A validação é feita
contra o /auth/login do próprio sistema (módulo auth_login_usuario) — ou
seja, o app confia inteiramente na autenticação que o SB já faz, sem manter
uma lista própria de quem pode ou não usar o app.

Esta tela NÃO usa nem guarda a credencial fixa do Moacir — essa continua
isolada em config.py / api_client.py, usada só na hora de cancelar.
"""

import os
import sys
import threading

import tkinter as tk
from tkinter import ttk

# Garante que a pasta raiz do projeto esteja no sys.path mesmo que este
# módulo seja importado de um jeito que não passe pelo ajuste feito em
# main.py (ex.: execução isolada, testes, etc.).
_PASTA_RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if _PASTA_RAIZ not in sys.path:
    sys.path.insert(0, _PASTA_RAIZ)

import auth_login_usuario


class TelaLogin:
    """Janela de login. Chama on_sucesso() quando a autenticação é validada."""

    def __init__(self, root: tk.Tk, on_sucesso):
        self.root = root
        self.on_sucesso = on_sucesso
        self.validando = False

        self.root.title("Login - Cancelamento de Vales")
        self.root.geometry("420x320")
        self.root.minsize(380, 280)
        self.root.resizable(True, True)

        self._montar_interface()

        # Permite logar apertando Enter em qualquer campo
        self.root.bind("<Return>", lambda event: self._tentar_login())

    def _montar_interface(self):
        pad = {"padx": 16, "pady": 6}

        titulo = ttk.Label(
            self.root,
            text="Cancelamento de Vales",
            font=("Segoe UI", 14, "bold"),
            foreground="#4801C1",
        )
        titulo.pack(anchor="center", pady=(20, 0))

        subtitulo = ttk.Label(
            self.root,
            text="Entre com seu e-mail e senha do SB",
            font=("Segoe UI", 9),
            foreground="#555555",
        )
        subtitulo.pack(anchor="center", pady=(0, 16))

        frame_form = ttk.Frame(self.root)
        frame_form.pack(fill="x", **pad)

        ttk.Label(frame_form, text="E-mail:").grid(row=0, column=0, sticky="w", pady=4)
        self.entry_usuario = ttk.Entry(frame_form)
        self.entry_usuario.grid(row=0, column=1, sticky="ew", pady=4)
        self.entry_usuario.focus_set()

        ttk.Label(frame_form, text="Senha:").grid(row=1, column=0, sticky="w", pady=4)
        self.entry_senha = ttk.Entry(frame_form, show="•")
        self.entry_senha.grid(row=1, column=1, sticky="ew", pady=4)

        frame_form.columnconfigure(1, weight=1)

        self.label_status = ttk.Label(
            self.root, text="", foreground="#c1121f", wraplength=380, justify="center"
        )
        self.label_status.pack(pady=(4, 0), padx=12, fill="x")

        self.btn_entrar = ttk.Button(self.root, text="Entrar", command=self._tentar_login)
        self.btn_entrar.pack(pady=14)

    def _definir_carregando(self, carregando: bool):
        estado = "disabled" if carregando else "normal"
        self.btn_entrar.config(state=estado, text="Validando..." if carregando else "Entrar")
        self.entry_usuario.config(state=estado)
        self.entry_senha.config(state=estado)

    def _tentar_login(self):
        if self.validando:
            return

        usuario = self.entry_usuario.get()
        senha = self.entry_senha.get()

        self.label_status.config(text="")
        self.validando = True
        self._definir_carregando(True)

        thread = threading.Thread(target=self._validar_em_background, args=(usuario, senha), daemon=True)
        thread.start()

    def _validar_em_background(self, usuario: str, senha: str):
        sucesso, mensagem = auth_login_usuario.validar_login_usuario(usuario, senha)
        self.root.after(0, self._tratar_resultado, sucesso, mensagem)

    def _tratar_resultado(self, sucesso: bool, mensagem: str):
        self.validando = False
        self._definir_carregando(False)

        if sucesso:
            self.on_sucesso()
        else:
            self.label_status.config(text=mensagem)
            self.entry_senha.delete(0, "end")
            self.entry_senha.focus_set()