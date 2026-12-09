
from pathlib import Path
from datetime import date
import duckdb

BASE = Path(__file__).resolve().parent
BANCO = BASE / "dados" / "clima_corrigido.duckdb"

if not BANCO.is_file():
    raise FileNotFoundError(f"Banco nao encontrado: {BANCO}")

con = duckdb.connect(str(BANCO), read_only=True)

try:
    registros = con.execute("""
        SELECT localidade, data, temperatura_min_c,
               temperatura_max_c, precipitacao_mm
        FROM clima_diario
    """).fetchall()

    esperado = {
        date(2026, 9, dia) for dia in range(1, 31)
    }

    datas = {r[1] for r in registros}
    chaves = [(r[0], r[1]) for r in registros]

    testes = {
        "01 - Quantidade de 30 registros":
            len(registros) == 30,

        "02 - Periodo de setembro de 2026":
            all(r[1] in esperado for r in registros),

        "03 - Nenhuma data faltante":
            datas == esperado,

        "04 - Nenhuma chave duplicada":
            len(chaves) == len(set(chaves)),

        "05 - Nenhum valor nulo":
            all(all(valor is not None for valor in r)
                for r in registros),

        "06 - Temperatura minima menor ou igual a maxima":
            all(r[2] <= r[3] for r in registros
                if r[2] is not None and r[3] is not None),

        "07 - Precipitacao nao negativa":
            all(r[4] >= 0 for r in registros
                if r[4] is not None),

        "08 - Localidade Campinas-SP":
            all(r[0] == "Campinas-SP" for r in registros),

        "09 - Datas em ordem cronologica":
            [r[1] for r in sorted(registros, key=lambda x: x[1])]
            == sorted(esperado)
    }

    print("VERIFICACOES DE QUALIDADE")
    print("-" * 45)

    for nome, aprovado in testes.items():
        print(f"{nome}: {'APROVADO' if aprovado else 'FALHOU'}")

    total = sum(testes.values())
    print("-" * 45)
    print(f"Resultado: {total} de {len(testes)} testes aprovados")

    if total != len(testes):
        raise SystemExit("Existem verificacoes que falharam.")

finally:
    con.close()
