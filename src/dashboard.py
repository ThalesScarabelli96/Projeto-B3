import pandas as pd
import plotly.express as px
import ipywidgets as widgets
from IPython.display import display, clear_output

class DashboardB3:
    def __init__(self, df: pd.DataFrame):
        self.df = df

    def plotar_comparativo(self, metrica: str):
        fig = px.bar(
            self.df.sort_values(by=metrica, ascending=False),
            x="Ticker",
            y=metrica,
            color="Ticker",
            text_auto=".2f",
            title=f"Comparativo Fundamentalista B3 - {metrica}",
            template="plotly_dark"
        )
        fig.update_layout(showlegend=False)
        fig.show()

    def plotar_dispersao_roi_dividendos(self):
        fig = px.scatter(
            self.df,
            x="ROE (%)",
            y="Dividend Yield (%)",
            size="Preço (R$)",
            color="Ticker",
            hover_name="Empresa",
            title="Matriz: Rentabilidade (ROE) vs. Dividend Yield",
            template="plotly_dark"
        )
        fig.show()

    def exibir_painel_interativo(self):
        seletor = widgets.Dropdown(
            options=["Dividend Yield (%)", "ROE (%)", "P/L", "Preço (R$)"],
            value="Dividend Yield (%)",
            description="Indicador:"
        )
        output = widgets.Output()

        def ao_mudar(change):
            with output:
                clear_output(wait=True)
                self.plotar_comparativo(change["new"])

        seletor.observe(ao_mudar, names="value")
        display(seletor, output)

        with output:
            self.plotar_comparativo(seletor.value)
        self.plotar_dispersao_roi_dividendos()
