
# Observatório Climático de Campinas (SP)

## Projeto Integrador — Ciência de Dados

### 1. Apresentação

Este projeto analisa dados meteorológicos históricos de Campinas (SP), referentes ao período de 01/09/2026 a 30/09/2026.

O estudo utiliza Python, Pandas, DuckDB, SQL e Matplotlib para coletar, organizar, validar, consultar e visualizar dados de temperaturas e precipitação.

O público-alvo são os moradores de Campinas interessados em compreender as condições meteorológicas registradas no município.

### 2. Objetivos

- Coletar dados meteorológicos históricos.
- Preservar os dados originais e os metadados da coleta.
- Organizar e armazenar os registros em um banco DuckDB.
- Verificar a qualidade dos dados.
- Calcular indicadores de temperatura e precipitação.
- Responder às perguntas do estudo por meio de SQL.
- Apresentar os resultados em gráficos.

### 3. Fonte e período dos dados

**Fonte:** Open-Meteo — Historical Weather API.

**Período:** 01/09/2026 a 30/09/2026.

**Localidade:** Campinas, São Paulo, Brasil.

**Coordenadas solicitadas:**
- Latitude: -22.9056
- Longitude: -47.0608

**Fuso horário:** America/Sao_Paulo.

**Variáveis diárias:**
- `temperature_2m_min` — temperatura mínima (°C).
- `temperature_2m_max` — temperatura máxima (°C).
- `precipitation_sum` — precipitação acumulada (mm).

A coleta foi realizada por meio do arquivo `coleta_corrigida.py`, utilizando a API histórica da Open-Meteo.

O parâmetro `models` não foi especificado. Portanto, não é atribuído um modelo meteorológico específico à coleta.

A nova coleta foi realizada em 09/12/2026.

### 4. Tecnologias utilizadas

- **Python:** coleta e processamento.
- **Requests:** comunicação com a API.
- **Pandas:** tratamento e organização dos dados.
- **DuckDB:** armazenamento e consultas.
- **SQL:** análise dos registros.
- **Matplotlib:** criação dos gráficos.
- **GitHub:** versionamento e documentação.

### 5. Metodologia

O projeto foi desenvolvido nas seguintes etapas:

1. Coleta dos dados históricos da Open-Meteo.
2. Preservação da resposta original da API.
3. Registro dos parâmetros e metadados da coleta.
4. Transformação dos dados com Pandas.
5. Verificação da qualidade dos registros.
6. Armazenamento em banco DuckDB.
7. Consultas SQL e cálculo dos indicadores.
8. Criação dos gráficos.
9. Documentação dos resultados e das limitações.

A coleta corrigida preserva cada resposta em uma pasta identificada por timestamp e identificador único, evitando sobrescrever evidências anteriores.

A identificação lógica de cada registro considera a combinação de localidade e data.

### 6. Qualidade dos dados

Foram realizados nove controles de qualidade, incluindo verificações de:

- Quantidade de registros.
- Cobertura do período analisado.
- Unicidade de localidade e data.
- Ausência de valores nulos.
- Coerência entre temperaturas mínimas e máximas.
- Ausência de precipitação negativa.

Os testes realizados para o conjunto analisado foram aprovados.

**Resultado:** 30 registros diários, correspondentes ao período de 01/09/2026 a 30/09/2026.

O relatório detalhado está disponível em:

[Relatório de Qualidade dos Dados](docs/RELATORIO_QUALIDADE.md)

O código das verificações está disponível em `verificacoes_qualidade.py`.

### 7. Indicadores e resultados

Os indicadores calculados a partir do banco corrigido foram:

| Indicador | Resultado |
|---|---:|
| Temperatura máxima média | 25,05 °C |
| Temperatura mínima média | 15,68 °C |
| Precipitação acumulada | 202,0 mm |
| Maior temperatura máxima | 33,2 °C |
| Data da maior temperatura | 29/09/2026 |
| Maior precipitação diária | 33,0 mm |
| Data da maior precipitação | 12/09/2026 |

### 8. Perguntas respondidas

**Qual foi o dia mais quente?**

29/09/2026, com temperatura máxima de 33,2 °C.

**Quais foram os cinco dias mais chuvosos?**

| Data | Precipitação |
|---|---:|
| 12/09/2026 | 33,0 mm |
| 20/09/2026 | 24,1 mm |
| 09/09/2026 | 23,0 mm |
| 01/09/2026 | 19,3 mm |
| 10/09/2026 | 15,9 mm |

**Como variou a amplitude térmica?**

A amplitude térmica corresponde à diferença entre a temperatura máxima e a mínima de cada dia.

As maiores amplitudes identificadas foram:

- 03/09/2026: 14,9 °C.
- 28/09/2026: 14,4 °C.
- 04/09/2026: 13,7 °C.
- 29/09/2026: 13,7 °C.
- 26/09/2026: 13,1 °C.

As consultas utilizadas estão documentadas em `consultas.sql`.

### 9. Visualização dos dados

**Temperaturas diárias — setembro de 2026**

![Gráfico de temperaturas](docs/grafico_temperaturas.png)

**Precipitação diária — setembro de 2026**

![Gráfico de precipitação](docs/grafico_chuvas.png)

Os gráficos foram gerados com os dados do banco corrigido.

### 10. Estrutura do projeto

- `coleta.py` — versão inicial da coleta.
- `coleta_corrigida.py` — coleta histórica com preservação dos dados brutos e metadados.
- `banco.py` — tratamento, validação e carga no DuckDB.
- `verificacoes_qualidade.py` — verificações de qualidade.
- `consultas.sql` — consultas e indicadores.
- `graficos.py` — geração dos gráficos.
- `dados/coletas/` — histórico das coletas preservadas.
- `dados/clima_corrigido.duckdb` — banco corrigido utilizado nas análises.
- `docs/RELATORIO_QUALIDADE.md` — relatório de qualidade e limitações.
- `docs/grafico_temperaturas.png` — gráfico de temperaturas.
- `docs/grafico_chuvas.png` — gráfico de precipitação.
- `docs/escopo-1/AE2-2/` — documentação acadêmica da etapa AE2-2.

### 11. Como executar o projeto

É necessário ter Python instalado no computador.

**1. Baixar o repositório**

Baixe o projeto pelo botão `Code > Download ZIP` do GitHub e extraia os arquivos.

**2. Abrir o terminal**

Abra o terminal na pasta principal do projeto.

**3. Instalar as dependências**

```bash
py -m pip install requests pandas duckdb matplotlib
```

**4. Executar a coleta, caso seja necessária uma nova versão dos dados**

```bash
py coleta_corrigida.py
```

Cada execução cria uma nova pasta de coleta, preservando as anteriores.

**5. Processar os dados**

```bash
py banco.py
```

**6. Verificar a qualidade**

```bash
py verificacoes_qualidade.py
```

**7. Gerar os gráficos**

```bash
py graficos.py
```

Os gráficos serão salvos na pasta `docs`.

**Observação:** os arquivos de banco de dados e os dados de coleta necessários devem estar disponíveis nos caminhos utilizados pelos scripts. Uma nova coleta pode produzir valores diferentes dos resultados documentados, dependendo de atualizações da fonte.

### 12. Limitações do estudo

Os dados da Open-Meteo são provenientes de uma API meteorológica histórica e não devem ser interpretados automaticamente como medições diretas de uma estação meteorológica de Campinas.

Foi identificada uma divergência entre os valores de precipitação da Open-Meteo e informações divulgadas pelo Cepagri.

Como referência, foram citados pelo Cepagri aproximadamente 152 mm de chuva nos primeiros dez dias de setembro de 2026, incluindo 64 mm em 10/09/2026.

Já a coleta da Open-Meteo utilizada neste projeto apresenta 15,9 mm para 10/09/2026 e 202,0 mm acumulados durante o mês.

Esses valores não devem ser tratados como diretamente equivalentes, pois podem existir diferenças de localização, metodologia, resolução espacial e fonte dos dados.

O período de 30 dias também não é suficiente para identificar tendências climáticas de longo prazo.

O estudo tem caráter histórico e educativo, não constituindo previsão meteorológica.

### 13. Relevância para a comunidade

O Observatório Climático de Campinas apresenta informações meteorológicas históricas de maneira acessível.

Os gráficos e indicadores ajudam os moradores a compreender as variações de temperatura e precipitação registradas durante o período estudado.

### 14. Conclusão

O projeto demonstra a aplicação prática de ferramentas de Ciência de Dados na coleta, validação, organização, análise e visualização de informações meteorológicas.

A preservação das evidências de coleta, as verificações de qualidade e a documentação das limitações contribuem para a transparência e a possibilidade de reprodução das análises.

O Observatório Climático de Campinas pode servir como base para estudos posteriores, incluindo a ampliação do período analisado e a comparação entre diferentes fontes meteorológicas.
Dashboard interativo — Streamlit
O projeto possui um dashboard desenvolvido em Python com Streamlit, que apresenta os indicadores climáticos de Campinas referentes a setembro de 2026.O painel inclui:- Média das temperaturas máximas e mínimas.
- Precipitação acumulada.
- Visualização dos dados históricos disponíveis.
- Gráficos de temperaturas e precip
