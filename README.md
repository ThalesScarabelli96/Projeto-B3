# 📊 Dashboard Fundamentalista de Ações da B3

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ThalesScarabelli96/Projeto-B3/blob/main/notebooks/Projeto%20API%20B3.ipynb)
![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![Plotly](https://img.shields.io/badge/Plotly-Interativo-3F4F75.svg)

Projeto de análise fundamentalista de ações listadas na **B3** desenvolvido em **Python** com **Programação Orientada a Objetos (POO)** e visualizações interativas no **Google Colab**.

O objetivo é coletar indicadores financeiros em tempo real — **sem necessidade de cadastro ou chave de API** — e comparar ativos sob a ótica de rentabilidade (**ROE**), retorno em proventos (**Dividend Yield**) e valuation (**P/L**).

---

## ✨ Funcionalidades

- **Coleta automatizada sem token:** Busca cotações e indicadores fundamentalistas de ativos da B3 diretamente via `yfinance` (com formatação automática do sufixo `.SA`).
- **Tabela comparativa consolidada:** Agrupa Preço, P/L, Dividend Yield (%) e ROE (%) em um DataFrame estruturado.
- **Dashboard interativo:**
  - Gráfico de barras dinâmico com seletor (`ipywidgets`) para alternar entre os indicadores.
  - Matriz de dispersão comparando **Rentabilidade (ROE) vs. Dividend Yield (DY)** com tamanho proporcional ao preço do ativo.

---

## 🏗️ Arquitetura do Projeto (POO)

O código foi modularizado seguindo o Princípio da Responsabilidade Única:

```text
Projeto-B3/
├── notebooks/
│   └── Projeto API B3.ipynb     # Notebook interativo pronto para o Google Colab
├── src/
│   ├── __init__.py
│   ├── api_client.py            # B3ApiClient: coleta e tratamento de dados via yfinance
│   ├── models.py                # AtivoB3: entidade de domínio e cálculos do ativo
│   ├── analyzer.py              # AnalisadorFundamentalista: gestão da carteira e DataFrame
│   └── dashboard.py             # DashboardB3: gráficos Plotly e controles ipywidgets
├── .gitignore
├── requirements.txt
└── README.md
