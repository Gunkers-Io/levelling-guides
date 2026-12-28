import os;HERE=os.path.dirname(os.path.abspath(__file__));WSF=os.environ.get('WSF','forever')
import json
d=json.load(open(WSF+'/assets/database/db.json'))
N={0:'Str',1:'Agi',2:'Sta',3:'Int',5:'SP',7:'fire',8:'frost',9:'holy',11:'shadow',13:'Spi',14:'AP',15:'RAP',17:'Hit',18:'Crit',19:'Haste'}
SL=[1,2,3,4,5,6,7,8,9,10,11,11,12] # head..legs,feet,finger,finger,trinket
W={'shadow':({5:1,11:1,3:.25,18:.5},1),'frost':({5:1,8:1,3:.25,18:.5},1),'holy':({0:2.2,14:1,5:.3,1:.6,18:1},4),'cat':({0:2.2,14:1,1:1.6,18:1},2),'hunt':({1:2.3,15:1,18:1},3)}
def gear(kind,L):
    w,arm=W[kind]; tot={}
    if kind=='hunt' and L<40: arm=2
    if kind=='holy' and L<40: arm=3
    for sl in sorted(set(SL)):
        n=SL.count(sl)
        c=[]
        for i in d['items']:
            if i.get('type')!=sl or i['id']>=288000 or i.get('bindType') not in(0,2,None) or not i.get('sources') or i.get('reqLvl') is None or i['reqLvl']>L: continue
            if i.get('armorType',0)>arm and sl!=4: continue
            if i.get('classAllowlist'): continue
            st=i['scalingOptions']['0'].get('stats') or {}
            v=sum(w.get(int(k),0)*x for k,x in st.items())
            if v>0: c.append((v,i['name'],i['reqLvl'],st))
        c.sort(key=lambda x:-x[0])
        for x in c[:n]:
            for k,y in x[3].items(): tot[N.get(int(k),k)]=tot.get(N.get(int(k),k),0)+y
    return tot
if __name__=='__main__':
    for k in W:
        for L in(20,30,40,50,58): print(k,L,{a:b for a,b in gear(k,L).items() if a in('Str','Agi','Int','Spi','SP','shadow','frost','holy','AP','RAP','Hit','Crit','Sta')})
    w=[i for i in d['items'] if i.get('type')==14 and i.get('rangedWeaponType')==5 and i.get('bindType') in(0,2,None) and i.get('sources')]
    for L in(20,30,40,50,58):
        c=sorted([i for i in w if i.get('reqLvl',0)<=L],key=lambda i:-i['scalingOptions']['0'].get('unroundedDps',0))[:2]; print('wand',L,[(i['name'],round(i['scalingOptions']['0']['unroundedDps'],1)) for i in c])
