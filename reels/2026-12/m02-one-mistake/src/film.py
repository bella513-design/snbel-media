import sys,base64,subprocess,time,os
from playwright.sync_api import sync_playwright
D=os.path.dirname(os.path.abspath(__file__)); a=sys.argv
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport=dict(width=400,height=300)); g.on('console',lambda m:print('JS',m.text)); g.on('pageerror',lambda e:print('ERR',e)); g.goto(f'file://{D}/page.html'); g.evaluate('document.fonts.ready'); g.wait_for_timeout(250)
    if a[1]=='s':
        for f in map(int,a[2].split(',')): open(f'{D}/s_{f:04d}.jpg','wb').write(base64.b64decode(g.evaluate('([f,s])=>frame(f,s)',[f,int(a[3]) if len(a)>3 else 1])))
    else:
        f0,f1,sub=int(a[2]),int(a[3]),int(a[4]); t=time.time(); q=subprocess.Popen(['ffmpeg','-y','-v','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-vf','noise=alls=3:allf=t,scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-crf','17','-maxrate','14M','-bufsize','20M','-preset','veryfast','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',a[1]],stdin=subprocess.PIPE)
        for f in range(f0,f1): q.stdin.write(base64.b64decode(g.evaluate('([f,s])=>frame(f,s)',[f,sub or g.evaluate('f=>subs(f)',f)])))
        q.stdin.close(); q.wait(); print('ok',f1-f0,'frames',round(time.time()-t,1),'s')
    b.close()
