"""Pictures of the three 3D figures for the start page. usage: python3 tools/figures.py"""
import base64,io,os
from PIL import Image
from playwright.sync_api import sync_playwright
js=open('shared/hero3d.min.js').read()
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'])
    for c in('Druid','Paladin','Priest'):
        pg=b.new_page(viewport={'width':1100,'height':1000},reduced_motion='reduce');pg.set_content('<body style="margin:0;background:transparent"><div id="s" style="width:1100px;height:1000px"></div><style>.h3d{width:100%;height:100%;display:block}</style>')
        pg.evaluate(js+';window.H=Hero3D');pg.evaluate("c=>H.mount(c).to(document.getElementById('s'))",c);pg.wait_for_timeout(1500)
        im=Image.open(io.BytesIO(pg.screenshot(omit_background=True)));im=im.crop(im.getbbox());im.thumbnail((900,900));im.save(f'site/img/{c.lower()}.webp',quality=84,method=6);print(c,im.size,os.path.getsize(f'site/img/{c.lower()}.webp')//1024,'KB')
