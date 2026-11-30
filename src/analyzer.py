import pandas as pd
from src.api_client import B3ApiClient

class AnalisadorFundamentalista:
    def __init__(self, api_client: B3ApiClient):
        self.api_client = api_client
        self.ativos = []

    def carregar_carteira(self, tickers: list):
        self.ativos = []
        for ticker in tickers:
            try:
                ativo = self.api_client.buscar_ativo(ticker)
                self.ativos.append(ativo)
            except Exception as e:
                print(f"Erro ao carregar {ticker}: {e}")

    def gerar_tabela(self) -> pd.DataFrame:
        return pd.DataFrame([ativo.to_dict() for ativo in self.ativos])
