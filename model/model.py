import os;HERE=os.path.dirname(os.path.abspath(__file__));WSF=os.environ.get('WSF','forever')
import json,re,sys
from gear import gear
S={int(k):v for k,v in json.load(open('spells.json')).items()}
db=json.load(open(WSF+'/assets/database/db.json'))
CR={}
for l in open(WSF+'/sim/core/base_stats_auto_gen.go'):
    m=re.match(r'\s+(\d+):\s+\{Health: ([\d.]+), Armor: ([\d.]+), AutoAttackDps: ([\d.]+)',l)
    if m: CR[int(m[1])]=tuple(map(float,m.groups()[1:]))
def rank(ids,L):
    r=[S[i] for i in ids if S[i]['lvl']<=L]; return r[-1] if r else None
def dmg(s,L,n=None):
    e=[x for x in s['eff'] if 'DAMAGE' in x['t'] or x['a']=='A_PERIODIC_DAMAGE' or 'WEAPON' in x['t']]
    e=e[0] if n is None else s['eff'][n]
    return e['bp']+e['ppl']*max(0,min(L,e['ml'] or L)-e['bl']),e['sp']
B60={'priest':(35,40,120,125,1376),'pal':(105,65,70,75,1512),'mage':(30,35,125,120,1213),'druid':(65,60,100,110,1244),'hunter':(55,125,65,70,1720)}
def base(c,L):
    f=((L-1)/59)**1.1
    s=[20+(x-20)*f for x in B60[c][:4]]; return s+[60+(B60[c][4]-60)*((L-1)/59)**1.25]
def arm(L):
    a=CR[L][1]; return 1-a/(a+400+85*L)
DRUID=(4,6,8);SHAM=(1,4,8)   # weapon types each class can equip: mace, polearm, staff / axe, mace, staff
def best(L,rng=False,oneh=False,slow=0,types=None):
    c=[i for i in db['items'] if i.get('weaponSpeed') and i['id']<288000 and i.get('bindType') in(0,2,None) and i.get('sources') and i.get('reqLvl') and i['reqLvl']<=L and
       ((i.get('type')==14 and i.get('rangedWeaponType') in(1,2,3)) if rng else (i.get('type')==13 and i.get('handType')==(2 if oneh else 4) or oneh and i.get('type')==13 and i.get('handType')==1)) and i['weaponSpeed']>=slow and (types is None or i.get('weaponType') in types)]
    i=max(c,key=lambda i:i['scalingOptions']['0'].get('unroundedDps',0)); return i['scalingOptions']['0']['unroundedDps'],i['weaponSpeed'],i['name']
pts=lambda L:min(51,L-4)   # Talented 5/5
ENCH_SP=16+12+6            # bracer, gloves, neck
WB=dict(ap=140,sp=80,scrit=.10,mcrit=.05,mhaste=1.15)
def cast_fight(HP,acts,t=0,first=()):
    """acts: f(t,state)->(time, dmg, mana, name)"""
def shadow(L,staff=65,wb=0,form=None):
    b=base('priest',L);g=gear('shadow',L); p=pts(L)
    sp=g.get('SP',0)+g.get('shadow',0)+ENCH_SP+staff+(WB['sp'] if wb else 0)
    SF=p>=31 if form is None else form
    dk=min(5,max(0,p-25)); weave=.03 if p>=18 else 0
    crit=.05+(b[2]+g.get('Int',0))/60/100+(.10 if wb else 0); cm=2.0 if SF else 1.5
    mult=(1+.02*dk)*(1.1 if SF else 1)*(1+crit*(cm-1))*(.96+min(5,p)*.0+.03)
    cost=.5 if SF else 1
    MB=rank([8092,8102,8103,8104,8105,8106,10945,10946,10947],L);MF=rank([15407,17311,17312,17313,17314,18807],L);D=rank([1309595,1309633,1309635,1309636],L);PW=rank([589,594,970,992,2767,10892,10893,10894],L)
    HP=CR[L][0];t=0;st=0;mana=0;mbcd=0;dcd=0;dot=None;log=[]
    w=lambda:1+weave*min(5,st)
    def hit(d,sp_): return (d+sp_*sp)*mult*w()
    # opener at 30 yd: Mind Blast cast counts from pull start
    while HP>0 and t<120:
        if dot and False: pass
        a=dmg(D,L) if D else None
        if D and t>=dcd and HP<=hit(*a)*1.0: HP-=hit(*a);t+=.75;mana+=D['cost']*cost;log.append('SWD');break
        if t>=mbcd: 
            t+=1.5;HP-=hit(*dmg(MB,L));mana+=MB['cost']*cost;mbcd=t+5.5+(-1.5 if 0 else 0);st+=1;log.append('MB');continue
        if not dot and HP>CR[L][0]*.55:
            d,c=dmg(PW,L);dot=t;t+=1.5;mana+=PW['cost']*cost;st+=1;log.append('SWP');tick=(d+c*sp);continue
        d,c=dmg(MF,L)
        for k in range(3):
            t+=1;HP-=(d+c*sp)*1.35**k*mult*w();st+=1
            if dot is not None and int((t-dot)/3)>int((t-1-dot)/3): HP-=tick*mult*w()
            if HP<=0:break
        mana+=MF['cost']*cost;log.append('MF')
    return dict(t=t,mana=mana,sp=round(sp),log=log,ap=0,name='',melee=0,pool=b[4]+15*(b[2]+g.get('Int',0)),spi=b[3]+g.get('Spi',0))
def mage(L,staff=65,wb=0):
    b=base('mage',L);g=gear('frost',L);p=pts(L)
    sp=g.get('SP',0)+g.get('frost',0)+ENCH_SP+staff+(WB['sp'] if wb else 0)
    crit=.05+(b[2]+g.get('Int',0))/60/100+(.10 if wb else 0); cm=2.0 if p>=11 else 1.5
    FoF=.15*2 if p>=21 else 0; sh=.5 if p>=24 else 0
    c=min(1,crit+min(.6,FoF)*sh)
    HP=CR[L][0];F=rank([116,205,837,7322,8406,8407,8408,10179,10180,10181],L);FB=rank([2136,2137,2138,8412,8413,10197,10199],L)
    ct=F['cast']-.5;t=0;mana=0;fcd=0;log=[]
    x=lambda s,m:(dmg(s,L)[0]+dmg(s,L)[1]*sp)*m*.97
    while HP>0:
        if x(FB,1+crit*.5)>=HP and t>=fcd: HP=0;t+=.75;mana+=FB['cost'];log.append('FBl');break
        t+=ct;HP-=x(F,1+c*(cm-1))*(1.06 if p>=16 else 1);mana+=F['cost'];log.append('FB')
    return dict(t=t,mana=mana,sp=round(sp),log=log,ap=0,name='',melee=0,pool=b[4]+15*(b[2]+g.get('Int',0)),spi=b[3]+g.get('Spi',0))
def ret(L,ench='sb',seal='soc',wb=0):
    b=base('pal',L);g=gear('holy',L);p=pts(L);w,sd,nm=best(L,slow=3.2)
    st=b[0]+g.get('Str',0)+9+15+4+(100*.25 if ench=='cru' else 0)
    ap=2*st+3*L-20+g.get('AP',0)+(WB['ap'] if wb else 0)
    ap+= {20:25,30:40,40:61,50:83,58:112}[L]  # Blessing of Might (Classic values)
    sp=g.get('SP',0)+16+12+6+(65 if ench=='sb' else 0)+(WB['sp'] if wb else 0)+(.6*(b[2]+g.get('Int',0)) if p>=31 else 0)
    crit=.05+(b[1]+g.get('Agi',0))/20/100+.06+g.get('Crit',0)/14/100+(.05 if wb else 0)
    h=(1.06 if p>=20 else 1)*(1+(.09 if p>=24 else 0))
    a=arm(L);cm=1+crit
    wd=sd*(w+ap/14); wn=sd*w+3.3*ap/14; hs=1.15 if wb else 1
    HS=rank([679,678,1866,680,2495,5569,10332],L)
    def swing():
        d=wd*a*cm*.92
        if seal=='soc': d+=(wd+.29*sp)*.7*cm*(7*sd/60)*.92
        else:
            v=rank([20187,20280,20281,20282,20283,20284,20285,20286],L);x=v['eff'][1];val=x['bp']+x['ppl']*max(0,min(L,x['ml'])-x['bl'])
            d+=(val/100*sd*1.2+.12*sp)*cm*.92
        if ench=='fiery': d+=40*(6*sd/60)*(2.0 if seal=='sor' else 1.7)*.95
        return d*h if ench!='fiery' else d*h
    J=rank([20467,20963,20964,20965],L) if seal=='soc' else rank([20187,20280,20281,20282,20283,20284,20285,20286],L)
    jd=dmg(J,L); jd=((jd[0]/2 if seal=='soc' else jd[0])+jd[1]*sp)*(cm if seal=='soc' else 1.05)*.95*h
    f,c=dmg(HS,L,0); pc=S[HS['id']]['eff'][1]['bp']/100
    hd=(wn+f+c*sp)*pc*cm*.95*h*(1.2 if p>=16 else 1)
    HP=CR[L][0];t=0;nx=0;jc=0;hc=0;log=[]
    while HP>0 and t<120:
        if t>=jc: HP-=jd;jc=t+8;log.append('J')
        if t>=hc: HP-=hd;hc=t+10;log.append('HS')
        if t>=nx: HP-=swing();nx=t+sd/hs;log.append('sw')
        if HP<=0:break
        t=min(nx,jc,hc)
    return dict(t=t,mana=(HS['cost']*log.count('HS')+30)*.9,sp=round(sp),ap=round(ap),log=log,name=nm,melee=1,pool=b[4]+15*(b[2]+g.get('Int',0)),spi=b[3])
def cat(L,ench='cru',wb=0):
    b=base('druid',L);g=gear('cat',L);p=pts(L);w,sd,nm=best(L,types=DRUID)
    st=b[0]+g.get('Str',0)+9+15+4+(25 if ench=='str' else 0)+(100*.25 if ench=='cru' else 0);ag=b[1]+g.get('Agi',0)+5
    ap=2*st+ag+(12+2*(L-6))-20+(1.5*L if p>=21 else 0)+g.get('AP',0)+(WB['ap'] if wb else 0)
    ap+={20:35,30:50,40:70,50:100,58:120}[L]*0
    crit=.05+ag/20/100+(.06 if p>=16 else 0)+(.03 if p>=26 else 0)+(.05 if wb else 0)
    a=arm(L);cm=1+crit;nat=1.10 if p>=46 else 1.0;sf=1.10 if p>=21 else 1;rt=1.15 if p>=26 else 1
    W=w+ap/14;hs=1.15 if wb else 1
    au=W*a*cm*.95*hs*nat+(40*6/60*1.7*.95 if ench=='fiery' else 0)
    CL=rank([1082,3029,5201,9849,9850],L);RK=rank([1822,1823,1824,9904],L);BT={24:(17,70),32:(27,120),40:(40,180),48:(62,250),56:(87,310)}
    HP=CR[L][0];t=0;E=100;cp=0;rake=-99;sc=0;log=[];nt=0
    bt=[v for k,v in BT.items() if k<=L];
    while HP>0 and t<120:
        bl=t-rake<9
        if t>=nt: nt=t+1.0
        cl=(W+CL['eff'][0]['bp'])*1.4*a*cm*.95*sf*nat*(rt if bl else 1)
        if E>=35 and cp>=3 and RK and HP<cl*2.2:
            BITE=(PPR.get(max(k for k in BT if k<=L),60)*cp+bt[-1][0]+.037*cp*ap)*a*cm*.95*nat*(rt if bl else 1);HP-=BITE;E-=35;cp=0;log.append('Bite')
        elif RK and not bl and E>=35 and HP>CR[L][0]*.4:
            HP-=(RK['eff'][0]['bp']+.065*ap)*cm*.95*sf*nat;rake=t;E-=35;cp+=1;log.append('Rake')
        elif E>=(40 if p>=5 else 45): HP-=cl;E-=40;cp+=1;log.append('Claw')
        elif p>=31 and t>=sc: E+=40;sc=t+8;log.append('SP')
        HP-=au
        if RK and bl and int((t+1-rake)/3)>int((t-rake)/3): HP-=(RK['eff'][1]['bp']+.065*ap)*sf*nat
        t+=1;E=min(100,E+10)
    return dict(t=t,mana=0,sp=0,ap=round(ap),log=log,name=nm,melee=1,pool=b[4],spi=b[3])
PPR={}
MULTI=False
def hunter(L,wb=0):
    b=base('hunter',L);g=gear('hunt',L);p=pts(L);w,sd,nm=best(L,rng=True)
    am={20:9.5,30:9.5,40:14.5,50:16.5,58:20}[L]
    hk={20:35,30:50,40:70,50:90,58:110}[L];hm={20:15,30:35,40:60,50:60,58:90}[L]
    ag=b[1]+g.get('Agi',0)+15+9+5+4
    rap=2*L-10+2*ag+g.get('RAP',0)+hk+hm+(WB['ap'] if wb else 0)
    crit=.05+ag/33/100+g.get('Crit',0)/14/100+(.05 if wb else 0);a=arm(L);cm=1+crit;q=1.13
    au=(w+am+rap/14)*q*a*cm*.95*1.02
    AS=rank([3044,14281,14282,14283,14284,14285,14286],L);ar=(AS['eff'][0]['bp']+.105*rap)*cm*.95
    MU=(sd*(w+am)+2.8*rap/14+9)*a*cm*.95
    SS=rank([1978,13549,13550,13551,13552,13553,13554,13555],L);ss=[e for e in SS['eff'] if e['a']=='A_PERIODIC_DAMAGE'][0]['bp']+.05*rap
    cd=CR[L][2];pc=1+crit+.05
    pet=(cd*.7+(cd*4.2+.1*rap)/14)*1.25*1.1*.83*(1+.03*min(5,max(0,p-10)))*a*pc*.95*(1.3 if p>=31 else 1)*hs(wb)
    clw=rank([16827,16828,16829,16830,16831,16832,3010,3009],L)['eff'][0]['bp']+0
    pet+=(clw*1.25*1.1)*a*pc*.4*(1+.03*min(5,max(0,p-10)))
    if p>=36: pet*=1+.5*18/120
    HP=CR[L][0];t=0;log=['pet']
    acd=0;m=0;mc=0;s=0
    HP-=0
    while HP>0 and t<120:
        if t>=acd and L>=6: HP-=ar;acd=t+6;log.append('Arc')
        elif MULTI and t>=mc and L>=18: HP-=MU;mc=t+6;log.append('Multi')
        elif not s: s=1;st=t;log.append('SS')
        HP-=au*1.5
        if t>=3: HP-=pet*1.5
        if s and int((t+1.5-st)/3)>int((t-st)/3): HP-=ss
        t+=1.5
    t+=HP/(au+pet) # remove overshoot
    n=b[4];return dict(t=t,mana=n*(.11*log.count('Arc')+.139*log.count('Multi'))+80,sp=0,ap=round(rap),log=log,name=nm,melee=0,pool=b[4]+15*b[2],spi=b[3])
hs=lambda wb:1.15 if wb else 1
if __name__=='__main__':
    for i in(1328618,22568,22827,22828,22829):
        for l in open(WSF+'/sim/core/spelldata/spells_auto_gen.go'):
            if 'SpellID: %d,'%i in l and 'PointsPerResource' in l:
                PPR[S[i]['lvl']]=float(re.search(r'PointsPerResource: ([\d.]+)',l)[1])
    print('PPR',PPR)
    for wb in(0,1):
        print('WORLD BUFFS' if wb else 'NO WORLD BUFFS')
        for L in(20,30,35,40,50,58):
            if L==35 and False: continue
            R={}
            R['Shadow+65']=shadow(L,65,wb);R['Shadow no65']=shadow(L,0,wb);R['Mage+65']=mage(L,65,wb)
            if L!=35:
                for e in('sb','cru','fiery'):
                    for s in('soc','sor'): R['Ret %s %s'%(e,s)]=ret(L,e,s,wb)
                for e in('cru','fiery','str'): R['Cat '+e]=cat(L,e,wb)
                R['Hunter']=hunter(L,wb)
            for k,r in R.items():
                print(L,'HP%d'%CR[L][0],k.ljust(15),'TTK %.1f'%r['t'],'mana %d/%d'%(r['mana'],r['pool']),'sp',r['sp'],'ap',r['ap'],r['name'],' '.join(r['log'][:12]))
