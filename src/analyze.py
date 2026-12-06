import pandas as pd

def analyze(df):
    peak=df.loc[df.passengers.idxmax()]; low=df.loc[df.passengers.idxmin()]
    r=df.passengers.corr(df.precipitation_mm) if len(df)>1 else None
    if pd.isna(r): r=None
    seasons=df.groupby('season').passengers.mean().round(0).to_dict()
    years=df.groupby('year').passengers.sum().to_dict()
    return {'total':int(df.passengers.sum()),'peak':peak.month,'peak_passengers':int(peak.passengers),'low':low.month,'low_passengers':int(low.passengers),'correlation':None if r is None else round(float(r),4),'seasons':seasons,'years':{str(k):int(v) for k,v in years.items()},'months':len(df)}
