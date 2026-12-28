import os;HERE=os.path.dirname(os.path.abspath(__file__));WSF=os.environ.get('WSF','forever')
import model as M,re
from gear import gear
S=M.S
for i in(1328618,22568,22827,22828,22829):
    for l in open(WSF+'/sim/core/spelldata/spells_auto_gen.go'):
        if 'SpellID: %d,'%i in l and 'PointsPerResource' in l: M.PPR[int(S[i]['lvl'])]=float(re.search(r'PointsPerResource: ([\d.]+)',l)[1])
orig=dict(M.CR)
def avg(f,L):
    n=0;T=mn=0;r=None
    for k in range(80,121,1):
        M.CR[L]=(orig[L][0]*k/100,)+orig[L][1:]
        r=f();T+=r['t'];mn+=r['mana'];n+=1
    M.CR[L]=orig[L];r=dict(r);r['t']=T/n;r['mana']=mn/n;return r
D=35;LOOT=1.5
DRINK=25
def cyc(kind,r,L):
    sp=7*1.08
    gap=D/(7*(1.15 if kind=='ret' else 1.08))+LOOT
    t=r['t']+gap
    if kind=='shadow': reg=.5*(6.25+2*r['spi']/8)*15; d=max(0,r['mana']-reg)/r['pool']*DRINK
    elif kind=='mage': d=max(0,r['mana'])/r['pool']*DRINK
    elif kind=='hunter': d=max(0,r['mana']-(6.25+r['spi']/8)*4)/(r['pool']+15*20)*DRINK
    elif kind=='ret': d=r['t']*M.CR[L][2]*.62/(10*M.CR[L][2]*4)*2.5  # Holy Light time for damage taken
    elif kind=='cat': d=r['t']*M.CR[L][2]*.68/(10*M.CR[L][2]*4)*3.0
    return t+d,d
def hunter_eco(L,wb):  # no Multi-Shot on single quest mobs
    return M.hunter(L,wb)
def prot(L,wb=0):
    b=M.base('pal',L);g=gear('frost',L);p=M.pts(L);w,sd,nm=M.best(L,oneh=True)
    sp=.6*(g.get('SP',0))+34+30+(80 if wb else 0);ap=2*(b[0]+20)+3*L-20+(140 if wb else 0);HP=orig[L][0];a=M.arm(L);cm=1.12
    lv=lambda ids:M.rank(ids,L)
    C=lv([1280345,1280346,1280347,1280348]);cons=(C['eff'][0]['bp']+C['eff'][1]['bp']+.042*sp)*1.05
    H=lv([20925,20927,20928]);hsd=(H['eff'][1]['bp']+.065*sp) if H else 0
    x=lv([20187,20280,20281,20282,20283,20284,20285,20286])['eff'][1];v=x['bp']+x['ppl']*max(0,min(L,x['ml'])-x['bl'])
    seal=v/100*sd*.85+.1*sp
    HS=lv([679,678,1866,680,2495,5569,10332]);hp=S[HS['id']]['eff'][1]['bp']/100
    hs=((sd*w+2.4*ap/14)+M.dmg(HS,L,0)[0]+.429*sp)*hp*cm*.95
    aura={20:5,30:8,40:12,50:16,58:20}[L]
    t=0;hpool=[HP]*4;dt=.5
    while any(h>0 for h in hpool) and t<300:
        n=sum(h>0 for h in hpool);tgt=next(i for i,h in enumerate(hpool) if h>0)
        att=n/2.0
        bl=att*.45;charged=min(bl,.4) if H else 0
        single=((sd*(w+ap/14)*a*cm+seal)*.95)/sd*(1+min(1.0,(.4*bl*sd if p>=31 else 0)))+hs/(6 if p>=36 else 10)+(hsd/6 if p>=36 else 0)+{20:45,30:75,40:120,50:170,58:230}[L]/8
        for i,h in enumerate(hpool):
            if h>0: hpool[i]-=(cons+aura/2.0+charged*hsd/n)*dt+(single*dt if i==tgt else 0)
        t+=dt
    cost={20:135,30:235,40:320,50:435,58:435}[L]/8*.9+(H['cost']/10 if H else 0)
    pool=b[4]+15*(b[2]+30);back=.04*pool/3*.8 if p>=18 else 0
    net=max(0,cost-back)*t;dr=net/pool*DRINK
    taken=orig[L][2]*4*.5*.86*t*.62
    return t,dr,taken,sp
if __name__=='__main__':
    W={20:.10,30:.14,40:.24,50:.31,58:.21}
    for wb in(0,1):
        print('\n== world buffs',bool(wb)); tot={}
        for L in(20,30,40,50,58):
            xp=45+5*L
            C={'Shadow +65':('shadow',lambda:M.shadow(L,65,wb)),'Shadow no +65':('shadow',lambda:M.shadow(L,0,wb)),'Frost Mage +65':('mage',lambda:M.mage(L,65,wb)),
             'Ret Crusader':('ret',lambda:M.ret(L,'cru','soc',wb)),'Ret Spellblast':('ret',lambda:M.ret(L,'sb','soc',wb)),'Ret Fiery':('ret',lambda:M.ret(L,'fiery','soc',wb)),'Ret Fiery SoR':('ret',lambda:M.ret(L,'fiery','sor',wb)),'Ret SB SoR':('ret',lambda:M.ret(L,'sb','sor',wb)),'Ret none':('ret',lambda:M.ret(L,'none','soc',wb)),
             'Cat Crusader':('cat',lambda:M.cat(L,'cru',wb)),'Cat Fiery':('cat',lambda:M.cat(L,'fiery',wb)),'Cat none':('cat',lambda:M.cat(L,'none',wb)),'BM Hunter':('hunter',lambda:M.hunter(L,wb))}
            for k,(kd,f) in C.items():
                r=avg(f,L);c,d=cyc(kd,r,L);tot.setdefault(k,[]).append((r['t'],d,c,xp/c*3600))
            t,dr,tk,sp=prot(L,wb);c=(t+dr+20+tk/(10*orig[L][2]*4)*2.5)/4
            tot.setdefault('Prot AoE x4',[]).append((t/4,dr/4,c,xp/c*3600));print('prot',L,'pack %.0fs drink %.0f taken %.0f mobdps %.0f'%(t,dr,tk,orig[L][2]))
        print('%-16s'%'','   '.join('L%d TTK/rest/xph'%L for L in(20,30,40,50,58)),' avg')
        rows=[]
        for k,v in tot.items():
            idx=1/sum(w/x[3] for w,x in zip(W.values(),v));rows.append((idx,k,v))
        for idx,k,v in sorted(rows,reverse=True): print('%-16s'%k,'   '.join('%4.1f/%3.1f/%5.1fk'%(x[0],x[1],x[3]/1000) for x in v),'  %.1fk'%(idx/1000))
