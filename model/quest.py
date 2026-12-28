import os;HERE=os.path.dirname(os.path.abspath(__file__));WSF=os.environ.get('WSF','forever')
import sys;sys.path[:0]=[HERE]
import all9 as A, route
from route import bands
P=bands(8)
need=lambda L:(8*L+(0 if L<=28 else {29:1,30:3,31:6}.get(L,5*(L-30))))*(45+5*L)
B={a:sum(need(L) for L in range(a,a+10)) for a in(20,30,40,50)}
COV={20:.55,30:.49,40:.51,50:.58}
LV={20:(20,30),30:(30,40),40:(40,50),50:(50,58)}
def speed(n,a):
    """yd/s for long legs (>60yd), mounted from 40; foot speed for short"""
    foot=7*1.08;lng=foot
    if 'Ret' in n or 'Prot Pal' in n:foot=7*1.15;lng=foot
    if a<40:
        if 'Hunter' in n:lng=7*1.3
        if 'Sham' in n:lng=7*1.4
        if 'Cat' in n:lng=7*(1.4 if a>=30 else 1.3);foot=7*1.2
        if 'Balance' in n:lng=7*(1.4 if a>=30 else 1.08)
        if 'Rogue' in n:lng=foot*1.03
        if 'Mage' in n:lng=foot+20/15*.75
    else:
        lng=7*1.6*(1.15 if 'Ret' in n or 'Prot Pal' in n else 1)
        if 'Cat' in n:foot=7*1.3
    return foot,lng
def quest(n,fn,a,tr=1,kl=1,ob=1,cov=1,grind=None):
    p=P[a];l0,l1=LV[a];r=[A.row(fn[1],fn[0],L,False) if callable(fn[1]) else fn[1][L] for L in(l0,l1)]
    kt=sum(x[0] for x in r)/2;rs=sum(x[1] for x in r)/2;kph=2/sum(1/x[2] for x in r)*1000
    ft,lng=speed(n,a);L=a+5;kx=45+5*L
    K=p['kills']*kl;cyc=kt+rs+35/ft+1.5;kph=kx/cyc*3600
    # share of quest travel that is long legs
    travel=p['yd']*tr/lng+(p['long']*3 if a>=40 and 'Cat' not in n else 0)
    guard=.1 if ('Rogue' in n or 'Cat' in n) else .5
    walk=50/(ft*(.8 if guard<.2 else 1))
    fight=guard*(kt+rs)*(.4 if ('Hunter' in n or 'Lock' in n) else 1)
    O=p['obj']*ob
    parts=dict(kill=K*kt,down=K*rs,move=K*(35/ft+1.5),gather=O*(5+walk+fight),travel=travel,talk=15)
    t=sum(parts.values());xp=p['xp']+K*kx+O*guard*kx
    N=COV[a]*cov*B[a]/p['xp'];rem=max(0,B[a]-N*xp);g=grind(a) if grind else kph
    return N*t/3600,rem/g,{k:N*v/3600 for k,v in parts.items()},xp/t*3600
def total(n,fn,**k):
    q=g=0;pp={}
    for a in P:
        x,y,z,_=quest(n,fn,a,**k);q+=x;g+=y
        for i,v in z.items():pp[i]=pp.get(i,0)+v
    return q+g,q,g,pp
if __name__=='__main__':
    bl=A.builds();S={}
    def pack(nm,gath,up):
        d={}
        for L in(20,30,40,50,58):
            T,q,_=A.frost_aoe(L,nm,False,up);d[L]=((T+gath)/nm,q/nm,1)
        return d
    def aoe(d):
        def g(a):
            return 3600*2/sum((d[L][0]+d[L][1])/(45+5*L) for L in LV[a])
        return g
    pp={}
    for L in(20,30,40,50,58):
        t,dr,tk,sp=A.R.prot(L,0);c=(t+dr+tk/A.R.orig[L][0]/.3*2.5+tk/A.R.orig[L][0]/.3*.12*A.DR)/4
        pp[L]=(t/4,c-t/4+15/4-35/(7*1.15)-1.5+0,1)
    bl['Prot Paladin (always x4)']=('ret',pp)
    cases={'base':{},'kills x2':dict(kl=2),'kills x.5':dict(kl=.5),'gather x5':dict(ob=5),'travel x.5':dict(tr=.5),'travel x2':dict(tr=2),'quests only':dict(cov=1.0)}
    for c,k in cases.items():
        R=[]
        for n,fn in bl.items():
            T=total(n,fn,**k)
            if c=='quests only':T=(T[1],)+T[1:]
            R.append((T[0],n,T))
        try:
            fn=bl['Frost Mage']
            for m in(4,6,8):
                if c!='quests only':
                    T=total('Frost Mage',fn,grind=aoe(pack(m,35,.5)),**k);R.append((T[0],'Mage quest + AoE%d fill'%m,T))
        except Exception as e:print('aoe',e)
        R.sort();print('==',c)
        ref=[r[0] for r in R if r[1]=='Ret Paladin'][0]
        for t,n,T in R[:(30 if c=='base' else 9)]:print('%-24s %5.1fh %4.0f  quest %4.1f grind %4.1f '%(n,t,ref/t*100,T[1],T[2]),{i:round(v,1) for i,v in T[3].items()} if c=='base' else '')
