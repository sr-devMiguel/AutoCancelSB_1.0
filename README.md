# 🚀 Cancelamento de Vales (VRLs)

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Processing-green)
![OpenPyXL](https://img.shields.io/badge/OpenPyXL-Excel-success)
![Requests](https://img.shields.io/badge/Requests-API-orange)
![Status](https://img.shields.io/badge/Status-Production-success)

Aplicação desktop desenvolvida em Python para realizar o **cancelamento em massa de vales no SB (VRLs)** através de uma interface gráfica intuitiva, eliminando a necessidade de utilização de linha de comando.

## 📸 Interface

![1781706788871](image/README/1781706788871.png)

## ✨ Funcionalidades

* ✅ Cancelamento em lote de vales (VRLs)
* ✅ Importação através de arquivo Excel (.xlsx)
* ✅ Entrada manual de códigos
* ✅ Acompanhamento em tempo real do processamento
* ✅ Indicador visual de sucesso e erro
* ✅ Registro automático de falhas
* ✅ Resumo final da operação
* ✅ Interface amigável para usuários não técnicos

## ⚙️ Instalação

### 1. Extraia o projeto

Extraia todos os arquivos para uma pasta de sua preferência.

### 2. Instale as dependências

Abra a Pasta que foi extraida lá terá outra pasta chamada "dependencies dentro da pasta execute:

```bash
dependencies.bat    e   python-3.13.14-amd64.exe
```

## ▶️ Executando o Sistema

Dê duplo clique em:

```text
main.py
```

## 📋 Como Utilizar

### Opção 1 — Importar Excel

1. Clique em **"Selecionar arquivo Excel..."**
2. Escolha o arquivo `.xlsx`
3. Clique em **"Cancelar Vales"**

### Opção 2 — Inserção Manual

Digite ou cole os códigos diretamente na caixa de texto.

Exemplo:

```text
123456
789456
456123
```

ou

```text
123456,789456,456123
```

Após inserir os códigos:

1. Clique em **"Cancelar Vales"**
2. Confirme a operação
3. Aguarde a conclusão do processamento

## 📊 Arquivo Excel

O Excel deve conter obrigatoriamente uma coluna chamada:

```text
codigoVrl
```

Exemplo:

| codigoVrl |
| --------- |
| 123456    |
| 789456    |
| 456123    |

⚠️ O nome da coluna deve ser exatamente:

```text
codigoVrl
```

Respeitando letras maiúsculas e minúsculas.

## 📈 Acompanhamento do Processo

Durante a execução:

🟢 Verde → Cancelamento realizado com sucesso

🔴 Vermelho → Falha no cancelamento

Ao término será exibido um resumo contendo:

* Total processado
* Quantidade de sucessos
* Quantidade de erros

## 📝 Registro de Erros

Todas as falhas são gravadas automaticamente no arquivo:

```text
erros.txt
```

Esse arquivo é criado na mesma pasta do sistema.

## ⏱️ Tempo de Processamento

Para evitar sobrecarga na API, o sistema aguarda:

```text
1 segundo
```

entre cada requisição.

Exemplo:

| Quantidade de Vales | Tempo Médio   |
| ------------------- | -------------- |
| 50                  | ~1 minuto      |
| 100                 | ~2 minutos     |
| 135                 | ~2 a 3 minutos |

## 👨‍💻 Desenvolvido por

Miguel Palhares - TI

Versão atual: 1.2
