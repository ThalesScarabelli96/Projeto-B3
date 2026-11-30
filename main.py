from src.api_client import B3ApiClient
from src.analyzer import AnalisadorFundamentalista
from src.dashboard import DashboardB3

def main():
    client = B3ApiClient()
    analisador = AnalisadorFundamentalista(api_client=client)

    tickers_b3 = ["PETR4", "VALE3", "ITUB4", "BBAS3", "WEGE3", "TAEE11"]
    print("Coletando dados da B3 via Yahoo Finance...")
    analisador.carregar_carteira(tickers_b3)

    df_resultados = analisador.gerar_tabela()
    print("\n--- Tabela Fundamentalista ---")
    print(df_resultados.to_string(index=False))
    print("\nPara ver os gráficos interativos, execute o projeto em um ambiente interativo (como Jupyter Notebook ou Colab).")

if __name__ == '__main__':
    main()
