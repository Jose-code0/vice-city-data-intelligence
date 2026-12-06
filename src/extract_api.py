import json
from datetime import datetime, timezone
from pathlib import Path
import pandas as pd
import requests
ROOT=Path(__file__).resolve().parents[1]
URL='https://archive-api.open-meteo.com/v1/archive'
PARAMS={'latitude':25.7959,'longitude':-80.287,'start_date':'2023-01-01','end_date':'2024-12-31','daily':'temperature_2m_mean,precipitation_sum,wind_speed_10m_max','timezone':'America/New_York','models':'era5'}

def parse(payload):
    daily=payload['daily']
    frame=pd.DataFrame({k:daily[k] for k in ['time','temperature_2m_mean','precipitation_sum','wind_speed_10m_max']})
    frame['date']=pd.to_datetime(frame.pop('time'),errors='coerce')
    if frame.date.isna().any() or frame.date.duplicated().any(): raise ValueError('Fechas inválidas o duplicadas en JSON')
    for c in ['temperature_2m_mean','precipitation_sum','wind_speed_10m_max']:
        frame[c]=pd.to_numeric(frame[c],errors='coerce')
    frame.loc[~frame.temperature_2m_mean.between(-40,60),'temperature_2m_mean']=None
    frame.loc[frame.precipitation_sum<0,'precipitation_sum']=None
    frame.loc[frame.wind_speed_10m_max<0,'wind_speed_10m_max']=None
    frame=frame.set_index('date').reindex(pd.date_range('2023-01-01','2024-12-31'))
    # No imputar lluvia faltante. Rechazar meses incompletos para evitar sesgo.
    if frame[['temperature_2m_mean','precipitation_sum']].isna().any().any(): raise ValueError('La API no cubre todos los días válidos; se conserva la última versión')
    frame['rainy_day']=frame.precipitation_sum.ge(1).astype(int)
    out=frame.groupby(frame.index.to_period('M')).agg(temperature_c=('temperature_2m_mean','mean'),precipitation_mm=('precipitation_sum','sum'),rainy_days=('rainy_day','sum'),wind_max_kmh=('wind_speed_10m_max','max')).reset_index(names='month')
    out['month']=out.month.astype(str)
    return out

def extract(root=ROOT, mode='live'):
    cache=root/'data/weather_cache.json'
    if mode=='live':
        response=requests.get(URL,params=PARAMS,timeout=(8,45)); response.raise_for_status()
        payload=response.json(); df=parse(payload)
        record={'source':'Open-Meteo ERA5','retrieved_utc':datetime.now(timezone.utc).isoformat(),'url':response.url,'payload':payload}
        return df,record
    if mode=='cache' and cache.exists():
        record=json.loads(cache.read_text(encoding='utf-8')); return parse(record['payload']),record
    if mode=='observed':
        return pd.read_csv(root/'data/weather_observed.csv'),{'source':'JMA ClimatView · observaciones mensuales','retrieved_utc':None,'url':'https://www.data.jma.go.jp/tcc/tcc/products/climate/climatview/graph_mkhtml.php?d=0&e=0&k=0&m=4&n=72202&r=1&s=1&y=2025'}
    raise ValueError('No hay caché API. Ejecuta una actualización con internet.')
