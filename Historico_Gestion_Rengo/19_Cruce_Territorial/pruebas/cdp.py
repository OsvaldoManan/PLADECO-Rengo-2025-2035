import socket,os,base64,json,struct,subprocess,time,urllib.request,glob,tempfile,shutil,threading
EXE=glob.glob(os.path.expanduser('~/Library/Caches/ms-playwright/chromium_headless_shell-1255/*/*headless*shell*'))
EXE=[e for e in EXE if os.path.isfile(e) and os.access(e,os.X_OK)][0]
class WS:
    def __init__(s,url):
        h,p=url[5:].split('/',1);H,P=h.split(':');s.s=socket.create_connection((H,int(P)));s.b=b''
        s.s.sendall((f'GET /{p} HTTP/1.1\r\nHost: {h}\r\nUpgrade: websocket\r\nConnection: Upgrade\r\nSec-WebSocket-Key: {base64.b64encode(os.urandom(16)).decode()}\r\nSec-WebSocket-Version: 13\r\n\r\n').encode())
        while b'\r\n\r\n' not in s.b:s.b+=s.s.recv(4096)
        s.b=s.b.split(b'\r\n\r\n',1)[1]
    def rd(s,n):
        while len(s.b)<n:
            d=s.s.recv(1<<20)
            if not d:raise EOFError
            s.b+=d
        r=s.b[:n];s.b=s.b[n:];return r
    def recv(s):
        o=b''
        while 1:
            a,b=s.rd(2);n=b&127
            if n==126:n=struct.unpack('>H',s.rd(2))[0]
            elif n==127:n=struct.unpack('>Q',s.rd(8))[0]
            d=s.rd(n)
            if a&15 in(1,2,0):
                o+=d
                if a&128:return o.decode()
    def send(s,t):
        t=t.encode();m=os.urandom(4);n=len(t)
        h=bytes([129])+(bytes([128|n]) if n<126 else bytes([254])+struct.pack('>H',n) if n<65536 else bytes([255])+struct.pack('>Q',n))
        k=(m*(n//4+1))[:n];s.s.sendall(h+m+(int.from_bytes(t,'big')^int.from_bytes(k,'big')).to_bytes(n,'big'))
class Nav:
    def __init__(s,port=9333):
        s.dir=tempfile.mkdtemp();s.p=subprocess.Popen([EXE,'--remote-debugging-port=%d'%port,'--user-data-dir='+s.dir,'--no-first-run','--hide-scrollbars','--lang=es-CL','--use-angle=swiftshader','--enable-unsafe-swiftshader','about:blank'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
        s.port=port
        for _ in range(60):
            try:urllib.request.urlopen(f'http://127.0.0.1:{port}/json/version').read();break
            except Exception:time.sleep(.2)
    def pag(s):
        r=urllib.request.Request(f'http://127.0.0.1:{s.port}/json/new?about:blank',method='PUT')
        return Pag(json.load(urllib.request.urlopen(r)),s.port)
    def fin(s):s.p.terminate();s.p.wait();shutil.rmtree(s.dir,ignore_errors=True)
class Pag:
    def __init__(s,j,port):
        s.id=j['id'];s.port=port;s.w=WS(j['webSocketDebuggerUrl']);s.n=0;s.ev=[];s.err=[];s.red=[];s.w.s.settimeout(90)
        for d in('Page','Runtime','Network','Log'):s.c(d+'.enable')
    def _e(s,m):
        k=m.get('method');p=m.get('params',{})
        if k=='Runtime.exceptionThrown':d=p['exceptionDetails'];s.err.append('EXC '+(d.get('exception',{}).get('description') or d.get('text',''))[:200])
        elif k=='Runtime.consoleAPICalled' and p['type']=='error':s.err.append('CON '+' '.join(str(a.get('value',a.get('description','')))[:160] for a in p['args']))
        elif k=='Network.responseReceived' and p['response']['status']>=400:s.red.append((p['response']['status'],p['response']['url']))
        elif k=='Page.loadEventFired':s.ev.append('load')
    def c(s,me,**p):
        s.n+=1;i=s.n;s.w.send(json.dumps({'id':i,'method':me,'params':p}))
        while 1:
            m=json.loads(s.w.recv())
            if m.get('id')==i:
                if 'error' in m:raise RuntimeError(me+str(m['error']))
                return m['result']
            s._e(m)
    def js(s,x):
        r=s.c('Runtime.evaluate',expression=x,awaitPromise=True,returnByValue=True,userGesture=True,replMode=True)
        if 'exceptionDetails' in r:raise RuntimeError((r['exceptionDetails'].get('exception',{}).get('description') or '')[:400])
        return r['result'].get('value')
    def tam(s,w,h,m=None,dpr=1):
        m=w<768 if m is None else m
        s.c('Emulation.setDeviceMetricsOverride',width=w,height=h,deviceScaleFactor=dpr,mobile=m);s.c('Emulation.setTouchEmulationEnabled',enabled=m)
    def ir(s,u,esp=1.5):
        s.ev=[];s.c('Page.navigate',url=u);t=time.time()
        while 'load' not in s.ev and time.time()-t<60:s.js('1');time.sleep(.05)
        s.js('await new Promise(r=>setTimeout(r,%d))'%(esp*1000))
    def foto(s,f,q=70,full=False):
        a=dict(format='jpeg',quality=q)
        if full:a['captureBeyondViewport']=True;z=s.c('Page.getLayoutMetrics')['cssContentSize'];a['clip']=dict(x=0,y=0,width=z['width'],height=min(z['height'],9000),scale=1)
        open(f,'wb').write(base64.b64decode(s.c('Page.captureScreenshot',**a)['data']))
    def tecla(s,k,code=None,vk=0,mod=0,txt=None):
        d=dict(key=k,code=code or k,windowsVirtualKeyCode=vk,modifiers=mod)
        s.c('Input.dispatchKeyEvent',type='keyDown',**(dict(d,text=txt) if txt else d));s.c('Input.dispatchKeyEvent',type='keyUp',**d)
