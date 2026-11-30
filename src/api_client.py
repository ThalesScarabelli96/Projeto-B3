import yfinance as yf
from src.models import AtivoB3

class B3ApiClient:
    """Cliente para coleta de dados fundamentalistas da B3 sem necessidade de token."""

    def _formatar_ticker(self, ticker: str) -> str:
        ticker_limpo = ticker.strip().upper()
        return ticker_limpo if ticker_limpo.endswith(".SA") else f"{ticker_limpo}.SA"

    def buscar_ativo(self, ticker: str) -> AtivoB3:
        ticker_sa = self._formatar_ticker(ticker)
        ativo_yf = yf.Ticker(ticker_sa)
        info = ativo_yf.info

        if not info or "regularMarketPrice" not in info and "currentPrice" not in info:
            raise ValueError(f"Dados não encontrados para o ticker {ticker_sa}")

        nome = info.get("shortName") or info.get("longName") or ticker.upper()
        preco = info.get("currentPrice") or info.get("regularMarketPrice") or 0.0
        pl = info.get("trailingPE") or 0.0

        dy_raw = info.get("trailingAnnualDividendYield")
        if dy_raw is not None:
            dy = dy_raw * 100
        else:
            dy = info.get("dividendYield") or 0.0

        roe = (info.get("returnOnEquity") or 0.0) * 100

        return AtivoB3(
            ticker=ticker.upper().replace(".SA", ""),
            nome=nome,
            preco=preco,
            pl=pl,
            dy=dy,
            roe=roe
        )
