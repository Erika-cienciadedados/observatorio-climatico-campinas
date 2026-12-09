
-- OBSERVATORIO CLIMATICO DE CAMPINAS
-- Periodo: 01/09/2026 a 30/09/2026
-- Fonte: Open-Meteo
-- Banco: dados/clima_corrigido.duckdb
-- Tabela: clima_diario

-- KPI 1: Media das temperaturas maximas (graus Celsius)
SELECT ROUND(AVG(temperatura_max_c), 2)
    AS temperatura_maxima_media_c
FROM clima_diario
WHERE localidade = 'Campinas-SP'
  AND data BETWEEN '2026-09-01' AND '2026-09-30';

-- KPI 2: Media das temperaturas minimas (graus Celsius)
SELECT ROUND(AVG(temperatura_min_c), 2)
    AS temperatura_minima_media_c
FROM clima_diario
WHERE localidade = 'Campinas-SP'
  AND data BETWEEN '2026-09-01' AND '2026-09-30';

-- KPI 3: Precipitacao acumulada (milimetros)
SELECT ROUND(SUM(precipitacao_mm), 2)
    AS precipitacao_total_mm
FROM clima_diario
WHERE localidade = 'Campinas-SP'
  AND data BETWEEN '2026-09-01' AND '2026-09-30';

-- Pergunta 1: Dia ou dias de maior temperatura
SELECT data, temperatura_max_c
FROM clima_diario
WHERE localidade = 'Campinas-SP'
  AND data BETWEEN '2026-09-01' AND '2026-09-30'
  AND temperatura_max_c = (
      SELECT MAX(temperatura_max_c)
      FROM clima_diario
      WHERE localidade = 'Campinas-SP'
        AND data BETWEEN '2026-09-01' AND '2026-09-30'
  )
ORDER BY data;

-- Pergunta 2: Cinco dias mais chuvosos
SELECT data, precipitacao_mm
FROM clima_diario
WHERE localidade = 'Campinas-SP'
  AND data BETWEEN '2026-09-01' AND '2026-09-30'
ORDER BY precipitacao_mm DESC, data
LIMIT 5;

-- Pergunta 3: Amplitude termica diaria
SELECT
    data,
    ROUND(temperatura_max_c - temperatura_min_c, 2)
        AS amplitude_termica_c
FROM clima_diario
WHERE localidade = 'Campinas-SP'
  AND data BETWEEN '2026-09-01' AND '2026-09-30'
ORDER BY data;

