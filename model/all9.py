import model as M, run as R, final as F, json
from gear import gear
S=M.S;db=M.db;LV=(20,30,40,50,58)
M.B60.update(rog=(80,130,35,50,0),war=(120,80,30,45,0),sha=(88,52,87,100,1520),lock=(45,50,110,115,1373))
rk=lambda ids,L:M.rank(ids,L)
def dm(ids,L,sp=0,n=None):
    s=rk(ids,L)
    if not s:return None
    b,c=M.dmg(s,L,n);return b+c*sp,s
WBv=lambda wb:(140,80,.10,.05,1.15) if wb else (0,0,0,0,1)
def loop(HP,step):pass
def sim(HP,actions,passive,dt=.1,tmax=90,start=0):
    """actions: list of (name,cond(t,hp,st),time,dmg(t,hp,st),effect(st)) greedy; passive(t,st)->dmg per dt"""
    t=0;busy=start;st=dict(m=0,cd={},r=0);pend=0
    while HP>0 and t<tmax:
        if pend and t>=pend[0]-1e-9:
            a=pend[1];HP-=a['d'](t,HP,st);a.get('fx',lambda s,t:None)(st,t);st['m']+=a.get('m',0);pend=0
            if HP<=0:break
        if t>=busy-1e-9:
            for a in actions:
                if a['ok'](t,HP,st) and t>=st['cd'].get(a['n'],0)-1e-9:
                    ct=a['ct'];busy=t+max(ct,a.get('gcd',1.5));pend=(t+ct,a);st['cd'][a['n']]=t+a.get('cd',0)
                    if ct==0: HP-=a['d'](t,HP,st);a.get('fx',lambda s,t:None)(st,t);st['m']+=a.get('m',0);pend=0
                    break
        HP-=passive(t,st,dt);t+=dt
    return t,st['m']
def casterstats(c,k,L,staff,wb):
    b=M.base(c,L);g=gear(k,L);w=WBv(wb)
    sp=g.get('SP',0)+g.get({'shadow':'shadow','frost':'frost'}[k],0)*(1 if c in('priest','lock','mage') else 0)+M.ENCH_SP+staff+w[1]
    i=b[2]+g.get('Int',0);return sp,.05+i/6000+w[2],b[4]+15*i,b[3]+g.get('Spi',0),b
def lock(L,HP,wb,spec):
    sp,c,pool,spi,b=casterstats('lock','shadow',L,65,wb);p=M.pts(L);cd=M.CR[L][2]
    sm=1+(.10 if p>=30 else .02*max(0,p-20)) if spec=='affl' else 1
    ruin=2.0 if spec!='affl' and p>=26 else 1.5;x=.97*sm;hc=1+c*(ruin-1)
    SB,s=dm([686,695,705,1088,1106,7641,11659,11660,11661],L,sp);Co,cs=dm([172,6222,6223,7648,11671,11672],L,sp);BA,bs=dm([980,1014,6217,11711,11712,11713],L,sp)
    CT={20:(95,.9,.429),}
    demon=.698*cd*.7+ (3*L+6+.17*sp)/14
    pd=demon*M.arm(L)*1.05*.95*(1.10 if spec=='demo' else 1)*(1.15 if wb else 1)
    la,_=dm([7814,7815,7816,11778,11779],L,.1*sp+(L if spec=='demo' and p>=20 else 0));pd+=la/12
    A=[];wr=spec=='affl' and p>=31
    dot=lambda st,t,k:st.get(k,-99)
    A.append(dict(n='BA',ok=lambda t,h,st:'ba' not in st and h>HP*.5,ct=0,d=lambda *a:0,fx=lambda s,t:s.update(ba=t),m=bs['cost']))
    A.append(dict(n='Co',ok=lambda t,h,st:'co' not in st and h>HP*.4,ct=0 if p>=5 else 2,d=lambda *a:0,fx=lambda s,t:s.update(co=t),m=cs['cost']))
    if spec=='dest':
        im,ims=dm([348,707,1094,2941,11665,11667],L,sp,1);it,_=M.dmg(ims,L,0);it+=.13*sp
        A[0]['ok']=A[1]['ok']=lambda *a:False
        A.append(dict(n='Im',ok=lambda t,h,st:'im' not in st,ct=1.5,d=lambda *a:im*x*hc,fx=lambda s,t:s.update(im=t),m=ims['cost']))
        cf,cfs=dm([1293817,1293818,17962,18930,18931],L,sp) or (0,None)
        if cfs:A.append(dict(n='Cf',cd=10,ok=lambda t,h,st:'im' in st,ct=0,d=lambda *a:cf*x*hc,m=cfs['cost']))
    if wr:
        wt=25.2+1.8*max(0,min(L,60)-40)+.2*sp
        A.append(dict(n='Wr',ok=lambda t,h,st:True,ct=3,d=lambda t,h,st:wt*3*x+(Co/3+BA/2)*3*x,m=100))
    else: A.append(dict(n='SB',ok=lambda *a:True,ct=2.5 if p>=5 else 3,d=lambda *a:SB*x*hc*(1.08 if spec!='affl' else 1),m=s['cost']))
    def pas(t,st,dt):
        d=pd*dt if t>2 else 0
        if 'ba' in st:d+=BA/2*x*dt*(.75)
        if 'co' in st:d+=Co/3*x*(1.1)*dt
        if 'im' in st:d+=it/3*x*dt
        return d
    t,m=sim(HP,A,pas);return t,('tap',m,pool,spi)
def arcane(L,HP,wb):
    sp,c,pool,spi,b=casterstats('mage','frost',L,65,wb);p=M.pts(L)
    AB,s=dm([400574,1239696,1239697,1239699],L,sp);x=.97*(1.03 if p>=21 else 1);hc=1+(c+(.06 if p>=12 else 0))*.5
    AM={16:38,24:53,32:75,40:107,48:147,56:193};a=[v for k,v in AM.items() if k<=L][-1]
    A=[dict(n='AB',ok=lambda t,h,st:st.get('k',0)<3,ct=1.5,d=lambda t,h,st:AB*x*hc*(1+0*st.get('k',0)),fx=lambda s,t:s.update(k=s.get('k',0)+1),m=.15*b[4]*1.7),
       dict(n='AM',ok=lambda *z:True,ct=4 if p>=0 else 5,d=lambda *z:(a+.286*sp)*5*x*hc,fx=lambda s,t:s.update(k=0),m=.15*b[4]*2)]
    t,m=sim(HP,A,lambda *z:0);return t,('drink',m,pool,spi)
def balance(L,HP,wb):
    sp,c,pool,spi,b=casterstats('druid','frost',L,65,wb);p=M.pts(L);hc=1+(c+.04*(p>15))*(1.0 if p>=20 else .5)
    W,s=dm([5176,5177,5178,5179,5180,6780,8905,9912],L,sp);SF,q=dm([2912,8949,8950,8951,9875,9876],L,sp);mi=[8921,8924,8925,8926,8927,8928,8929,9833,9834,9835];m1,ms=dm(mi,L,sp,1) if S[mi[0]]['eff'][1]['t']=='E_SCHOOL_DAMAGE' else dm(mi,L,sp,0)
    e=[e for e in ms['eff'] if e['a']=='A_PERIODIC_DAMAGE'][0];d0=[e for e in ms['eff'] if e['t']=='E_SCHOOL_DAMAGE'][0]
    A=[dict(n='SF',cd=99,ok=lambda *z:True,ct=3,d=lambda *z:SF*.97*hc,m=q['cost']),dict(n='MF',cd=12,ok=lambda *z:True,ct=0,d=lambda *z:(d0['bp']+.15*sp)*hc,fx=lambda s,t:s.update(mf=t),m=ms['cost']),
       dict(n='WR',ok=lambda *z:True,ct=1.5,d=lambda *z:W*.97*hc,m=s['cost'])]
    t,m=sim(HP,A,lambda t,st,dt:(e['bp']+.13*sp)/3*dt if 'mf' in st else 0);return t,('drink',m,pool,spi)
LB=[403,529,548,915,943,6041,10391,10392,15207,15208];ES=[8042,8044,8045,8046,10412,10413]
def ele(L,HP,wb):
    sp,c,pool,spi,b=casterstats('sha','frost',L,65,wb);p=M.pts(L);x=.97*(1+.01*min(5,p));hc=1+(c+(.05 if p>=16 else 0))*(1.0 if p>=20 else .5)
    lb,s=dm(LB,L,sp);es,q=dm(ES,L,sp)
    A=[dict(n='LB0',cd=99,ok=lambda *z:True,ct=2.0 if p>=10 else 2.5,d=lambda *z:lb*x*hc,m=s['cost']*.9),dict(n='ES',cd=5,ok=lambda *z:True,ct=0,d=lambda *z:es*x*hc,m=q['cost']*.9),dict(n='LB',ok=lambda *z:True,ct=2.0 if p>=10 else 2.5,d=lambda *z:lb*x*hc,m=s['cost']*.9)]
    t,m=sim(HP,A,lambda *z:0);return t,('shield',m,pool,spi)
def melee(c,L,wb,k='holy'):
    b=M.base(c,L);g=gear(k,L);w=WBv(wb);return b,g,w
def enh(L,HP,wb,en,shock=6):
    b,g,w=melee('sha',L,wb,'cat');p=M.pts(L);wd,sd,nm=M.best(L,slow=3.2,types=M.SHAM);a=M.arm(L)
    ap=2*(b[0]+g.get('Str',0)+28+(25 if en=='cru' else 0))+2*L-20+g.get('AP',0)+w[0]
    c=.05+(b[1]+g.get('Agi',0))/2000+.05+w[3];cm=1+c;dmgm=1+(.10 if p>=26 else 0);fl=1.30**.6 if p>=16 else 1
    h=sd*(wd+ap/14);sp=34+w[1]+(65 if en=='sb' else 0)
    WF={30:46,40:119,50:249};es,q=dm(ES,L,sp)
    pas=0
    sw=h*a*cm*.92*dmgm
    if L>=30:
        v=[v for k,v in WF.items() if k<=L][-1]+7*(L%10 if L<60 else 0);sw+=.2*2*sd*(wd+(ap+v)/14)*a*cm*.95*dmgm*(sd/ (sd))
    else: v=S[8028]['eff'][0];sw+=(v['bp']+v['ppl']*2)/100*sd+.1*sp
    if en=='fiery':sw+=40*6*sd/60*1.15*.95
    spd=sd/(w[4]*fl)
    A=[dict(n='SS',cd=8,ok=lambda *z:p>=31,ct=0,d=lambda *z:sd*wd*a*cm*dmgm*.95+3.3*ap/14*a*cm*.95*dmgm,m=.08*b[4]),dict(n='ES',cd=shock,ok=lambda t,h,st:shock<50 and h>HP*.15 or shock==99 and 'z' not in st and not st.update(z=1),ct=0,d=lambda *z:es*1.03*.97,m=q['cost'])]
    def P(t,st,dt):
        if t>=st.get('nx',0):st['nx']=t+spd;return sw
        return 0
    t,m=sim(HP,A,P);return t,('healm',m,b[4]+15*(b[2]+g.get('Int',0)),b[3])
def rogue(L,HP,wb,en):
    b,g,w=melee('rog',L,wb,'cat');p=M.pts(L);wd,sd,nm=M.best(L,oneh=True);a=M.arm(L)
    ap=b[0]+b[1]+g.get('Str',0)+g.get('Agi',0)+43+(50 if en=='cru' else 0)+2*L-20+g.get('AP',0)+w[0]
    c=.05+(b[1]+g.get('Agi',0))/2000+w[3]+(.05 if p>=36 else 0);cm=1+c
    oh=1.0 if p>=16 else .5;ag=1.30 if p>=26 else 1.0
    ip={20:18,28:28,36:40,44:61,52:85};iv=[v for k,v in ip.items() if k<=L][-1]
    white=(wd+ap/14)*a*cm*.80*w[4]*(1+oh*1.0)*(1+.05*(p>=25))
    pr=(iv*.2*.95*(2*.8/sd*w[4]))+(80*6/60*.95 if en=='fiery' else 0)
    ss,_=(M.dmg(rk([1752,1757,1758,1759,1760,8621,11293,11294],L),L,0)[0],0)
    ssd=(sd*wd+2.4*ap/14+ss)*a*cm*ag*.95+iv*.2
    ev={16:(14,21),24:(22,34),32:(33,50),40:(49,79),48:(75,122),56:(107,168)};e0,e1=[v for k,v in ev.items() if k<=L][-1]
    t=0;E=100;cp=0;H=HP;sh=0
    while H>0 and t<90:
        if L>=24 and t>=sh and E<=85:H-=(sd*(wd+ap/14))*.5*a*cm*.95;E+=(25 if L>=44 else 15)-5;sh=t+10
        elif cp>=3 and E>=35 and (cp==5 or H<ssd*1.8):H-=(e0+e1*cp+.0323*cp*ap)*a*cm*ag*.95;E-=35;cp=0
        elif E>=40:H-=ssd;E-=40;cp+=1
        H-=white+pr;t+=1;E=min(100,E+10)
    return t,('food',0,1,0)
def warr(L,HP,wb,spec,en='fiery'):
    b,g,w=melee('war',L,wb);p=M.pts(L);prot=spec=='prot'
    wd,sd,nm=M.best(L,oneh=prot,slow=0 if prot else 3.2);a=M.arm(L)
    bs={20:21,30:33,40:51,50:78,58:111}[L]+.3*8
    ap=2*(b[0]+g.get('Str',0)+28+(25 if en=='cru' else 0))+3*L-20+g.get('AP',0)+bs+w[0]
    c=.05+(b[1]+g.get('Agi',0))/2000+g.get('Crit',0)/1400+w[3]+(.05 if p>=36 else 0);cm=1+c;ab=1+c*(1.2 if p>=20 else 1)
    wm=1.06 if (p>=20) else 1;dw=.6*c if p>=14 and not prot else 0
    sw=sd*(wd+ap/14)*a*cm*.92*wm+(40*6*sd/60*.95 if en=='fiery' else 0)+dw*sd*(wd+ap/14)*wm*.8
    conv=.0091107836*L*L+3.2256*L+4.265;rs=(3.46 if prot else 4.5)*sd*(1+c)*.92;taken=2.5*.78*M.CR[L][2]/conv+1/3
    if prot:taken+=.5
    n36=(sd*wd+(2.4 if prot else 3.3)*ap/14)
    hs={16:32,24:44,32:58,40:80,48:111,56:138};hsv=[v for k,v in hs.items() if k<=L][-1]
    MS={40:85,48:110,54:135};SL={40:430,48:505,54:580};RV={14:22,24:34,34:48,44:82,54:121};EX={24:(125,3),32:(200,6),40:(325,9),48:(450,12),56:(600,15)}
    pick=lambda d:[v for k,v in d.items() if k<=L][-1]
    t=0;H=HP;r=25;nx=0;gc=0;cd={};spd=sd/w[4]
    while H>0 and t<90:
        if t>=nx:
            nx=t+spd;q=0
            if r>=(45 if p>=31 else 20):q=hsv*a*cm*.95*wm;r-=12
            else:r+=rs
            H-=sw+q
        if t>=gc:
            if p>=31 and not prot and t>=cd.get('ms',0) and r>=30:H-=(n36+pick(MS))*(1.5)*a*ab*.95*wm;r-=30;cd['ms']=t+6;gc=t+1.5
            elif p>=31 and prot and t>=cd.get('ss',0) and r>=20:H-=pick(SL)*a*cm*.95;r-=20;cd['ss']=t+6;gc=t+1.5
            elif prot and t>=cd.get('rv',2) and r>=5:H-=(pick(RV)+.25*ap)*1.6*a*cm*.95;r-=5;cd['rv']=t+5;gc=t+1.5
            elif L>=24 and H<HP*.2 and r>=15 and not prot:
                e=pick(EX);H-=(e[0]+e[1]*(min(100,r)-15))*a*ab*.95*wm;r=0;gc=t+1.5
            elif not prot and t>=cd.get('op',4) and r>=5:H-=.3*(n36+15)*a*ab*wm;r-=5;cd['op']=t+5;gc=t+1.5
            elif t>=cd.get('vr',0):H-=.15*ap*a*cm;cd['vr']=99;gc=t+1.5
        r=min(100,r+taken*.1);t+=.1
    return t,('foodw',0,1,0)
def old(f,kd):
    def g(L,HP,wb):
        r=f(L,wb);return r['t'],(kd,r['mana'],r['pool'],r['spi'])
    return g
D=35;EAT=22;DR=25
def rest(kind,L,t,m,pool,spi):
    dps=R.orig[L][2];hp=R.orig[L][0];cloth=dps*.80;mail=dps*.60
    reg=(6.25+spi/8)
    hit=lambda x,tt:max(0,tt)*x/hp
    if kind=='shadow':return max(0,m-.5*(6.25+2*spi/8)*15)/pool*DR
    if kind=='drink':return max(0,m-0)/pool*DR
    if kind=='shield':return max(0,m-3*.02*pool)/pool*DR+hit(cloth*.8,t-3)*8
    if kind=='tap':return m/(.22*pool)*1.5+m/pool*.6*DR*.6
    if kind=='hunter':return max(0,m-reg*4)/pool*DR
    if kind=='ret':h=hit(mail,t);return h/.3*2.5+max(0,m+h/.3*.12*pool-reg*3)/pool*DR
    if kind=='healm':h=hit(mail,t);return h/.3*2.5+max(0,m+h/.3*.12*pool-.06*pool-reg*2)/pool*DR
    if kind=='cat':h=hit(mail*1.05,t);return h/.3*2.5
    if kind=='food':return hit(mail*1.1,t)*EAT
    if kind=='foodw':return max(0,hit(mail*.95,t)-.06)*EAT
def builds():
    m=M
    return {'Ret Paladin':('ret',old(lambda L,wb:m.ret(L,'sb','soc',wb),'ret')),'Shadow Priest':('x',old(lambda L,wb:m.shadow(L,65,wb),'shadow')),'Feral Cat':('x',old(lambda L,wb:m.cat(L,'cru',wb),'cat')),
    'Balance Druid':('x',balance),'BM Hunter':('x',old(lambda L,wb:m.hunter(L,wb),'hunter')),'Frost Mage':('x',old(lambda L,wb:m.mage(L,65,wb),'drink')),'Arcane Mage':('x',arcane),
    'Affliction Lock':('x',lambda L,H,wb:lock(L,H,wb,'affl')),'Demo Lock':('x',lambda L,H,wb:lock(L,H,wb,'demo')),'Destro Lock':('x',lambda L,H,wb:lock(L,H,wb,'dest')),
    'Ele Shaman':('x',ele),'Enh Shaman':('x',lambda L,H,wb:enh(L,H,wb,'fiery',99)),'Enh spam shock':('x',lambda L,H,wb:enh(L,H,wb,'fiery',6)),
    'Rogue Fiery x2':('x',lambda L,H,wb:rogue(L,H,wb,'fiery')),'Rogue Crusader x2':('x',lambda L,H,wb:rogue(L,H,wb,'cru')),
    'Arms Warrior':('x',lambda L,H,wb:warr(L,H,wb,'arms')),'Prot Warrior':('x',lambda L,H,wb:warr(L,H,wb,'prot'))}
def row(f,mv,L,wb):
    T=Q=0;n=0
    for k in range(80,121,4):
        M.CR[L]=(R.orig[L][0]*k/100,)+R.orig[L][1:]
        t,(kd,m,pool,spi)=f(L,M.CR[L][0],wb);T+=t;Q+=rest(kd,L,t,m,pool,spi);n+=1
    M.CR[L]=R.orig[L];T/=n;Q/=n
    c=T+Q+D/(7*(1.15 if mv=='ret' else 1.08))+1.5;return T,Q,(45+5*L)/c*3.6
def frost_aoe(L,n,wb,up=.75):
    sp,c,pool,spi,b=casterstats('mage','frost',L,65,wb);hc=1+c*1.0
    B,_=dm([1279976,1279977,1279978,1279979,1279980],L,sp);cost={20:320,28:520,36:720,44:935,52:1160};co=[v for k,v in cost.items() if k<=L][-1]
    dps=B*.97*hc*1.06;T=R.orig[L][0]/dps/up;m=T*up/8*co*.85+.05*pool
    return T,m/pool*DR,m/pool
def agg(v):return 1/sum(w/x[2] for w,x in zip(F.W,v))
if __name__=='__main__':
    for wb in(0,1):
        rows=[]
        for k,(mv,f) in builds().items():
            v=[row(f,mv,L,wb) for L in LV];rows.append((agg(v),k,v))
        for n in(4,6,8):
            v=[]
            for L in LV:
                T,q,mm=frost_aoe(L,n,wb);c=(T+q+18)/n;v.append((T/n,q/n,(45+5*L)/c*3.6))
            rows.append((agg(v),'Frost AoE x%d'%n,v))
        v=[]
        for L in LV:
            t,dr,tk,sp=R.prot(L,wb);c=(t+dr+15+tk/R.orig[L][0]/.3*2.5+tk/R.orig[L][0]/.3*.12*DR)/4;v.append((t/4,0,(45+5*L)/c*3.6))
        rows.append((agg(v),'Prot Pala x4',v))
        ref=[a for a,k,v in rows if k=='Ret Paladin'][0] if wb==0 else ref
        print('WB',wb)
        for a,k,v in sorted(rows,reverse=True,key=lambda x:x[0]):print('%-18s %4.0f'%(k,a/ref*100),'  '.join('%4.1f+%3.1f %3.0fk'%x for x in v))
