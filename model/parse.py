import os;HERE=os.path.dirname(os.path.abspath(__file__));WSF=os.environ.get('WSF','forever')
import re,json
S={}
cur=None
def num(k,l,d=0):
    m=re.search(r'\b'+k+r': (-?[\d.e+-]+)',l); return float(m.group(1)) if m else d
for l in open(WSF+'/sim/core/spelldata/spells_auto_gen.go'):
    if l.startswith('\t{ID: '):
        i=int(num('ID',l)); cur=dict(id=i,name=re.search(r'Name: "([^"]*)"',l).group(1),lvl=num('SpellLevel',l),base=num('BaseLevel',l),maxl=num('MaxLevel',l),cast=num('CastTimeMs',l)/1000,cd=max(num('CooldownMs',l),num('CategoryCooldownMs',l))/1000,dur=num('DurationMs',l)/1000,rppm=num('RPPM',l),eff=[],cost=0,pct=0)
        S[i]=cur
    elif l.startswith('\t\t\t{ID: ') and cur:
        cur['eff'].append(dict(t=re.search(r'Type: dbcenums\.(\w+)',l).group(1) if 'Type: dbc' in l else '',a=(re.search(r'Aura: dbcenums\.(\w+)',l) or [0,''])[1],bp=num('BasePoints',l),ppl=num('PPL',l),bl=num('BaseLevel',l),ml=num('MaxLevel',l),sp=num('SPCoef',l),ap=num('APCoef',l),per=num('PeriodMs',l)/1000,misc=num('Misc',l),trg=int(num('TriggerID',l))))
    elif l.startswith('\t\tPowers') and cur:
        cur['cost']=num('Cost',l); cur['pct']=num('CostPct',l)
json.dump(S,open(HERE+'/spells.json','w'))
