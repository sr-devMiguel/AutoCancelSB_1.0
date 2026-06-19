"""
Interface gráfica (Tkinter) do Cancelamento de Vales.

Esta classe só cuida de tela: monta os widgets, reage a cliques e exibe
resultados. Toda a lógica de negócio (ler Excel/texto, falar com a API)
fica em módulos separados (leitor_codigos e api_client), importados aqui.
"""

import os
import sys
import time
import threading
import datetime

import tkinter as tk
from tkinter import ttk, filedialog, messagebox

# Garante que a pasta raiz do projeto esteja no sys.path mesmo que este
# módulo seja importado de um jeito que não passe pelo ajuste feito em
# main.py (ex.: execução isolada, testes, etc.).
_PASTA_RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if _PASTA_RAIZ not in sys.path:
    sys.path.insert(0, _PASTA_RAIZ)

import config
import api_client
import leitor_codigos


class CancelaValeApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Cancelamento de Vales (SB)")
        self.root.geometry("640x600")
        self.root.minsize(560, 520)

        self._carregar_logo()

        self.caminho_excel: str | None = None
        self.processando = False

        self._montar_interface()

    # ---------- inicialização ----------

    def _carregar_logo(self):
        if os.path.exists(config.CAMINHO_LOGO):
            self.logo = tk.PhotoImage(file=config.CAMINHO_LOGO)
            self.root.iconphoto(False, self.logo)
        else:
            print(f"Aviso: Logo não encontrada no caminho: {config.CAMINHO_LOGO}")

    # ---------- montagem da UI ----------

    def _montar_interface(self):
        pad = {"padx": 12, "pady": 6}

        titulo = ttk.Label(
            self.root,
            text="Cancelamento de Vales",
            font=("Segoe UI", 16, "bold"),
            foreground="#4801C1",
        )
        titulo.pack(anchor="w", **pad)

        subtitulo = ttk.Label(
            self.root,
            text="Importe um arquivo Excel com a coluna 'codigoVrl' ou digite os códigos manualmente.",
            font=("Segoe UI", 9),
            foreground="#000000",
        )
        subtitulo.pack(anchor="w", padx=12)

        # --- Bloco: importar Excel ---
        frame_excel = ttk.LabelFrame(self.root, text="📃 Importar Excel")
        frame_excel.pack(fill="x", **pad)

        linha_excel = ttk.Frame(frame_excel)
        linha_excel.pack(fill="x", padx=8, pady=8)

        self.btn_selecionar = ttk.Button(
            linha_excel, text="Selecionar arquivo Excel...", command=self._selecionar_excel
        )
        self.btn_selecionar.pack(side="left")

        self.btn_remover_excel = ttk.Button(
            linha_excel, text="❌", width=3, command=self._remover_excel, state="disabled"
        )
        self.btn_remover_excel.pack(side="left", padx=(5, 0))

        self.label_arquivo = ttk.Label(linha_excel, text="Nenhum arquivo selecionado", foreground="#777777")
        self.label_arquivo.pack(side="left", padx=10)

        # --- Bloco: digitar códigos ---
        frame_manual = ttk.LabelFrame(self.root, text="⌨️ Digitar códigos manualmente")
        frame_manual.pack(fill="both", expand=False, **pad)

        ttk.Label(
            frame_manual,
            text="Separe os códigos por vírgula, espaço ou uma linha por código:",
            foreground="#000000",
        ).pack(anchor="w", padx=8, pady=(8, 0))

        self.texto_codigos = tk.Text(frame_manual, height=5)
        self.texto_codigos.pack(fill="both", expand=True, padx=8, pady=8)

        # --- Botão de ação ---
        self.btn_cancelar = ttk.Button(
            self.root, text="Cancelar Vales", command=self._iniciar_cancelamento
        )
        self.btn_cancelar.pack(pady=(4, 10))

        # --- Progresso ---
        frame_progresso = ttk.Frame(self.root)
        frame_progresso.pack(fill="x", **pad)

        self.progress = ttk.Progressbar(frame_progresso, mode="determinate")
        self.progress.pack(fill="x", side="left", expand=True)

        self.label_progresso = ttk.Label(frame_progresso, text="0 / 0")
        self.label_progresso.pack(side="left", padx=8)

        # --- Log na tela ---
        frame_log = ttk.LabelFrame(self.root, text="Resultado")
        frame_log.pack(fill="both", expand=True, **pad)

        self.texto_log = tk.Text(frame_log, state="disabled", wrap="word")
        scroll = ttk.Scrollbar(frame_log, command=self.texto_log.yview)
        self.texto_log.configure(yscrollcommand=scroll.set)
        self.texto_log.pack(side="left", fill="both", expand=True, padx=(8, 0), pady=8)
        scroll.pack(side="right", fill="y", pady=8, padx=(0, 8))

        # tags de cor para o log
        self.texto_log.tag_configure("ok", foreground="#1a7f37")
        self.texto_log.tag_configure("erro", foreground="#c1121f")
        self.texto_log.tag_configure("info", foreground="#555555")

    # ---------- ações da UI ----------

    def _selecionar_excel(self):
        caminho = filedialog.askopenfilename(
            title="Selecione o arquivo Excel com os vales",
            filetypes=[("Arquivos Excel", "*.xlsx *.xls")],
        )
        if caminho:
            self.caminho_excel = caminho
            self.label_arquivo.config(text=os.path.basename(caminho), foreground="#1a7f37")
            self.btn_remover_excel.config(state="normal")
            # Limpa o texto manual para deixar claro qual fonte será usada
            self.texto_codigos.delete("1.0", "end")

    def _remover_excel(self):
        self.caminho_excel = None
        self.label_arquivo.config(text="Nenhum arquivo selecionado", foreground="#777777")
        self.btn_remover_excel.config(state="disabled")

    def _log(self, mensagem: str, tag: str = "info"):
        self.texto_log.configure(state="normal")
        self.texto_log.insert("end", mensagem + "\n", tag)
        self.texto_log.see("end")
        self.texto_log.configure(state="disabled")

    def _definir_progresso(self, atual: int, total: int):
        self.progress["maximum"] = total
        self.progress["value"] = atual
        self.label_progresso.config(text=f"{atual} / {total}")

    def _travar_interface(self, travar: bool):
        estado = "disabled" if travar else "normal"
        self.btn_cancelar.config(state=estado)
        self.btn_selecionar.config(state=estado)
        self.texto_codigos.config(state=estado)

        if travar:
            self.btn_remover_excel.config(state="disabled")
        elif self.caminho_excel:
            self.btn_remover_excel.config(state="normal")

    def _iniciar_cancelamento(self):
        if self.processando:
            return

        texto_digitado = self.texto_codigos.get("1.0", "end").strip()

        try:
            if self.caminho_excel:
                codigos = leitor_codigos.carregar_codigos_do_excel(self.caminho_excel)
                origem = f"Excel ({os.path.basename(self.caminho_excel)})"
            elif texto_digitado:
                codigos = leitor_codigos.carregar_codigos_do_texto(texto_digitado)
                origem = "códigos digitados manualmente"
            else:
                messagebox.showwarning(
                    "Nenhuma entrada",
                    "Selecione um arquivo Excel ou digite ao menos um código de vale.",
                )
                return
        except ValueError as e:
            messagebox.showerror("Erro ao carregar códigos", str(e))
            return

        confirmar = messagebox.askyesno(
            "Confirmar cancelamento",
            f"Tem certeza que deseja cancelar {len(codigos)} vale(s)?\nFonte: {origem}",
        )
        if not confirmar:
            return

        self.texto_log.configure(state="normal")
        self.texto_log.delete("1.0", "end")
        self.texto_log.configure(state="disabled")

        with open(config.ARQUIVO_ERROS, "w", encoding="utf-8") as f:
            f.write(f"--- LOG DE ERROS DE CANCELAMENTO ({datetime.datetime.now():%d/%m/%Y %H:%M}) ---\n")

        self.processando = True
        self._travar_interface(True)
        self._definir_progresso(0, len(codigos))

        thread = threading.Thread(target=self._executar_cancelamento, args=(codigos,), daemon=True)
        thread.start()

    # ---------- trabalho pesado (roda em thread separada) ----------

    def _executar_cancelamento(self, codigos: list[int]):
        try:
            self.root.after(0, self._log, "Autenticando na API...", "info")
            token = api_client.autenticar()
            self.root.after(0, self._log, "Autenticado com sucesso.\n", "info")
        except Exception as e:
            self.root.after(0, self._log, f"Falha na autenticação: {e}", "erro")
            self.root.after(0, self._finalizar, 0, 0)
            return

        total = len(codigos)
        sucesso = 0
        erro = 0

        for i, codigo in enumerate(codigos, start=1):
            ok, mensagem = api_client.cancelar_vrl(token, codigo)

            tag = "ok" if ok else "erro"
            self.root.after(0, self._log, mensagem, tag)
            self.root.after(0, self._definir_progresso, i, total)

            if ok:
                sucesso += 1
            else:
                erro += 1
                with open(config.ARQUIVO_ERROS, "a", encoding="utf-8") as f:
                    f.write(mensagem + "\n")

            if i < total:
                time.sleep(config.INTERVALO_ENTRE_CHAMADAS)

        self.root.after(0, self._finalizar, sucesso, erro)

    def _finalizar(self, sucesso: int, erro: int):
        self.processando = False
        self._travar_interface(False)

        resumo = f"\nConcluído: {sucesso} cancelado(s), {erro} com erro."
        self._log(resumo, "info")

        if erro:
            messagebox.showwarning(
                "Processamento concluído",
                f"{sucesso} vale(s) cancelado(s) com sucesso.\n"
                f"{erro} vale(s) com erro (detalhes em '{os.path.basename(config.ARQUIVO_ERROS)}' e na tela).",
            )
        else:
            messagebox.showinfo(
                "Processamento concluído",
                f"Todos os {sucesso} vale(s) foram cancelados com sucesso!",
            )