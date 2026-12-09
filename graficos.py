
import duckdb
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from pathlib import Path

BASE = Path(__file__).resolve().parent
PASTA_GRAFICOS = BASE / "docs"
PASTA_GRAFICOS.mkdir(parents=True, exist_ok=True)

BANCO = BASE / "dados" / "clima_corrigido.duckdb"

con = duckdb.connect(str(BANCO), read_only=True)

try:
    df = con.execute("""
        SELECT
            data,
            temperatura_min_c,
            temperatura_max_c,
            precipitacao_mm
        FROM clima_diario
        WHERE localidade = 'Campinas-SP'
          AND data BETWEEN '2026-09-01' AND '2026-09-30'
        ORDER BY data
    """).df()
finally:
    con.close()

if len(df) != 30:
    raise ValueError(
        f"Esperados 30 registros, encontrados {len(df)}"
    )

# Converter as datas para o formato adequado aos graficos.
df["data"] = df["data"].astype("datetime64[ns]")

# Grafico 1 - Temperaturas diarias
fig, ax = plt.subplots(figsize=(12, 5))

ax.plot(
    df["data"],
    df["temperatura_min_c"],
    marker="o",
    markersize=3,
    label="Temperatura minima"
)

ax.plot(
    df["data"],
    df["temperatura_max_c"],
    marker="o",
    markersize=3,
    label="Temperatura maxima"
)

ax.set_title("Temperaturas diarias - Campinas - Setembro de 2026")
ax.set_xlabel("Data")
ax.set_ylabel("Temperatura (°C)")

ax.xaxis.set_major_formatter(mdates.DateFormatter("%d/%m"))
ax.xaxis.set_major_locator(mdates.DayLocator(interval=3))

ax.legend()
ax.grid(alpha=0.3)

fig.autofmt_xdate()
fig.tight_layout()

fig.savefig(
    PASTA_GRAFICOS / "grafico_temperaturas.png",
    dpi=150
)
plt.close(fig)

# Grafico 2 - Precipitacao diaria
fig, ax = plt.subplots(figsize=(12, 5))

ax.bar(
    df["data"],
    df["precipitacao_mm"],
    width=0.8
)

ax.set_title("Precipitacao diaria - Campinas - Setembro de 2026")
ax.set_xlabel("Data")
ax.set_ylabel("Precipitacao (mm)")

ax.xaxis.set_major_formatter(mdates.DateFormatter("%d/%m"))
ax.xaxis.set_major_locator(mdates.DayLocator(interval=3))

ax.grid(axis="y", alpha=0.3)

fig.autofmt_xdate()
fig.tight_layout()

fig.savefig(
    PASTA_GRAFICOS / "grafico_chuvas.png",
    dpi=150
)
plt.close(fig)

print("Graficos criados com sucesso na pasta docs!")
