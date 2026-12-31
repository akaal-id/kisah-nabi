"""Save pictures drawn by Three.js in a hidden Chrome.
   python shoot.py <W> <H> <out.png or folder/> "<js: draw([...]) or sheet(..)>" ["<js>" ...]      one picture per js
   python shoot.py <W> <H> <folder/> turn <frames>                                                 turntable frames 0000.jpg ..."""
import subprocess, sys, os, json, time, base64, socket, urllib.request, shutil, tempfile, websocket
HERE = os.path.dirname(os.path.abspath(__file__))
class Page:
    def __init__(s, W, H, extra=''):
        def port():
            k = socket.socket(); k.bind(('127.0.0.1', 0)); p = k.getsockname()[1]; k.close(); return p
        pw, pd = port(), port(); N = subprocess.DEVNULL; s.mid = 0; s.prof = tempfile.mkdtemp(prefix='chrome_gembala_')
        s.srv = subprocess.Popen([sys.executable, '-m', 'http.server', str(pw), '--bind', '127.0.0.1'], cwd=os.path.join(HERE, 'www'), stdout=N, stderr=N)
        s.ch = subprocess.Popen([r"C:\Program Files\Google\Chrome\Application\chrome.exe", '--headless=new', '--remote-debugging-port=%d' % pd, '--user-data-dir='+s.prof, '--no-first-run', '--enable-gpu', '--use-angle=d3d11',
                                 '--ignore-gpu-blocklist', '--force_high_performance_gpu', '--window-size=%d,%d' % (W, H), 'about:blank'], stdout=N, stderr=N)
        try:
            for _ in range(80):
                try: tabs = json.loads(urllib.request.urlopen('http://127.0.0.1:%d/json' % pd).read()); break
                except Exception: time.sleep(.2)
            s.ws = websocket.create_connection([t for t in tabs if t['type'] == 'page'][0]['webSocketDebuggerUrl'], timeout=120, suppress_origin=True); s.log = []
            s.cdp('Runtime.enable'); s.cdp('Log.enable'); s.cdp('Emulation.setDeviceMetricsOverride', width=W, height=H, deviceScaleFactor=1, mobile=False)
            s.cdp('Page.navigate', url='http://127.0.0.1:%d/%s?shoot&w=%d&h=%d%s' % (pw, os.environ.get('PAGE', 'view.html'), W, H, extra)); t = time.time()
            while not s.ev('window.ready===true'):
                f = s.ev('window.failed||null')
                if f or time.time()-t > 50: raise RuntimeError(f or 'page not ready: %s' % s.log[-5:])
                time.sleep(.15)
        except BaseException: s.close(); raise
    def cdp(s, m, **p):
        s.mid += 1; s.ws.send(json.dumps({'id': s.mid, 'method': m, 'params': p}))
        while 1:
            r = json.loads(s.ws.recv())
            if r.get('method') in ('Runtime.consoleAPICalled', 'Runtime.exceptionThrown', 'Log.entryAdded'): s.log.append(json.dumps(r['params'])[:900])
            if r.get('id') == s.mid:
                if 'error' in r: raise RuntimeError(r['error'])
                return r.get('result', {})
    def ev(s, x):
        r = s.cdp('Runtime.evaluate', expression=x, awaitPromise=True, returnByValue=True)
        if 'exceptionDetails' in r: raise RuntimeError(json.dumps(r['exceptionDetails'])[:900])
        return r.get('result', {}).get('value')
    def shot(s, js, out):
        s.ev(js); jpg = out.endswith('.jpg'); d = s.cdp('Page.captureScreenshot', **({'format': 'jpeg', 'quality': 96} if jpg else {'format': 'png'}))['data']; open(out, 'wb').write(base64.b64decode(d))
    def close(s):
        s.ch.kill(); s.srv.kill(); time.sleep(.4); shutil.rmtree(s.prof, ignore_errors=True)
if __name__ == '__main__':
    W, H, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]; t0 = time.time(); p = Page(W, H, os.environ.get('URLX', ''))
    try:
        if out.endswith('/'): os.makedirs(out, exist_ok=True)
        if sys.argv[4] in ('turn', 'tampil'):                                         # film: turn <frames>, or tampil <frames> [first last] with PAGE=rekam.html
            n = int(sys.argv[5]); a, b = (int(sys.argv[6]), int(sys.argv[7])) if len(sys.argv) > 7 else (0, n)
            for i in range(a, b): p.shot('turnFrame(%d/%d)' % (i, n) if sys.argv[4] == 'turn' else 'tampil(%d/30)' % i, '%s%04d.jpg' % (out, i))
        elif sys.argv[4] == 'adegan':                                                 # scene film: adegan <first second> <last second> [pictures a second], with PAGE=adegan.html
            a, b, f = float(sys.argv[5]), float(sys.argv[6]), int(sys.argv[7]) if len(sys.argv) > 7 else 30
            for i in range(round(a*f), round(b*f)): p.shot('gambarDi(%f)' % (i/f), '%s%04d.jpg' % (out, i))
        else:
            for i, js in enumerate(sys.argv[4:]): p.shot(js, out if not out.endswith('/') else '%s%d.png' % (out, i))
        bad = [l for l in p.log if 'favicon' not in l and ('error' in l.lower() or 'warn' in l.lower())]
        for l in bad[:4]: print('PAGE:', l)
        print('done %.1f s' % (time.time()-t0))
    finally: p.close()
