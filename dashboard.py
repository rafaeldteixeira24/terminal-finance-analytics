import os
import sys
import yfinance as yf
import plotext as plt
from rich.console import Console
from rich.table import Table
from rich.panel import Panel

console = Console()


def buscar_dados(ticker_symbol: str, periodo: str = "1mo"):
    """Busca dados historicos e atuais usando yfinance."""
    ticker = yf.Ticker(ticker_symbol)
    df = ticker.history(period=periodo)
    return df


def desenhar_grafico(df, ticker_symbol: str):
    """Gera o grafico de linha no terminal."""
    plt.clear_data()
    plt.theme('dark')
    
    precos = df['Close'].tolist()
    
    plt.plot(precos, marker="braille", color="cyan")
    plt.title(f"Historico de Precos (1 Mes) - {ticker_symbol.upper()}")
    plt.xlabel("Dias")
    plt.ylabel("Preco")
    plt.plotsize(60, 12)
    return plt.build()


def criar_tabela_resumo(df, ticker_symbol: str) -> Table:
    """Cria a tabela com os indicadores do ativo."""
    preco_atual = df['Close'].iloc[-1]
    preco_anterior = df['Close'].iloc[-2]
    variacao = ((preco_atual - preco_anterior) / preco_anterior) * 100
    
    maxima = df['High'].max()
    minima = df['Low'].min()
    media_movel = df['Close'].tail(7).mean()

    cor_status = "bold green" if variacao >= 0 else "bold red"
    sinal = "+" if variacao >= 0 else ""

    table = Table(title=f"Analise Tecnica: {ticker_symbol.upper()}", show_lines=True)
    table.add_column("Metrica", style="bold white")
    table.add_column("Valor", justify="right")

    table.add_row("Preco Atual", f"[{cor_status}]{preco_atual:.2f}[/]")
    table.add_row("Variacao do Dia", f"[{cor_status}]{sinal}{variacao:.2f}%[/]")
    table.add_row("Media Movel (7d)", f"{media_movel:.2f}")
    table.add_row("Minima no Periodo", f"{minima:.2f}")
    table.add_row("Maxima no Periodo", f"{maxima:.2f}")

    return table


def limpar_tela():
    """Limpa o terminal."""
    os.system('cls' if os.name == 'nt' else 'clear')


def processar_consulta(ticker_input: str) -> bool:
    """Processa a busca do ativo e mostra os dados."""
    limpar_tela()
    console.print(f"\n[cyan]Buscando dados para '{ticker_input}'...[/cyan]\n")
    
    try:
        df = buscar_dados(ticker_input)
        if df.empty:
            console.print(f"[bold red]Ativo '{ticker_input}' nao encontrado ou sem dados.[/bold red]")
            return False

        tabela = criar_tabela_resumo(df, ticker_input)
        grafico_str = desenhar_grafico(df, ticker_input)

        limpar_tela()
        console.print(Panel(tabela, expand=False))
        print(grafico_str)
        print("\n")
        return True

    except Exception as e:
        console.print(f"[bold red]Erro ao processar ativo:[/bold red] {e}")
        return False


def main():
    """Loop principal do projeto."""
    while True:
        limpar_tela()
        console.print("=========================================================")
        console.print("       TERMINAL CRYPTO & STOCK CLI ANALYTICS             ")
        console.print("=========================================================\n")

        ticker_input = input("Digite o codigo do ativo (ex: BTC-USD, PETR4.SA, AAPL) ou 'S' para sair: ").strip()

        if not ticker_input:
            continue

        if ticker_input.upper() in ['S', 'SAIR', 'EXIT', 'Q']:
            console.print("\nSaindo do programa...\n")
            break

        sucesso = processar_consulta(ticker_input)

        print("-" * 60)
        console.print("Opcoes:")
        console.print(" [1] Pesquisar outro ativo")
        console.print(" [2] Sair")
        
        opcao = input("\nEscolha uma opcao: ").strip()

        if opcao == "2" or opcao.upper() in ['S', 'SAIR', 'Q']:
            console.print("\nSaindo do programa...\n")
            break


if __name__ == "__main__":
    main()