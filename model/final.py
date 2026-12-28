import model as M,run as R,itertools
src=open('model.py').read()
f=lambda L:(8*L+(0 if L<=28 else 1 if L==29 else 3 if L==30 else 6 if L==31 else 5*(L-30)))*(45+5*L)
sh=lambda a,b:sum(f(L) for L in range(a,b))
LV=(20,30,40,50,58);W=[sh(15,25),sh(25,35),sh(35,45),sh(45,55),sh(55,60)];W=[w/sum(W) for w in W]
def hunt(L,wb,mode):
    # mode: which mana shots are used
    r=dict(M.hunter(L,wb));return r
def build(wb):
    return {'Ret Spellblast':('ret',lambda L:M.ret(L,'sb','soc',wb)),'Ret Crusader':('ret',lambda L:M.ret(L,'cru','soc',wb)),'Ret Fiery':('ret',lambda L:M.ret(L,'fiery','soc',wb)),
     'Shadow +65':('shadow',lambda L:M.shadow(L,65,wb)),'Shadow +65 no mana limit':('free',lambda L:M.shadow(L,65,wb)),'Shadow, no +65':('shadow',lambda L:M.shadow(L,0,wb)),
     'Cat Crusader':('cat',lambda L:M.cat(L,'cru',wb)),'Cat Fiery':('cat',lambda L:M.cat(L,'fiery',wb)),'Frost Mage +65':('mage',lambda L:M.mage(L,65,wb)),'BM Hunter':('hunter',lambda L:M.hunter(L,wb)),'BM Hunter no mana limit':('free',lambda L:M.hunter(L,wb))}
def table(wb,cache={}):
    k0=(wb,tuple(sorted(R.orig.items()))[:1],R.HPK if hasattr(R,'HPK') else 1)
    if k0 not in cache: cache[k0]={k:[R.avg(lambda:g(L),L) for L in LV] for k,(kd,g) in build(wb).items()}
    out={}
    for k,(kd,g) in build(wb).items():
        v=[]
        for L,r in zip(LV,cache[k0][k]):
            c,d=R.cyc(kd if kd!='free' else 'x',r,L) if kd!='free' else (r['t']+R.D/(7*1.08)+R.LOOT,0)
            v.append((r['t'],d,(45+5*L)/c*3.6))
        out[k]=(1/sum(w/x[2] for w,x in zip(W,v)),v)
    v=[]
    for L in LV:
        t,dr,tk,sp=R.prot(L,wb);c=(t+dr+20+tk/(10*R.orig[L][2]*4)*2.5)/4;v.append((t/4,dr/4,(45+5*L)/c*3.6))
    out['Prot 4-packs']=(1/sum(w/x[2] for w,x in zip(W,v)),v);return out
def show(o,ref=None):
    for k,(a,v) in sorted(o.items(),key=lambda x:-x[1][0]): print('%-26s'%k,'  '.join('%4.1fs+%3.1f %4.0fk'%x for x in v),' | %.1fk'%a)
if __name__=='__main__':
    print('XP weights',[round(w,2) for w in W])
    for wb in(0,1): print('\nWB',wb);show(table(wb))
    print('\nSENSITIVITY (no world buffs) top 5')
    for D,DR in((20,25),(50,25),(80,25),(35,15),(35,35)):
        R.D,R.DRINK=D,DR;o=table(0);print('gap',D,'drink',DR,[(k,round(a,1)) for k,(a,v) in sorted(o.items(),key=lambda x:-x[1][0])][:7])
    R.D,R.DRINK=35,25
    base=dict(R.orig)
    for hk in(.8,1.25):
        for L in base: R.orig[L]=(base[L][0]*hk,)+base[L][1:]
        M.CR.update(R.orig);R.HPK=hk;o=table(0);print('mob HP x',hk,[(k,round(a,1)) for k,(a,v) in sorted(o.items(),key=lambda x:-x[1][0])][:7])
    for L in base: R.orig[L]=(base[L][0],base[L][1]*.7,base[L][2])
    M.CR.update(R.orig);R.HPK=9;o=table(0);print('mob armour x0.7',[(k,round(a,1)) for k,(a,v) in sorted(o.items(),key=lambda x:-x[1][0])][:7])
