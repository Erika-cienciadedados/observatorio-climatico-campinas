# Relatório de Qualidade dos Dados
## Observatório Climático de Campinas (SP)

**Projeto Integrador — Ciência de Dados**

**Período analisado:** 01/09/2026 a 30/09/2026  
**Localidade:** Campinas, São Paulo  
**Fonte dos dados:** Open-Meteo — Historical Weather API  
**Data da nova coleta:** 09/12/2026

### 1. Objetivo

Este relatório apresenta as verificações de qualidade realizadas nos dados de temperatura e precipitação de Campinas, referentes a setembro de 2026.

O objetivo é garantir a consistência dos registros, documentar os resultados e permitir a reprodução das análises.

### 2. Origem e armazenamento dos dados

Os dados foram obtidos por meio da API histórica da Open-Meteo, utilizando os seguintes parâmetros:

- Latitude solicitada: -22.9056
- Longitude solicitada: -47.0608
- Período: 01/09/2026 a 30/09/2026
- Fuso horário: America/Sao_Paulo
- Variáveis: temperatura mínima diária, temperatura máxima diária e precipitação diária acumulada.

Nenhum modelo meteorológico específico foi solicitado explicitamente.

Os arquivos originais e os metadados da coleta foram preservados em uma pasta identificada por data e horário, sem sobrescrever as evidências anteriores.

O processamento foi realizado com Python, Pandas e DuckDB.

O banco corrigido utiliza a chave primária composta `(localidade, data)`.

### 3. Verificações de qualidade

Foi executado o programa `verificacoes_qualidade.py`, que apresentou os seguintes resultados:

| Verificação | Resultado |
|---|---|
| Quantidade de 30 registros | Aprovado |
| Período correspondente a setembro de 2026 | Aprovado |
| Ausência de datas faltantes | Aprovado |
| Ausência de chaves duplicadas | Aprovado |
| Ausência de valores nulos | Aprovado |
| Temperatura mínima menor ou igual à máxima | Aprovado |
| Precipitação não negativa | Aprovado |
| Localidade identificada como Campinas-SP | Aprovado |
| Datas em ordem cronológica após ordenação | Aprovado |

**Resultado geral: 9 de 9 verificações aprovadas.**

As verificações demonstram que o conjunto analisado atende aos critérios implementados. Elas não garantem, isoladamente, que os valores meteorológicos correspondam exatamente às medições de estações locais.

### 4. Indicadores climáticos

Os indicadores foram calculados por meio de consultas SQL no banco DuckDB.

| Indicador | Resultado |
|---|---|
| Temperatura máxima média | 25,05 °C |
| Temperatura mínima média | 15,68 °C |
| Precipitação acumulada | 202,0 mm |
| Maior temperatura diária | 33,2 °C |
| Data da maior temperatura | 29/09/2026 |
| Maior precipitação diária | 33,0 mm |
| Data da maior precipitação | 12/09/2026 |
| Maior amplitude térmica diária | 14,9 °C |
| Data da maior amplitude térmica | 03/09/2026 |

### 5. Divergência entre Open-Meteo e Cepagri

Foi identificada uma diferença relevante entre os dados obtidos pela Open-Meteo e os valores informados pelo Cepagri.

Para o dia 10/09/2026:

- **Open-Meteo:** 15,9 mm de precipitação.
- **Cepagri:** 64 mm de precipitação, conforme referência apresentada no feedback docente.

A Open-Meteo apresentou precipitação acumulada de 202,0 mm para todo o mês de setembro de 2026.

O feedback docente também mencionou 152 mm de precipitação nos primeiros dez dias de setembro, segundo o Cepagri.

Esses valores não devem ser tratados como diretamente equivalentes sem verificar os pontos de referência, os períodos de acumulação e as metodologias utilizadas.

A diferença pode estar relacionada ao uso de dados meteorológicos modelados ou de reanálise, à localização geográfica representada e aos procedimentos de medição.

Essas são hipóteses explicativas, não causas comprovadas para a divergência observada.

**Decisão metodológica:** manter os valores originais da Open-Meteo, documentar a diferença e não substituir dados de uma fonte pelos de outra sem justificativa técnica.

### 6. Reprodutibilidade

Os principais arquivos utilizados no projeto são:

- `coleta_corrigida.py`: realiza a coleta e preserva os arquivos originais.
- `dados/coletas/`: armazena os arquivos históricos e os metadados.
- `banco.py`: processa os dados e cria o banco corrigido.
- `dados/clima_corrigido.duckdb`: banco de dados utilizado nas consultas.
- `consultas.sql`: contém os indicadores e consultas analíticas.
- `verificacoes_qualidade.py`: executa as nove verificações de qualidade.

### 7. Conclusão

O conjunto de dados de setembro de 2026 apresentou 30 registros e foi aprovado nas nove verificações automatizadas implementadas.

Os resultados permitem analisar temperaturas, precipitação e amplitude térmica no período.

A divergência identificada entre Open-Meteo e Cepagri permanece documentada como uma limitação da análise, exigindo cautela na interpretação dos valores de precipitação.

A preservação dos dados originais, dos metadados e dos códigos de processamento contribui para a transparência e a reprodutibilidade do projeto.
