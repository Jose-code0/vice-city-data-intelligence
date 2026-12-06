"""Visor complementario opcional para el bonus especificado en el enunciado."""
import json
from pathlib import Path
import pandas as pd
import streamlit as st
import plotly.express as px
from pipeline import run
ROOT=Path(__file__).resolve().parent
st.set_page_config(page_title='Vice City · Bonus',layout='wide')
st.title('VICE CITY / DATA INTELLIGENCE')
st.caption('Miami real · 2023–2024 · visor complementario Streamlit')
if st.button('Ejecutar API real'):
    try:
        with st.spinner('Consultando y procesando…'): run('live')
        st.success('ETL completado')
    except Exception as e: st.error(f'No se actualizó; se conserva el resultado previo: {e}')
result=json.loads((ROOT/'data/snapshot.json').read_text(encoding='utf-8')); df=pd.DataFrame(result['rows'])
st.info('Fuente meteorológica activa: '+result['source'])
years=st.multiselect('Años',[2023,2024],default=[2023,2024]); seasons=st.multiselect('Temporadas',['Seca','Lluviosa'],default=['Seca','Lluviosa'])
df=df[df.year.isin(years)&df.season.isin(seasons)]
if df.empty: st.warning('Selecciona al menos un año y temporada.'); st.stop()
st.metric('Pasajeros (entradas y salidas)',f'{df.passengers.sum():,}'); st.dataframe(df,use_container_width=True)
st.plotly_chart(px.line(df,x='month',y='passengers',title='Tráfico mensual',labels={'month':'Mes','passengers':'Pasajeros'}),use_container_width=True)
st.plotly_chart(px.scatter(df,x='precipitation_mm',y='passengers',color='season',title='Lluvia y tráfico',labels={'precipitation_mm':'Lluvia (mm)','passengers':'Pasajeros'}),use_container_width=True)
st.plotly_chart(px.bar(df.groupby('season',as_index=False).passengers.mean(),x='season',y='passengers',title='Promedio mensual por temporada',labels={'season':'Temporada','passengers':'Pasajeros/mes'}),use_container_width=True)
st.caption('Correlación descriptiva, no causalidad.'); st.download_button('CSV filtrado',df.to_csv(index=False).encode(),'resultados.csv','text/csv')
