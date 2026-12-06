import argparse
from pathlib import Path
from src.extract_sql import extract as sql
from src.extract_api import extract as api
from src.transform import combine
from src.load import save
ROOT=Path(__file__).resolve().parent

def run(mode='live',progress=lambda x:None,root=ROOT):
    progress('01 · EXTRACT SQL — JOIN + GROUP BY'); airport=sql(root)
    progress('02 · EXTRACT clima — '+mode); weather,record=api(root,mode)
    progress('03 · TRANSFORM — validación y unión'); result=combine(airport,weather,record['source'])
    progress('04 · LOAD — SQLite y CSV / 05 · ANALYZE'); return save(result,record,root)

if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--mode',choices=['live','cache','observed'],default='live'); args=p.parse_args()
    try: print(run(args.mode,print)['summary'])
    except Exception as e: p.exit(1,f'No se completó el ETL: {e}\nLos datos previos se conservan ante errores de extracción o transformación.\n')
