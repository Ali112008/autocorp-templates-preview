import subprocess, os
T=['atelier-estates','canvas-ed','cartpulse','greenroot','lumina-care','maison-form','pulse-lab','roastline','sizzle','vectorflow']
PAGES=[('index.html','home'),('cart.html','cart'),('payment.html','payment')]
H=1500
def wrap(slug,page,out):
    url='http://localhost:8311/templates/%s/%s'%(slug,page)
    html='''<!doctype html><html><head><meta charset="utf-8"><style>html,body{margin:0;background:#8a8a8a}iframe{width:390px;height:%dpx;border:0;display:block;margin:0 auto}</style></head><body><iframe src="%s"></iframe></body></html>'''%(H,url)
    open(out,'w').write(html)
def shot(url,out,w=420,h=H):
    subprocess.run(['google-chrome','--headless=new','--disable-gpu','--no-sandbox','--hide-scrollbars',
      '--force-device-scale-factor=1','--window-size=%d,%d'%(w,h),'--virtual-time-budget=3000',
      '--screenshot=%s'%out,url],capture_output=True,text=True)
    return os.path.getsize(out) if os.path.exists(out) else 0
for slug in T:
    for page,tag in PAGES:
        wf='/downloads/bundle/_m/%s-%s.html'%(slug,tag)
        wrap(slug,page,wf)
        out='/downloads/sweep/m390/%s-%s.png'%(slug,tag)
        sz=shot('http://localhost:8311/_m/%s-%s.html'%(slug,tag),out)
        print(slug,tag,sz)
