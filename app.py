"""Servidor HTTP local, sin frameworks ni CDN; ejecuta el ETL bajo demanda."""
import json, threading, webbrowser, argparse, os, mimetypes
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit
from pipeline import run
ROOT=Path(__file__).resolve().parent
LOCK=threading.Lock(); STATE={'running':False,'stage':'Listo','error':None,'complete':False}

def work(mode):
    try:
        run(mode,lambda s: STATE.update(stage=s)); STATE.update(stage='Proceso completado',complete=True)
    except Exception as exc:
        STATE.update(stage='Proceso no completado',error=str(exc),complete=False)
    finally:
        STATE['running']=False; LOCK.release()

class Handler(SimpleHTTPRequestHandler):
    def __init__(self,*args,**kwargs): super().__init__(*args,directory=str(ROOT),**kwargs)
    def json(self,obj,status=200):
        data=json.dumps(obj,ensure_ascii=False).encode(); self.send_response(status); self.send_header('Content-Type','application/json; charset=utf-8'); self.send_header('Cache-Control','no-store'); self.send_header('Content-Length',str(len(data))); self.end_headers(); self.wfile.write(data)
    def do_GET(self):
        path=urlsplit(self.path).path
        if path=='/api/status': return self.json(dict(STATE))
        if path=='/api/data': return self.json(json.loads((ROOT/'data/snapshot.json').read_text(encoding='utf-8')))
        if path=='/': self.path='/index.html'
        return super().do_GET()
    def do_POST(self):
        path=urlsplit(self.path).path
        if path not in ['/api/run/live','/api/run/cache','/api/run/observed']: return self.json({'error':'Ruta desconocida'},404)
        if not LOCK.acquire(blocking=False): return self.json({'error':'Ya hay un proceso en ejecución'},409)
        STATE.update(running=True,stage='Preparando extracción',error=None,complete=False)
        threading.Thread(target=work,args=(path.rsplit('/',1)[-1],),daemon=True).start(); return self.json({'ok':True},202)
    def list_directory(self,path): self.send_error(403); return None
    def end_headers(self):
        self.send_header('X-Content-Type-Options','nosniff'); super().end_headers()

if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--port',type=int,default=8765); p.add_argument('--no-browser',action='store_true'); args=p.parse_args()
    server=ThreadingHTTPServer(('127.0.0.1',args.port),Handler); url=f'http://127.0.0.1:{args.port}/'; print('VICE CITY // '+url,flush=True)
    if not args.no_browser: threading.Timer(.7,lambda:webbrowser.open(url)).start()
    try: server.serve_forever()
    except KeyboardInterrupt: pass
    finally: server.server_close()
