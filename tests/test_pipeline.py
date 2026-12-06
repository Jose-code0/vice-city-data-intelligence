from contextlib import closing
import unittest,tempfile,shutil,sqlite3,json
from pathlib import Path
from unittest.mock import patch
import pandas as pd
from pipeline import run
from src.extract_api import parse,extract,PARAMS
from src.transform import combine
from src.extract_sql import extract as sql
ROOT=Path(__file__).resolve().parents[1]
class PipelineTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.root=Path(self.tmp.name)
        (self.root/'data').mkdir(); (self.root/'docs').mkdir(); shutil.copytree(ROOT/'sql',self.root/'sql')
        for p in ['airport_source.csv','weather_observed.csv']: shutil.copy(ROOT/'data'/p,self.root/'data'/p)
    def tearDown(self): self.tmp.cleanup()
    def fixture(self):
        dates=pd.date_range('2023-01-01','2024-12-31'); n=len(dates)
        # Valores sintéticos SOLO para pruebas, jamás escritos en los datos de entrega.
        return {'daily':{'time':dates.strftime('%Y-%m-%d').tolist(),'temperature_2m_mean':[25.0]*n,'precipitation_sum':[1.0]*n,'wind_speed_10m_max':[10.0]*n}}
    def test_observed_full_idempotent(self):
        a=run('observed',root=self.root); b=run('observed',root=self.root)
        self.assertEqual(a,b); self.assertEqual(a['summary']['total'],108267500); self.assertEqual(a['summary']['years'],{'2023':52340934,'2024':55926566}); self.assertEqual(a['summary']['peak'],'2024-03'); self.assertEqual(len(a['rows']),24)
        with closing(sqlite3.connect(self.root/'data/processed.db')) as c: self.assertEqual(c.execute('SELECT COUNT(*) FROM monthly_analysis').fetchone()[0],24)
        with closing(sqlite3.connect(self.root/'data/airport.db')) as c: self.assertEqual(c.execute('SELECT COUNT(*) FROM traffic').fetchone()[0],48)
    def test_parse_leap_year(self):
        df=parse(self.fixture()); self.assertEqual(len(df),24); self.assertEqual(df.loc[df.month=='2024-02','precipitation_mm'].iloc[0],29)
    def test_missing_rejected(self):
        f=self.fixture(); f['daily']['precipitation_sum'][0]=None
        with self.assertRaises(ValueError):parse(f)
    def test_duplicate_rejected(self):
        f=self.fixture(); f['daily']['time'][1]=f['daily']['time'][0]
        with self.assertRaises(ValueError):parse(f)
    def test_zero_rain(self):
        a=sql(self.root); w=pd.read_csv(self.root/'data/weather_observed.csv'); w.loc[0,'precipitation_mm']=0
        self.assertTrue(pd.isna(combine(a,w,'test').iloc[0].passengers_per_mm))
    def test_live_mock_and_cache(self):
        with patch('src.extract_api.requests.get') as get:
            response=get.return_value; response.json.return_value=self.fixture(); response.url='https://example.invalid/test-fixture'; result=run('live',root=self.root)
            get.assert_called_once(); self.assertEqual(get.call_args.kwargs['params'],PARAMS); self.assertIn('Open-Meteo',result['source']); self.assertEqual(run('cache',root=self.root),result)
    def test_failed_api_preserves_snapshot(self):
        run('observed',root=self.root); before=(self.root/'data/snapshot.json').read_bytes()
        with patch('src.extract_api.requests.get',side_effect=TimeoutError('test')):
            with self.assertRaises(TimeoutError):run('live',root=self.root)
        self.assertEqual(before,(self.root/'data/snapshot.json').read_bytes())
if __name__=='__main__': unittest.main()
