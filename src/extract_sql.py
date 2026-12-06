from contextlib import closing
import sqlite3
from pathlib import Path
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]

def seed(root=ROOT):
    rows=pd.read_csv(root/'data/airport_source.csv')
    if rows.month.duplicated().any() or len(rows)!=24: raise ValueError('Registro aeroportuario incompleto o duplicado')
    with closing(sqlite3.connect(root/'data/airport.db')) as conn, conn:
        conn.executescript((root/'sql/schema.sql').read_text())
        conn.execute('INSERT OR IGNORE INTO airports VALUES (?,?,?,?)',('MIA','Miami International Airport',25.7959,-80.287))
        for row in rows.itertuples():
            for segment in ('international','domestic'):
                conn.execute('INSERT OR REPLACE INTO traffic VALUES (?,?,?,?)',('MIA',row.month,segment,int(getattr(row,segment))))
            conn.execute('INSERT OR REPLACE INTO operations VALUES (?,?,?)',('MIA',row.month,int(row.movements)))

def extract(root=ROOT):
    seed(root)
    with closing(sqlite3.connect(root/'data/airport.db')) as conn, conn:
        df=pd.read_sql_query((root/'sql/queries.sql').read_text(),conn)
    return df
