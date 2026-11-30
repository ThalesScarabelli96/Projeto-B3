class AtivoB3:
    def __init__(self, ticker: str, nome: str, preco: float, pl: float, dy: float, roe: float):
        self.ticker = ticker.upper()
        self.nome = nome
        self.preco = preco or 0.0
        self.pl = pl or 0.0          # Preço / Lucro
        self.dy = dy or 0.0          # Dividend Yield (%)
        self.roe = roe or 0.0        # Return on Equity (%)

    def calcular_dividendos_estimados(self, valor_investido: float) -> float:
        """Estima o retorno anual em dividendos com base no DY atual."""
        return valor_investido * (self.dy / 100)

    def to_dict(self) -> dict:
        return {
            "Ticker": self.ticker,
            "Empresa": self.nome,
            "Preço (R$)": round(self.preco, 2),
            "P/L": round(self.pl, 2),
            "Dividend Yield (%)": round(self.dy, 2),
            "ROE (%)": round(self.roe, 2)
        }
