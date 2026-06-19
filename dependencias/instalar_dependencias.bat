@echo off
chcp 65001 >nul
title Cancelamento de Vales - Instalador de Dependencias

echo ============================================
echo  Cancelamento de Vales - Instalador
echo ============================================
echo.
echo Este script vai instalar as bibliotecas Python
echo necessarias para rodar o aplicativo:
echo   - pandas
echo   - openpyxl
echo   - requests
echo.

REM Verifica se o Python esta disponivel no PATH
where python >nul 2>nul
if errorlevel 1 (
    echo [ERRO] Python nao foi encontrado no PATH desta maquina.
    echo.
    echo Instale o Python em https://www.python.org/downloads/
    echo e marque a opcao "Add Python to PATH" durante a instalacao.
    echo.
    pause
    exit /b 1
)

echo Python encontrado:
python --version
echo.

echo Instalando dependencias, aguarde...
echo (isso pode levar alguns minutos na primeira vez)
echo.

REM Atualiza o pip primeiro. Se isso falhar, nao impede a instalacao das
REM bibliotecas abaixo, por isso o errorlevel dele nao e verificado aqui.
python -m pip install --upgrade pip >nul 2>nul

python -m pip install pandas openpyxl requests

if errorlevel 1 (
    echo.
    echo [ERRO] Algo deu errado durante a instalacao.
    echo Copie a mensagem de erro acima e envie para o suporte.
    echo.
    pause
    exit /b 1
)

echo.
echo ============================================
echo  Instalacao concluida com sucesso!
echo ============================================
echo.
echo Voce ja pode fechar esta janela e abrir o
echo aplicativo normalmente (main.py).
echo.
pause