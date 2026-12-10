# Planejamento do Dashboard — Observatório Climático de Campinas

## 1. Objetivo
Planejar um painel interativo para apresentar dados históricos de temperatura e precipitação de Campinas (SP), referentes ao período de 01/09/2026 a 30/09/2026.

O público-alvo são moradores de Campinas interessados em compreender as condições meteorológicas do período.

## 2. Tecnologia prevista
O dashboard será desenvolvido futuramente em Python, utilizando Streamlit para a interface, Pandas para o tratamento e a apresentação dos dados e DuckDB para as consultas.

A implementação do dashboard não faz parte desta etapa.

## 3. Indicadores principais
O painel apresentará três indicadores:
- Temperatura máxima média: 25,05 °C.
- Temperatura mínima média: 15,68 °C.
- Precipitação acumulada: 202,0 mm.

Os valores correspondem aos 30 registros diários analisados.

## 4. Gráficos previstos
- Gráfico de linhas com as temperaturas mínimas e máximas diárias.
- Gráfico de barras com a precipitação diária em milímetros.

Os gráficos já gerados no projeto estão disponíveis em:
- grafico_temperaturas.png
- grafico_chuvas.png

## 5. Tabela consultável
Será prevista uma tabela com os seguintes campos:
- Data.
- Localidade.
- Temperatura mínima (°C).
- Temperatura máxima (°C).
- Precipitação (mm).
- Amplitude térmica diária (°C).

Poderão ser incluídos filtros por data e opções de ordenação.

## 6. Organização visual prevista
O painel terá:
1. Título e apresentação do observatório.
2. Três cartões com os indicadores principais.
3. Gráfico de temperaturas.
4. Gráfico de precipitação.
5. Tabela de dados diários.
6. Informações sobre fonte, metodologia e limitações.

## 7. Fonte e limitações
Os dados foram obtidos por meio da API histórica Open-Meteo, para Campinas (SP), no período de setembro de 2026.

A fonte pode utilizar dados modelados e de reanálise, que não correspondem necessariamente às medições de uma estação meteorológica local.

Os resultados são históricos, não representam previsões meteorológicas e não permitem concluir tendências climáticas de longo prazo.

## 8. Documentação e qualidade
O repositório contém:
- README.md com a apresentação do projeto e resultados.
- consultas.sql com as consultas utilizadas.
- docs/RELATORIO_QUALIDADE.md com as verificações realizadas.
- verificacoes_qualidade.py com os nove testes de qualidade.
- docs/escopo-1/AE2-2/ com a documentação acadêmica.

Os nove testes de qualidade foram executados e aprovados.

## 9. Próxima etapa
Em uma etapa futura, implementar o dashboard em Streamlit, conectar as consultas ao banco DuckDB, apresentar os indicadores e gráficos e testar a navegação e os filtros.

**Situação atual:** planejamento documentado; dashboard ainda não implementado.
