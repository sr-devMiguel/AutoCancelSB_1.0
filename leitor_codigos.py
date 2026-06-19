"""
Leitura dos códigos de VRL a partir das duas fontes possíveis:
arquivo Excel ou texto digitado manualmente.

Este módulo não sabe nada sobre interface gráfica ou sobre a API.
"""

import pandas as pd

import config


def carregar_codigos_do_excel(caminho_excel: str) -> list[int]:
    """Lê um arquivo Excel e retorna a lista de códigos de VRL encontrados."""
    df = pd.read_excel(caminho_excel)

    if config.COLUNA_VRL not in df.columns:
        raise ValueError(
            f"Coluna '{config.COLUNA_VRL}' não encontrada no Excel. "
            f"Colunas disponíveis: {', '.join(df.columns.astype(str))}"
        )

    codigos = df[config.COLUNA_VRL].dropna().astype(int).tolist()

    if not codigos:
        raise ValueError("Nenhum código de VRL encontrado no Excel.")

    return codigos


def carregar_codigos_do_texto(texto: str) -> list[int]:
    """Converte um texto digitado/colado pelo usuário em lista de códigos.

    Aceita códigos separados por vírgula, ponto e vírgula, espaço ou quebra de linha.
    """
    if not texto or not texto.strip():
        raise ValueError("Nenhum código foi digitado.")

    texto_normalizado = texto.replace(";", ",").replace("\n", ",").replace(" ", ",")
    partes = [p.strip() for p in texto_normalizado.split(",") if p.strip()]

    codigos = []
    invalidos = []
    for parte in partes:
        try:
            codigos.append(int(parte))
        except ValueError:
            invalidos.append(parte)

    if invalidos:
        raise ValueError(
            f"Os seguintes valores não são códigos numéricos válidos: {', '.join(invalidos)}"
        )

    if not codigos:
        raise ValueError("Nenhum código válido foi encontrado no texto digitado.")

    return codigos