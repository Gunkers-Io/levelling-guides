"""Ret against Shockadin (21 Holy, Holy Shock) at each level, same rules as model.py. usage: WSF=path/to/forever python3 shockadin.py"""
import model as M,all9 as A,gear as G
from model import *
from functools import lru_cache
HSH={30:(134,160),40:(182,225),48:(258,275),56:(348,325)}
@lru_cache(None)
def gg(L,w):
    o=G.W['holy'];d=dict(o[0]);d[5]=w;d[9]=w;G.W['holy']=(d,o[1]);r=G.gear('holy',L);G.W['holy']=o;return r
bst=lru_cache(None)(lambda L:best(L,slow=3.2))
def pal(L,h,r,shock,ench,wb,w,seal):
    b=base('pal',L);g=gg(L,w);wp,sd,_=bst(L)
    st=(b[0]+g.get('Str',0)+28+(25 if ench=='cru' else 0))*(1+.02*min(5,h));I=b[2]+g.get('Int',0)
    ap=2*st+3*L-20+g.get('AP',0)+(WB['ap'] if wb else 0)+{20:25,30:40,40:61,50:83,58:112}[L]
    sp=g.get('SP',0)+g.get('holy',0)+34+(65 if ench=='sb' else 0)+(WB['sp'] if wb else 0)+.12*max(0,min(5,r-26))*I
    con=.06*min(1,max(0,r-7)/3)
    crit=.05+(b[1]+g.get('Agi',0))/20/100+con+g.get('Crit',0)/14/100+(.05 if wb else 0)
    sc=.035+I/54/100+con+g.get('Crit',0)/14/100+(.10 if wb else 0)
    hm=(1.06 if r>=20 else 1)*(1.09 if r>=24 else 1);seals=1+.03*max(0,min(5,h-5));hit=.99 if h>=17 else .95
    a=arm(L);cm=1+crit;wd=sd*(wp+ap/14);wn=sd*wp+3.3*ap/14
    R7=rank([20187,20280,20281,20282,20283,20284,20285,20286],L)
    if seal=='soc' and r<11:seal='sor'
    d=wd*a*cm*.92
    if seal=='soc':d+=(wd+.29*sp)*.7*cm*(7*sd/60)*.92*seals
    else:
        x=R7['eff'][1];v=x['bp']+x['ppl']*max(0,min(L,x['ml'])-x['bl']);d+=(v/100*sd*1.2+.12*sp)*cm*.92*seals
    if ench=='fiery':d+=40*(6*sd/60)*(2.0 if seal=='sor' else 1.7)*.95
    sw=d*hm
    J=rank([20467,20963,20964,20965],L) if seal=='soc' else R7
    jd=dmg(J,L);jd=((jd[0]/2 if seal=='soc' else jd[0])+jd[1]*sp)*(cm if seal=='soc' else 1+.5*sc)*hit*hm*seals
    S_=rank([679,678,1866,680,2495,5569,10332],L);f,c=dmg(S_,L,0);hd=(wn+f+c*sp)*S[S_['id']]['eff'][1]['bp']/100*cm*.95*hm*(1.2 if r>=16 else 1)
    k=[v for q,v in HSH.items() if q<=L];sh=0
    if shock and h>=21 and k:sh=(k[-1][0]+.429*sp)*(1+.5*min(1,sc+.17))*hit*hm
    HP=M.CR[L][0];t=nx=jc=hc=0;sc_=1.5 if sh else 1e9;n=m=0;jcd=8 if r>=7 else 10
    if sh:HP-=sh;sc_=10;m+=k[-1][1];n+=1     # pull with it at range
    while HP>0 and t<120:
        if t>=jc:HP-=jd;jc=t+jcd
        if t>=hc:HP-=hd;hc=t+10;m+=S_['cost']
        if t>=sc_:HP-=sh;sc_=t+10;m+=k[-1][1]
        if t>=nx:HP-=sw;nx=t+sd/(1.15 if wb else 1)
        if HP<=0:break
        t=min(nx,jc,hc,sc_)
    return t,('ret',(m+30)*(1-.02*min(5,r)),b[4]+15*I,b[3])
def bestrow(L,h,r,shock,wb,enchs=('sb','fiery','cru')):
    return max((A.row(lambda L_,H,wb_:pal(L_,h,r,shock,e,wb_,w,s),'ret',L,wb)+(e,w,s) for e in enchs for w in(.3,1,2,4) for s in('soc','sor')),key=lambda x:x[2])
for wb in(0,1):
  for en in(('sb','fiery','cru'),('fiery',)):
    print('WB',wb,en)
    for L in(20,30,40,50,58):
        p=pts(L);o={}
        o['Ret']=(max(0,p-31),min(p,31),0)
        if p>=21 and L>=30:o['Shock 21/x']=(21,min(p-21,30),1);o['same, shock unused']=(21,min(p-21,30),0)
        r=min(p,20);o['Ret20 then holy']=(min(21,p-r),r+max(0,p-r-21),1)
        o['holy first pre-30']=(min(p,21),max(0,p-21),1)
        print(L,p,'|',' | '.join('%s %d/%d: %.1fk t%.1f rest%.1f %s sp%s %s'%(k,v[0],v[1],x[2],x[0],x[1],x[3],x[4],x[5]) for k,v in o.items() for x in[bestrow(L,*v[:2],v[2],wb,en)]))
