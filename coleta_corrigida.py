"""Coleta histórica do Observatório Climático de Campinas.

Preserva cada resposta bruta em arquivo com timestamp, sem sobrescrever
as evidências da coleta original. Execute: python coleta_corrigida.py
"""
import json
from datetime import datetime, timezone
from pathlib import Path
from uuid import uuid4

import requests

BASE = Path(__file__).resolve().parent
PASTA = BASE / 'dados'
PASTA.mkdir(parents=True, exist_ok=True)

URL = 'https://archive-api.open-meteo.com/v1/archive'
PARAMETROS = {
    'latitude': -22.9056,
    'longitude': -47.0608,
    'start_date': '2026-09-01',
    'end_date': '2026-09-30',
    'daily': 'temperature_2m_min,temperature_2m_max,precipitation_sum',
    'timezone': 'America/Sao_Paulo',
    # 'models' intencionalmente ausente: não atribuir modelo específico.
}


def coletar():
    resposta = requests.get(URL, params=PARAMETROS, timeout=60)
    resposta.raise_for_status()
    dados = resposta.json()
    diario = dados.get('daily')
    if not isinstance(diario, dict) or not isinstance(diario.get('time'), list):
        raise ValueError('Resposta sem daily.time válido')
    if len(diario['time']) != 30:
        raise ValueError(f"Esperados 30 dias; recebidos {len(diario['time'])}")
    for campo in ('temperature_2m_min', 'temperature_2m_max', 'precipitation_sum'):
        if not isinstance(diario.get(campo), list) or len(diario[campo]) != 30:
            raise ValueError(f'Campo ausente ou incompleto: {campo}')

    instante = datetime.now(timezone.utc)
    identificador = instante.strftime('%Y%m%dT%H%M%S%fZ') + '_' + uuid4().hex[:6]
    destino = PASTA / 'coletas' / identificador
    destino.mkdir(parents=True, exist_ok=False)
    metadados = {
        'coletado_em_utc': instante.isoformat(),
        'url': resposta.url,
        'parametros': PARAMETROS,
        'modelo_solicitado': None,
        'nota_modelo': 'Parâmetro models omitido; não atribuir modelo específico.',
        'latitude_retornada': dados.get('latitude'),
        'longitude_retornada': dados.get('longitude'),
        'timezone_retornado': dados.get('timezone'),
        'unidades_retornadas': dados.get('daily_units'),
        'quantidade_dias': len(diario['time']),
    }
    (destino / 'original.json').write_text(json.dumps(dados, ensure_ascii=False, indent=2), encoding='utf-8')
    (destino / 'metadados_coleta.json').write_text(json.dumps(metadados, ensure_ascii=False, indent=2), encoding='utf-8')
    print(f'Coleta concluída: {len(diario["time"])} dias. Arquivos em: {destino}')
    print('Arquivos anteriores em dados/ não foram modificados.')


if __name__ == '__main__':
    coletar()
