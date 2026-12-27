import http.server, socketserver, json, os, threading
from datetime import datetime
FILE='registrations.json'; lock=threading.Lock()
class H(http.server.SimpleHTTPRequestHandler):
 def do_GET(self):
  if self.path=='/': self.path='/k-empire-v17.html'
  if self.path=='/registrations.json': self.send_error(403); return
  return super().do_GET()
 def do_POST(self):
  if self.path!='/register': self.send_error(404); return
  try:
   d=json.loads(self.rfile.read(int(self.headers.get('Content-Length',0))) or b'{}')
  except Exception: d={}
  with lock:
   rows=[]
   if os.path.exists(FILE):
    try: rows=json.load(open(FILE))
    except Exception: rows=[]
   key=(str(d.get('email','')).lower(),str(d.get('user','')).lower())
   for r in rows:
    if (str(r.get('email','')).lower(),str(r.get('user','')).lower())==key and key[0]:
     return self.reply({'ok':True,'count':r['count'],'again':True})
   row={'count':len(rows)+1,'user':d.get('user',''),'email':d.get('email',''),
        'robot':d.get('robot',''),'sel':d.get('sel'),'zodiac':d.get('zodiac',''),
        'tg_id':d.get('tg_id',''),'tg_username':d.get('tg_username',''),
        'time':datetime.now().isoformat(timespec='seconds')}
   rows.append(row); json.dump(rows,open(FILE,'w'),ensure_ascii=False,indent=1)
   print('registered',row['count'],row['user'],flush=True)
   return self.reply({'ok':True,'count':row['count']})
 def reply(self,obj):
  b=json.dumps(obj).encode(); self.send_response(200)
  self.send_header('Content-Type','application/json'); self.send_header('Content-Length',str(len(b)))
  self.end_headers(); self.wfile.write(b)
 def log_message(self,*a): pass
print('K Empire server on port 8000',flush=True)
socketserver.ThreadingTCPServer(('',8000),H).serve_forever()
