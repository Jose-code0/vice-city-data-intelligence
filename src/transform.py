import pandas as pd

def combine(airport,weather,source):
    for frame in (airport,weather):
        if frame.month.duplicated().any(): raise ValueError('Clave mensual duplicada')
    out=airport.merge(weather,on='month',how='left',validate='one_to_one')
    for c in ('temperature_c','precipitation_mm'):
        out[c]=pd.to_numeric(out[c],errors='coerce')
    out.loc[~out.temperature_c.between(-40,60),'temperature_c']=None
    out.loc[out.precipitation_mm<0,'precipitation_mm']=None
    if out[['temperature_c','precipitation_mm']].isna().any().any(): raise ValueError('Faltan valores meteorológicos; no se inventan ni se rellenan con cero')
    out['year']=out.month.str[:4].astype(int)
    out['season']=out.month.str[-2:].astype(int).map(lambda m:'Lluviosa' if 5<=m<=10 else 'Seca')
    # Indicador descriptivo con ambas fuentes: pasajeros por mm de precipitación. No definido si lluvia=0.
    out['passengers_per_mm']=out.passengers.div(out.precipitation_mm.where(out.precipitation_mm>0)).round(2)
    out['weather_source']=source
    return out.sort_values('month').reset_index(drop=True)
