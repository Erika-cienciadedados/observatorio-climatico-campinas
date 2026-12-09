
import json
from pathlib import Path

import duckdb
import pandas as pd

BASE = Path(__file__).resolve().parent
PASTA_DADOS = BASE / "dados"
PASTA_COLETAS = PASTA_DADOS / "coletas"

# Selecionar a coleta mais recente que contenha os dois arquivos.
coletas_validas = sorted(
    pasta for pasta in PASTA_COLETAS.iterdir()
    if pasta.is_dir()
    and (pasta / "original.json").is_file()
    and (pasta / "metadados_coleta.json").is_file()
)

if not coletas_validas:
    raise FileNotFoundError(
        "Nenhuma coleta completa encontrada em dados/coletas."
    )

pasta_coleta = coletas_validas[-1]

obj = json.loads(
    (pasta_coleta / "original.json").read_text(encoding="utf-8")
)

metadados = json.loads(
    (pasta_coleta / "metadados_coleta.json").read_text(
        encoding="utf-8"
    )
)

print("Coleta utilizada:", pasta_coleta.name)
print("Data da coleta:", metadados["coletado_em_utc"])

# Organizar os dados recebidos da Open-Meteo.
df = pd.DataFrame(obj["daily"]).rename(columns={
    "time": "data",
    "temperature_2m_min": "temperatura_min_c",
    "temperature_2m_max": "temperatura_max_c",
    "precipitation_sum": "precipitacao_mm"
})

df = df[[
    "data",
    "temperatura_min_c",
    "temperatura_max_c",
    "precipitacao_mm"
]].copy()

df["data"] = pd.to_datetime(df["data"], errors="raise")

for campo in [
    "temperatura_min_c",
    "temperatura_max_c",
    "precipitacao_mm"
]:
    df[campo] = pd.to_numeric(df[campo], errors="coerce")

df["localidade"] = "Campinas-SP"

# Verificações básicas de qualidade.
assert len(df) == 30, "Esperados 30 registros"

assert df["data"].nunique() == 30, (
    "Existem datas ausentes ou duplicadas"
)

assert df["data"].min() == pd.Timestamp("2026-09-01")
assert df["data"].max() == pd.Timestamp("2026-09-30")

assert not df["data"].isna().any(), "Existem datas inválidas"

assert not df[["localidade", "data"]].duplicated().any(), (
    "Existem registros duplicados"
)

assert not df[[
    "temperatura_min_c",
    "temperatura_max_c",
    "precipitacao_mm"
]].isna().any().any(), (
    "Existem valores ausentes: revisar antes da carga"
)

assert (
    df["temperatura_min_c"] <= df["temperatura_max_c"]
).all(), "Temperatura mínima maior que a máxima"

assert (df["precipitacao_mm"] >= 0).all(), (
    "Precipitação negativa encontrada"
)

# Preservar os dados tratados.
PASTA_DADOS.mkdir(parents=True, exist_ok=True)
df.to_csv(PASTA_DADOS / "tratados.csv", index=False)

# Criar um novo banco para preservar o banco anterior.
CAMINHO_BANCO = PASTA_DADOS / "clima_corrigido.duckdb"

con = duckdb.connect(str(CAMINHO_BANCO))

try:
    con.execute("""
        CREATE TABLE IF NOT EXISTS clima_diario (
            data DATE NOT NULL,
            localidade VARCHAR NOT NULL,
            temperatura_min_c DOUBLE,
            temperatura_max_c DOUBLE,
            precipitacao_mm DOUBLE,
            PRIMARY KEY (localidade, data)
        )
    """)

    con.register("dados_novos", df)

    # Atualizar os registros sem duplicar a mesma cidade e data.
    con.execute("""
        INSERT OR REPLACE INTO clima_diario
        SELECT
            CAST(data AS DATE),
            localidade,
            temperatura_min_c,
            temperatura_max_c,
            precipitacao_mm
        FROM dados_novos
    """)

    total = con.execute(
        "SELECT COUNT(*) FROM clima_diario"
    ).fetchone()[0]

    print("Registros no banco:", total)
    print("Banco utilizado:", CAMINHO_BANCO.name)

finally:
    con.close()

print("Processamento concluído.")
