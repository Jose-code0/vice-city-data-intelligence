from contextlib import closing
import json,sqlite3,os,tempfile
from pathlib import Path
from .analyze import analyze

def atomic_text(path,text):
    fd,tmp=tempfile.mkstemp(dir=path.parent,prefix='.tmp-')
    try:
        with os.fdopen(fd,'w',encoding='utf-8',newline='') as f: f.write(text)
        os.replace(tmp,path)
    finally:
        if os.path.exists(tmp): os.unlink(tmp)

def save(df,record,root):
    data=root/'data'; result={'source':record['source'],'retrieved_utc':record.get('retrieved_utc'),'url':record['url'],'summary':analyze(df),'rows':json.loads(df.to_json(orient='records',double_precision=10))}
    fd,tmp=tempfile.mkstemp(dir=data,suffix='.db'); os.close(fd)
    try:
        with closing(sqlite3.connect(tmp)) as conn, conn:
            df.to_sql('monthly_analysis',conn,index=False,if_exists='replace'); conn.execute('CREATE UNIQUE INDEX ux_month ON monthly_analysis(month)')
        os.replace(tmp,data/'processed.db')
    finally:
        if os.path.exists(tmp): os.unlink(tmp)
    atomic_text(data/'resultados.csv',df.to_csv(index=False))
    text=json.dumps(result,ensure_ascii=False,allow_nan=False)
    atomic_text(data/'snapshot.json',text)
    atomic_text(data/'snapshot.js','window.VICE_DATA = '+text+';\n')
    if 'payload' in record: atomic_text(data/'weather_cache.json',json.dumps(record,ensure_ascii=False))
    s=result['summary']; r=s['correlation']; ss=s['seasons']; correlation='no definida' if r is None else f'{r:.4f}'
    report=f'''# Informe de resultados · Vice City Data Intelligence\n\nFuente meteorológica: {result['source']}. Periodo: 2023–2024. N = {s['months']} meses.\n\n## 1. ¿Cuándo hay mayor tráfico?\nMáximo: {s['peak']}, {s['peak_passengers']:,} pasajeros. Mínimo: {s['low']}, {s['low_passengers']:,}. Total de entradas y salidas: {s['total']:,}.\n\n## 2. ¿Qué asociación existe entre lluvia y pasajeros?\nCoeficiente de Pearson: {correlation}. Asociación descriptiva; no demuestra causalidad.\n\n## 3. ¿Cómo se comparan las temporadas?\nPromedio mensual seca: {ss.get('Seca',0):,.0f}; lluviosa: {ss.get('Lluviosa',0):,.0f}. Se usa mayo–octubre como temporada lluviosa aproximada y noviembre–abril como seca.\n\n## Método y límites\nJOIN y GROUP BY sobre SQLite, HTTP GET y JSON cuando se usa Open-Meteo, unión uno a uno por mes, validación de faltantes y duplicados. Indicador combinado: pasajeros / precipitación mensual (mm), nulo cuando es cero; no es una medida causal. Comparar fuentes meteorológicas por separado: la copia JMA es observacional y Open-Meteo ERA5 es un reanálisis. Los viajes responden a vacaciones, demanda y otros factores. Los registros cuentan movimientos de pasajeros, no personas únicas. El dashboard contiene los gráficos etiquetados y exportables.\n\nFuente aeroportuaria: https://www.miami-airport.com/airport_stats.asp\n\nFuente meteorológica: {record['url']}\n'''
    atomic_text(root/'docs/Informe_resultados.md',report)
    return result
