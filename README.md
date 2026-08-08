# Terminal Finance Analytics

Projeto em Python desenvolvido para consultar cotacoes de acoes e criptomoedas em tempo real diretamente pelo terminal, sem a necessidade de abrir navegadores.

O objetivo do projeto foi praticar consumo de APIs, manipulacao de dados temporais com Pandas e construcao de interfaces em linha de comando (CLI).

## Funcionalidades

- Busca de dados em tempo real via Yahoo Finance (B3, mercado americano e criptomoedas).
- Exibicao de grafico de linha dinamico dentro do proprio terminal.
- Calculo de indicadores como Variacao Diaria, Media Movel (7d), Minima e Maxima.
- Interface em loop continuo para consultar multiplos ativos sem reiniciar o script.

## Tecnologias Utilizadas

- Python 3.12
- yfinance
- pandas
- plotext
- rich

## Como Executar o Projeto

1. Clone o repositorio:
```bash
git clone [https://github.com/rafaeldteixeira24/terminal-finance-analytics.git](https://github.com/rafaeldteixeira24/terminal-finance-analytics.git)
cd terminal-finance-analytics

Crie e ative o ambiente virtual:
Windows (PowerShell):
PowerShell
python -m venv venv
.\venv\Scripts\activate

Linux/macOS:
Bash
python3 -m venv venv
source venv/bin/activate

Instale as dependencias:
Bash
pip install -r requirements.txt
Execute a aplicacao:

Bash
python dashboard.py

Licenca Este projeto foi desenvolvido para fins educacionais e de portfolio.
