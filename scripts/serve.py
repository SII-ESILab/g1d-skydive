#!/usr/bin/env python3
"""Standalone browser skill console. Preview is offline; --live attaches to an existing backend."""
import argparse,json,mimetypes,secrets,threading,time,urllib.request,urllib.error
from pathlib import Path
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from urllib.parse import urlsplit
ROOT=Path(__file__).resolve().parents[1]
ACTIONS={'forward','turn_left','turn_right','dock','cup_pick','cup_upright','ball_pick','ball_retry','ball_transfer','ball_align','ball_release'}
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--config',type=Path);p.add_argument('--port',type=int,default=8020);p.add_argument('--live',action='store_true');a=p.parse_args()
 cfg=json.loads(a.config.read_text()) if a.config else {};base=cfg.get('backend_url','').rstrip('/')
 if a.live and not base: p.error('--live requires backend_url in --config')
 if base and urlsplit(base).hostname not in ('localhost','127.0.0.1','::1'):p.error('Backend must be a local commissioned bridge')
 token=secrets.token_urlsafe(32);events=[];lock=threading.Lock()
 def request(path,body=None):
  headers={};data=None
  if body is not None:
   state=json.load(urllib.request.urlopen(base+'/api/state',timeout=5));headers={'Content-Type':'application/json','X-Console-Token':state['token']};data=json.dumps(body).encode()
  return json.load(urllib.request.urlopen(urllib.request.Request(base+path,data=data,headers=headers),timeout=10))
 class Handler(BaseHTTPRequestHandler):
  def log_message(self,*_):pass
  def send(self,value,code=200):
   b=json.dumps(value,ensure_ascii=False).encode();self.send_response(code);self.send_header('Content-Type','application/json; charset=utf-8');self.send_header('Content-Length',str(len(b)));self.send_header('Cache-Control','no-store');self.end_headers();self.wfile.write(b)
  def do_GET(self):
   route=urlsplit(self.path).path
   if route in ('/api/state','/health'):
    value={'mode':'offline_preview','live':False,'busy':False,'token':token,'navigation':{'stage':'preview','message':'Offline preview — motion disabled'},'cameras':{},'events':list(events)}
    if a.live:
     try:
      raw=request('/api/state');raw.pop('token',None);value.update(raw,mode='live_backend',live=True,token=token,cameras=cfg.get('cameras',{}))
     except Exception as e:value.update(mode='backend_unavailable',error=str(e),live=False)
    return self.send(value)
   if route=='/api/export':return self.send({'events':events,'backend_url':base,'live_requested':a.live})
   if route=='/':f=ROOT/'console/index.html'
   elif route.startswith('/console/') or route.startswith('/media/'):
    f=(ROOT/route.lstrip('/')).resolve()
    if (ROOT/route.split('/')[1]) not in f.parents:return self.send({'error':'Not found'},404)
   else:return self.send({'error':'Not found'},404)
   if not f.is_file():return self.send({'error':'Not found'},404)
   b=f.read_bytes();self.send_response(200);self.send_header('Content-Type',mimetypes.guess_type(str(f))[0] or 'application/octet-stream');self.send_header('Content-Length',str(len(b)));self.end_headers();self.wfile.write(b)
  def do_POST(self):
   if self.headers.get('X-Console-Token')!=token:return self.send({'error':'Invalid console token'},403)
   if not a.live:return self.send({'error':'Offline preview: motion disabled'},409)
   try:
    route=urlsplit(self.path).path
    if route=='/api/stop':body={}
    elif route=='/api/module':
     length=int(self.headers.get('Content-Length','0'))
     if not 0<length<4096:raise ValueError('Invalid request size')
     body=json.loads(self.rfile.read(length))
     if body.get('module') not in ACTIONS:raise ValueError('Unknown skill')
     body={'module':body['module']}
    else:return self.send({'error':'Not found'},404)
    result=request(route,body)
    with lock:events.append({'at':time.time(),'route':route,'request':body,'receipt':result})
    self.send(result)
   except urllib.error.HTTPError as e:
    try:self.send(json.loads(e.read()),e.code)
    except Exception:self.send({'error':str(e)},502)
   except Exception as e:self.send({'error':str(e)},400)
 print('G1-D skill console: http://127.0.0.1:'+str(a.port)+' ('+('existing live bridge' if a.live else 'offline preview')+')',flush=True)
 ThreadingHTTPServer(('127.0.0.1',a.port),Handler).serve_forever()
if __name__=='__main__':main()
