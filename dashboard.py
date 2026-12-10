
from pathlib import Path

import duckdb
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Observatório Climático de Campinas",
    page_icon="🌤️",
    layout="wide"
)

st.title("🌤️ Observatório Climático de Campinas")
st.write("Análise histórica de 1º a 30 de setembro de 2026")

arquivo = Path(__file__).parent / "dados" / "clima_corrigido.duckdb"

if not arquivo.exists():
    st.error("Banco de dados não encontrado.")
    st.stop()

conexao = duckdb.connect(str(arquivo), read_only=True)

# Localiza a tabela com os dados climáticos
tabelas = conexao.execute("SHOW TABLES").fetchall()
if not tabelas:
    st.error("Nenhuma tabela encontrada no banco.")
    st.stop()

nome_tabela = tabelas[0][0]
dados = conexao.execute(
    f'SELECT * FROM "{nome_tabela}"'
).df()
conexao.close()

st.subheader("📊 Indicadores climáticos")

col1, col2, col3 = st.columns(3)

col1.metric("Média das máximas", "25,05 °C")
col2.metric("Média das mínimas", "15,68 °C")
col3.metric("Chuva acumulada", "202,0 mm")

st.subheader("🌡️ Temperaturas")
grafico_temp = Path(__file__).parent / "grafico_temperaturas.png"
if grafico_temp.exists():
    st.image(str(grafico_temp), use_container_width=True)

st.subheader("🌧️ Precipitação")
grafico_chuva = Path(__file__).parent / "grafico_chuvas.png"
if grafico_chuva.exists():
    st.image(str(grafico_chuva), use_container_width=True)

st.subheader("📋 Dados disponíveis")
st.dataframe(dados, use_container_width=True)

st.caption(
    "Fonte: Open-Meteo Historical Weather API. "
    "Dados históricos de modelo meteorológico, "
    "não equivalentes a medições diretas de estação local."
)

