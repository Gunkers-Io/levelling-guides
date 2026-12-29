"""Builds site/<class>.html: one self-contained page per guide. Run tools/bundle.sh first if shared/hero3d.js changed."""
import json,sys,os
sys.path.insert(0,"shared");import config,route
tw=json.load(open('data/twink.json'));ic=json.load(open('data/icons.json'));R=lambda p:open(p,encoding='utf8').read()
css,js,h3=R('shared/twink.css'),R('shared/twink.js'),R('shared/hero3d.min.js').replace('</script','<\\/script')
D=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
for k,c in config.C.items():
    icons=json.load(open(f'guides/{k}/icons.json'));need={x[3] for l in tw[k].values() for x in l}|{w[1] for w in c['white'].values()}|{b[1] for b in c['buffs']}
    for n in sorted(need):
        if n in ic:icons.setdefault(n,ic[n])
    s=R(f'guides/{k}/app.html')
    for a,b in(('%TWINKJS%',js.replace('%TWINK%',D(tw[k])).replace('%CLASSCFG%',D(c))),('%TWINKCSS%',css),('%HERO3D%',h3),('%ICONS%',D(icons)),('%RUN%',D(route.rows(k)))):
        assert s.count(a)==1,(k,a,s.count(a));s=s.replace(a,b)
    n=k.title();m=f'<meta name="claude:search" content="{n} levelling guide for WoW Forever, 1 to 60. Set your level and the talents, rotation, gear, trainer list and route follow it. Shows a fully twinked kit with buyable upgrades and enchants, world buffs, travel speed and the RestedXP dungeon route. Dark fantasy look with a 3D {k} you can turn.">'
    if 'claude:search' not in s:s=s.replace('</title>','</title>\n'+m,1)
    open(f'site/{k}.html','w',encoding='utf8').write(s);print(k,round(len(s)/1024),'KB')
