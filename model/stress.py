import all9 as A
LV=A.LV
base={k:A.agg([A.row(f,mv,L,0) for L in LV]) for k,(mv,f) in A.builds().items()}
ref=base['Ret Paladin'];best=max(base.values());print('best single target',round(best/ref*100))
def aoe(n,setup,up,wb=0,lv=LV):
    v=[]
    for L in lv:
        T,q,_=A.frost_aoe(L,n,wb,up);v.append((0,0,(45+5*L)/((T+q+setup)/n)*3.6))
    return A.agg(v)/ref*100
for up in(.75,.5):
    for s in(18,35,60): print('uptime',up,'setup',s,[(n,round(aoe(n,s,up))) for n in(4,5,6,8,10)])
# death every 15 packs costing 4 min
for n in(6,8):
    v=[]
    for L in LV:
        T,q,_=A.frost_aoe(L,n,0,.6);v.append((0,0,(45+5*L)/((T+q+35+240/15)/n)*3.6))
    print('uptime .6, setup 35, death every 15 pulls, x',n,round(A.agg(v)/ref*100))
print('mana per pack / pool',[(L,round(A.frost_aoe(L,8,0)[2],2)) for L in LV])
def rank(tag):
    b={k:A.agg([A.row(f,mv,L,0) for L in LV]) for k,(mv,f) in A.builds().items()};r=b['Ret Paladin'];print(tag,[(k,round(x/r*100)) for k,x in sorted(b.items(),key=lambda z:-z[1])][:8])
rank('base')
for D in(20,60):
    A.D=D;rank('run %d yd'%D)
A.D=35;o=dict(A.R.orig)
for h in(.8,1.25):
    for L in o:A.R.orig[L]=(o[L][0]*h,)+o[L][1:]
    A.M.CR.update(A.R.orig);rank('mob HP x%s'%h)
for L in o:A.R.orig[L]=(o[L][0],o[L][1]*.7,o[L][2])
A.M.CR.update(A.R.orig);rank('mob armour x.7')
A.R.orig.update(o);A.M.CR.update(o)
sv=A.rest;A.rest=lambda *a:0;rank('zero downtime for all');A.rest=sv
