import os;HERE=os.path.dirname(os.path.abspath(__file__));WSF=os.environ.get('WSF','forever')
import re,json,math,statistics as st,collections
f=os.environ['CLASSICDB']
want={'quest_template','creature','creature_loot_template','gameobject','creature_questrelation','creature_involvedrelation','creature_template','gameobject_loot_template','gameobject_template','gameobject_questrelation','gameobject_involvedrelation'}
def split(s):
    out=[];i=0;n=len(s)
    while i<n:
        if s[i]!='(':i+=1;continue
        i+=1;row=[];cur=''
        while True:
            c=s[i]
            if c=="'":
                i+=1;b=[]
                while s[i]!="'" or s[i+1]=="'":
                    if s[i]=='\\':b.append(s[i+1]);i+=2;continue
                    if s[i]=="'":i+=1
                    b.append(s[i]);i+=1
                i+=1;cur=''.join(b);continue
            if c in ',)':
                row.append(cur);cur='';i+=1
                if c==')':break
                continue
            cur+=c;i+=1
        out.append(row)
    return out
cols={};T=collections.defaultdict(list);ct=None
buf=None
for l in open(f,encoding='utf8',errors='replace'):
    m=re.match(r'CREATE TABLE `(\w+)`',l)
    if m:ct=m[1];cols[ct]=[];continue
    if ct and l.startswith('  `'):cols[ct].append(re.match(r'  `([^`]+)`',l)[1]);continue
    if l.startswith(')'):ct=None
    m=re.match(r'INSERT INTO `(\w+)`[^V]*VALUES',l)
    if m:buf=m[1] if m[1] in want else None;tx=l[m.end():]
    elif buf:tx=l
    else:continue
    if buf:
        T.setdefault('_'+buf,[]).append(tx)
        if l.rstrip().endswith(';'):T[buf]+=split(''.join(T.pop('_'+buf)));buf=None
def D(t):return [dict(zip(cols[t],r)) for r in T[t]]
print({k:len(v) for k,v in T.items()})
F=float
sp=collections.defaultdict(list)
for r in D('creature'):sp[int(r['id'])].append((int(r['map']),F(r['position_x']),F(r['position_y'])))
gp=collections.defaultdict(list)
for r in D('gameobject'):gp[int(r['id'])].append((int(r['map']),F(r['position_x']),F(r['position_y'])))
CT={int(r['Entry' if 'Entry' in r else 'entry']):r for r in D('creature_template')}
lootid={}
for e,r in CT.items():lootid.setdefault(int(r.get('LootId',0)),[]).append(e)
drop=collections.defaultdict(list)
for r in D('creature_loot_template'):
    for e in lootid.get(int(r['entry']),[]):
        if int(r['item'])>0 and int(r['mincountOrRef'])>0:drop[int(r['item'])].append((e,F(r['ChanceOrQuestChance'])))
gl=collections.defaultdict(list);GT={}
for r in D('gameobject_template'):
    if r.get('type')=='3':gl[int(r['data1'])].append(int(r['entry']))
gd=collections.defaultdict(list)
for r in D('gameobject_loot_template'):
    for g in gl.get(int(r['entry']),[]):gd[int(r['item'])].append((g,abs(F(r['ChanceOrQuestChance']))))
giv=collections.defaultdict(list);end=collections.defaultdict(list)
for t,d,p in(('creature_questrelation',giv,sp),('creature_involvedrelation',end,sp),('gameobject_questrelation',giv,gp),('gameobject_involvedrelation',end,gp)):
    for r in D(t):d[int(r['quest'])]+=p.get(int(r['id']),[])[:1]
near=lambda p,L:min([math.dist(p[1:],q[1:]) for q in L if q[0]==p[0]],default=None)
Q=[]
for q in D('quest_template'):
    lv=int(q['QuestLevel']);ml=int(q['MinLevel'])
    if not 12<=lv<=60 or int(q['Type'] or 0) in(1,81,41,62) or int(q['RequiredClasses']) or int(q['RequiredSkill']) or int(q['SpecialFlags'])&1:continue
    rr=int(q['RequiredRaces'])
    if rr and not rr&(2|16|32|128):continue
    K=[];O=[];kl=0;ob=0;pts=[];dbl=0;unk=0;grp=0
    for i in'1234':
        c=int(q['ReqCreatureOrGOId'+i]);n=int(q['ReqCreatureOrGOCount'+i])
        if c>0 and n:
            if int(q['ReqSpellCast'+i]):ob+=n
            else:kl+=n
            pts.append(sp.get(c,[]));
            if int(CT.get(c,{}).get('Rank',0) or 0) in(1,2,3):grp=1
        elif c<0:ob+=n;pts.append(gp.get(-c,[]))
        it=int(q['ReqItemId'+i]);n=int(q['ReqItemCount'+i])
        if it and n and it!=int(q['SrcItemId']):
            a=[(e,ch) for e,ch in drop.get(it,[]) if sp.get(e)]
            b=gd.get(it,[]) or []
            a2=[(e,abs(ch)) for e,ch in a if abs(ch)>=3]
            if b and max(x[1] for x in b)>20:ob+=n;pts.append(sum([gp.get(g,[]) for g,_ in b],[]))
            elif a2:
                ch=sorted(x[1] for x in a2);m=ch[len(ch)//2];kl+=n/(m/100);pts.append(sum([sp[e] for e,_ in a2],[]))
                if all(int(CT[e].get('Rank',0)) in(1,2,3) for e,_ in a2):grp=1
            else:unk=1
    if grp or unk:continue
    g=giv.get(int(q['entry']),[]);e=end.get(int(q['entry']),[])
    d=None
    if g and e:
        d=0;p=g[0];ok=1
        for P in pts:
            x=near(p,P)
            if x is None:continue
            d+=x;p=min([z for z in P if z[0]==p[0]],key=lambda z:math.dist(z[1:],p[1:]))
        x=near(p,e);d=d+x if x is not None else None
    
    z=int(q['ZoneOrSort'])
    if z>0 and g and e and kl<=80 and int(q['RewMoneyMaxLevel'])>0 and 'Needs' not in q['Title'] and 'War Effort' not in q['Title'] and z not in(1377,):
        P2=[]
        for P in pts:
            P=[x for x in P if x[0]==g[0][0]]
            if P:P2.append(min(P,key=lambda x:math.dist(x[1:],g[0][1:])))
        same=e[0][0]==g[0][0]
        Q.append(dict(lv=lv,k=kl,o=ob,xp=int(q['RewMoneyMaxLevel'])/.6,z=z,g=g[0],e=e[0],p=P2,same=same,t=q['Title']))
json.dump(Q,open(HERE+'/../data/quests.json','w'))
