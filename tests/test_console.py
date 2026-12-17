"""Offline connector tests. The fake backend never connects to robot hardware."""
import json,subprocess,sys,tempfile,threading,time,unittest,urllib.request,urllib.error
from pathlib import Path
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
ROOT=Path(__file__).resolve().parents[1]
class ConsoleTest(unittest.TestCase):
 def start(self,*args):
  import socket
  with socket.socket() as s:s.bind(('127.0.0.1',0));port=s.getsockname()[1]
  process=subprocess.Popen([sys.executable,str(ROOT/'scripts/serve.py'),'--port',str(port),*args],stdout=subprocess.DEVNULL,stderr=subprocess.PIPE)
  self.addCleanup(lambda:(process.terminate(),process.communicate(timeout=5)))
  url='http://127.0.0.1:'+str(port)
  for _ in range(50):
   try:urllib.request.urlopen(url+'/health',timeout=.2).close();return url
   except Exception:
    if process.poll() is not None:self.fail(process.stderr.read().decode())
    time.sleep(.05)
  self.fail('Console startup failed')
 def read(self,url):return json.load(urllib.request.urlopen(url,timeout=3))
 def post(self,url,token,body):return self.read(urllib.request.Request(url,data=json.dumps(body).encode(),headers={'X-Console-Token':token,'Content-Type':'application/json'}))
 def test_preview_refuses_motion(self):
  url=self.start();state=self.read(url+'/api/state');self.assertFalse(state['live'])
  with self.assertRaises(urllib.error.HTTPError) as e:self.post(url+'/api/module',state['token'],{'module':'forward'})
  self.assertEqual(e.exception.code,409)
  self.assertIn(b'G1-D',urllib.request.urlopen(url).read())
  self.assertIn(b'background',urllib.request.urlopen(url+'/console/style.css').read())
  self.assertIn(b'async',urllib.request.urlopen(url+'/console/app.js').read())
  self.assertTrue(urllib.request.urlopen(url+'/media/final_head.jpg').read().startswith(b'\xff\xd8'))
 def test_live_attaches_to_existing_backend_and_keeps_tokens_separate(self):
  calls=[]
  class Fake(BaseHTTPRequestHandler):
   def log_message(self,*_):pass
   def do_GET(s):
    b=json.dumps({'token':'backend-only','busy':False,'navigation':{'stage':'cup_pick_review','docked':True}}).encode();s.send_response(200);s.end_headers();s.wfile.write(b)
   def do_POST(s):
    calls.append((s.path,s.headers.get('X-Console-Token'),json.loads(s.rfile.read(int(s.headers['Content-Length'])))));s.send_response(200);s.end_headers();s.wfile.write(b'{"status":"submitted"}')
  backend=ThreadingHTTPServer(('127.0.0.1',0),Fake);threading.Thread(target=backend.serve_forever,daemon=True).start();self.addCleanup(backend.server_close);self.addCleanup(backend.shutdown)
  with tempfile.TemporaryDirectory() as tmp:
   cfg=Path(tmp)/'config.json';cfg.write_text(json.dumps({'backend_url':'http://127.0.0.1:'+str(backend.server_port)}));url=self.start('--config',str(cfg),'--live');state=self.read(url+'/api/state');self.assertTrue(state['live']);self.assertNotEqual(state['token'],'backend-only');self.post(url+'/api/module',state['token'],{'module':'cup_pick'});self.assertEqual(calls,[('/api/module','backend-only',{'module':'cup_pick'})])
   with self.assertRaises(urllib.error.HTTPError):self.post(url+'/api/module','wrong',{'module':'forward'})
   self.assertEqual(len(calls),1)
if __name__=='__main__':unittest.main()
