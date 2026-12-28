"""Buyable (bind-on-equip) upgrade path per class and slot, from the wowsims/forever item database.
usage: python3 tools/gen_twink.py path/to/forever/assets/database/db.json"""
import json,sys
db=json.load(open(sys.argv[1]))
SLOT={1:'Head',2:'Neck',3:'Shoulder',4:'Back',5:'Chest',6:'Wrist',7:'Hands',8:'Waist',9:'Legs',10:'Feet',11:'Ring',12:'Trinket'}
ST={0:'Strength',1:'Agility',2:'Stamina',3:'Intellect',4:'Healing',5:'Spell Damage',6:'Arcane Damage',7:'Fire Damage',8:'Frost Damage',9:'Holy Damage',10:'Nature Damage',11:'Shadow Damage',13:'Spirit',14:'Attack Power',17:'Hit',18:'Crit',19:'Haste',27:'Armor'}
# weights per point; weapon = per point of damage per second. Drops under these scores never beat an enchanted white item.
CLS={
 'druid':dict(w={0:2.2,14:1,1:1.6,2:.5,18:1.2,17:1},arm=lambda L:2,types=(4,6,8),slow=0,dps=14),
 'paladin':dict(w={0:2.2,14:1,1:.6,2:.5,5:.35,9:.35,18:1.2,17:1},arm=lambda L:4 if L>=40 else 3,types=(1,4,6,9),slow=3.2,dps=14),
 'priest':dict(w={5:1,11:1,3:.3,13:.35,2:.2,18:.6,17:.4},arm=lambda L:1,types=(8,),slow=0,dps=0)}
Z={z['id']:z['name'] for z in db['zones']};N={n['id']:n['name'] for n in db['npcs']}
PROF={1:'Alchemy',2:'Blacksmithing',3:'Enchanting',4:'Engineering',5:'Herbalism',6:'Inscription',7:'Jewelcrafting',8:'Leatherworking',9:'Mining',10:'Skinning',11:'Tailoring'}
# the database has no icon for some items: use a plain one for the slot
ALT={1:'inv_helmet_08',2:'inv_jewelry_necklace_01',3:'inv_shoulder_09',4:'inv_misc_cape_02',5:'inv_chest_leather_09',6:'inv_bracer_13',7:'inv_gauntlets_18',8:'inv_belt_03',9:'inv_pants_06',10:'inv_boots_05',11:'inv_jewelry_ring_03',12:'inv_misc_gem_pearl_05',13:'inv_axe_09',14:'inv_wand_07'}
def icon(i):
    n=i.get('icon') or 'inv_misc_questionmark';return ALT[i['type']] if n=='inv_misc_questionmark' or n.startswith('inv_axe_2h_raidhyjal') else n
def src(i):
    s=[x for x in i['sources'] if not('drop' in x and x['drop'].get('difficulty',0)>=2)]
    if not s:return None
    for x in s:
        if 'crafted' in x:return 'C',PROF.get(x['crafted'].get('profession'),'Crafted')+' (buy it made)'
    for x in s:
        if 'soldBy' in x:v=x['soldBy'];return 'A','Sold by '+v.get('npcName','a vendor')+(', '+Z[v['zoneId']] if v.get('zoneId') in Z else '')
    d=[x['drop'] for x in s if 'drop' in x]
    if not d:return None
    if any(x.get('otherName')=='World Drop' for x in d) or len(d)>3:return 'A','Auction House · world drop'
    x=d[0];w=N.get(x.get('npcId')) or x.get('otherName') or '';return 'A','Auction House · '+' · '.join(y for y in(w,Z.get(x.get('zoneId'),'')) if y)
def ok(i):
    return i.get('bindType')==2 and i.get('phase',1)==1 and i['id']<288000 and i.get('sources') and i.get('reqLvl') and i['reqLvl']<=60 and not i.get('classAllowlist') and i.get('quality',0)>=2
def lines(i,wpn=False):
    s=i['scalingOptions']['0'];o=[]
    if s.get('weaponDamageMin'):o+=[f"{round(s['weaponDamageMin'])} - {round(s['weaponDamageMax'])} Damage, speed {i['weaponSpeed']}",f"({s['unroundedDps']:.1f} damage per second)"]
    for k,v in sorted((int(k),v) for k,v in (s.get('stats') or {}).items()):
        if k==27:o.insert(0,f"{round(v)} Armor")
        elif k in ST:o.append(f"+{round(v)} {ST[k]}"+(' rating' if k in(17,18,19) else ''))
    return o+[f"Requires Level {i['reqLvl']}"]
out={}
for c,p in CLS.items():
    path={}
    def climb(name,cand):
        best=0;L=[]
        for l in range(1,61):
            x=[y for y in cand if y[1]['reqLvl']==l]
            if not x:continue
            v,i=max(x,key=lambda y:y[0])
            if v>best*1.08+.5:
                best=v;t=src(i);L.append([l,i['id'],i['name'],icon(i),i.get('quality',2),t[0],t[1],lines(i)])
        path[name]=L
    for t,n in SLOT.items():
        cd=[]
        for i in db['items']:
            if i.get('type')!=t or not ok(i) or not src(i):continue
            a=i.get('armorType',0)
            if t!=4 and a and a>p['arm'](i['reqLvl']):continue
            v=sum(p['w'].get(int(k),0)*x for k,x in (i['scalingOptions']['0'].get('stats') or {}).items())
            if v>0:cd.append((v,i))
        climb(n,cd)
    cd=[]
    for i in db['items']:
        if i.get('type')!=13 or i.get('handType')!=4 or not ok(i) or not src(i) or i.get('weaponType') not in p['types'] or i['weaponSpeed']<p['slow']:continue
        s=i['scalingOptions']['0'];v=p['dps']*s.get('unroundedDps',0)+sum(p['w'].get(int(k),0)*x for k,x in (s.get('stats') or {}).items())
        if v>0:cd.append((v,i))
    climb('Weapon',cd)
    if c=='priest':
        cd=[(i['scalingOptions']['0'].get('unroundedDps',0),i) for i in db['items'] if i.get('type')==14 and i.get('rangedWeaponType')==5 and ok(i) and src(i)]
        print('wand types',len(cd));climb('Wand',cd)
    out[c]=path
json.dump(out,open('data/twink.json','w'),separators=(',',':'),ensure_ascii=False)
for c in out:
    print('==',c)
    for s,l in out[c].items():print(' ',s,[(x[0],x[2],x[6][:34]) for x in l])
