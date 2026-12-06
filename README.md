# Dashboard de Finanças Pessoais

Painel interativo desenvolvido em Python com Streamlit, Pandas e Plotly para acompanhamento de receitas, despesas e saldo mensal a partir de dados estruturados em CSV.
![Preview do Dashboard](preview.png)

## Funcionalidades
- **Indicadores Financeiros (KPIs):** Cálculo automático de entradas, saídas e saldo líquido.
- **Filtro Dinâminco:** Filtragem de transações por mês específico ou visão geral consolidada.
- **Visualização INterativa:** Gráfico de rosca com distribuição de gastos por categoria e gráfico de barras comparando entradas vs. saídas ao longo dos meses.
- **Histórico Detalhado:** Tabela interativa com todas as movimentações filtradas.

## Tecnologias Utilizadas
- **Python 3**
- **Pandas** (tratamento e agrupamento de dados)
- **Streamlit** (interface web interativa)
- **Plotly** (gráficos dinâmicos)

## Como Executar
1. Clone este repositório:
    '''bash
    git clone https://github.com/lesampaios/dashboard-financas.git
    ''' 
2. Acesse a pasta do projeto e instale as dependências:
    '''bash
    py -m pip install -r requirements.txt
    '''
3. Execute a aplicação
    '''bash
    py -m streamlit run app.py
    '''