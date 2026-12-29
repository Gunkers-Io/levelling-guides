"""Opens every built guide, walks each tab at several levels on desktop and phone, and checks facts that must hold.
usage: python3 tools/check.py [screenshot folder]"""
import sys,os
from playwright.sync_api import sync_playwright
S=sys.argv[1] if len(sys.argv)>1 else None;bad=[]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'])
    for k in('druid','paladin','priest'):
        for w,h,t in((1360,850,'d'),(390,844,'m')):
            pg=b.new_page(viewport={'width':w,'height':h});er=[];pg.on('pageerror',lambda e:er.append(str(e)))
            pg.goto('file://'+os.path.abspath(f'site/{k}.html'));pg.wait_for_timeout(900)
            V=pg.eval_on_selector_all('section.view','a=>a.map(x=>x.dataset.v)')
            for L in(1,20,35,60) if t=='d' else(20,):
                for _ in range(60):
                    cur=int(pg.inner_text('#lvTop'))
                    if cur==L:break
                    pg.evaluate("d=>document.getElementById(d).click()",'lvUp' if cur<L else 'lvDn')
                for v in V:
                    pg.evaluate("v=>document.querySelector(`.rail [data-go=${v}]`).click()",v);pg.wait_for_timeout(350 if S else 60)
                    x=pg.evaluate("()=>[document.documentElement.scrollWidth,[...document.querySelectorAll('.view.on img')].filter(i=>i.offsetParent&&i.complete&&!i.naturalWidth).length,/undefined|NaN|\\{[LTR][:}\\d]/.test(document.querySelector('.view.on').innerText)]")
                    if x[0]>w or x[1] or x[2]:bad.append((k,t,L,v,x))
                    if S:pg.screenshot(path=f'{S}/{k}-{t}-{L}-{v}.png')
                    if v=='gear':
                        pg.evaluate("()=>document.querySelector('[data-twm=self]').click()");pg.wait_for_timeout(60)
                        if pg.evaluate("()=>document.documentElement.scrollWidth")>w:bad.append((k,t,L,'self gear wide'))
                        if S:pg.screenshot(path=f'{S}/{k}-{t}-{L}-gearself.png')
                        pg.evaluate("()=>document.querySelector('[data-twm=twink]').click()")
            if not pg.evaluate("()=>!!document.querySelector('.h3d')"):bad.append((k,t,'no 3D figure'))
            if k=='priest' and t=='d' and 'Shadowform at 35' not in pg.evaluate("()=>document.getElementById('hTags').textContent"):bad.append('Shadowform not at 35')
            if k=='paladin' and t=='d' and 'Seal of Command at 17' not in pg.evaluate("()=>document.getElementById('hTags').textContent"):bad.append('Seal of Command not at 17')
            if pg.evaluate("()=>/Modelled hours/.test(document.body.textContent)"):bad.append((k,'comparison still there'))
            if er:bad.append((k,t,er[:3]))
            pg.close()
print('\n'.join(map(str,bad)) or 'all checks passed');sys.exit(bool(bad))
