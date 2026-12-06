import streamlit as st
import pandas as pd
import plotly.express as px
st.set_page_config(page_title="Dashboard de Finanças Pessoais", layout="wide")
st.title("Dashboard de Finanças Pessoais")
#Carregar e preparar os dados
df = pd.read_csv("financas.csv")
df['Data'] = pd.to_datetime(df['Data'])
df['Mes'] = df["Data"].dt.strftime('%Y-%m')

#Barra lateral com filtro de mês
st.sidebar.header("Filtros")
meses_disponiveis = ["Todos"] + sorted(df['Mes'].unique().tolist())
mes_selecionado = st.sidebar.selectbox("Selecione o mês", meses_disponiveis)
if mes_selecionado != "Todos":
    df_filtrado = df[df['Mes'] == mes_selecionado]
else:
    df_filtrado = df

# Indicadores principais (KPIs)
total_entradas = df_filtrado[df_filtrado['Tipo'] == 'Entrada']['Valor'].sum()
total_saidas = df_filtrado[df_filtrado['Tipo'] == 'Saída']['Valor'].sum()
saldo = total_entradas - total_saidas
col1, col2, col3 = st.columns(3)
col1.metric("Total de Entradas", f"R$ {total_entradas:.2f}")
col2.metric("Total de Saídas", f"R$ {total_saidas:.2f}")
col3.metric("Saldo", f"R$ {saldo:.2f}")
st.divider()

# Gráficos interativos
graf1, graf2 = st.columns(2)
with graf1:
    st.subheader("Gastos por Categoria")
    df_saidas = df_filtrado[df_filtrado['Tipo'] == 'Saída']
    fig_pizza = px.pie(df_saidas, values='Valor', names= 'Categoria', hole=0.4)
    st.plotly_chart(fig_pizza, use_container_width=True)
with graf2:
    st.subheader("Entradas vs. Saídas por Mês")
    df_agrupado = df.groupby(['Mes', 'Tipo'])['Valor'].sum().reset_index()
    fig_barras = px.bar(df_agrupado, x='Mes', y='Valor', color='Tipo', barmode='group')
    st.plotly_chart(fig_barras, use_container_width=True)

    # Tabelas de transações
    st.subheader("Histórico de Transações")
    st.dataframe(df_filtrado.drop(columns=['Mes']), use_container_width=True)