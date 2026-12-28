import os;HERE=os.path.dirname(os.path.abspath(__file__))
import quest as q, all9 as A
bl=A.builds();P=q.P
sp0=q.speed
def show(tag,names=('Feral Cat','Ret Paladin','Shadow Priest')):
    print(tag,{n:round(q.total(n,bl[n])[0],1) for n in names})
show('base')
# charge the druid the mount cast like everyone else
src=open('quest.py').read().replace(" and 'Cat' not in n else 0"," else 0")
ns={'__name__':'x','__file__':os.path.join(HERE,'quest.py')};exec(compile(src,'q','exec'),ns)
f=lambda n,s=None:(ns.__setitem__('speed',s or sp0),round(ns['total'](n,bl[n])[0],1))[1]
print('druid pays mount cast',f('Feral Cat'))
def nofs(n,a):
    ft,l=sp0(n,a)
    return (7*1.08,l if a>=30 else 7*1.08) if 'Cat' in n else (ft,l)
print('+ no Feral Swiftness',f('Feral Cat',nofs))
def none(n,a):return (7.56,7.56 if a<40 else 11.2)
print('no class speed at all',{n:f(n,none) for n in('Feral Cat','Ret Paladin','Shadow Priest','BM Hunter','Arms Warrior')})
def pack(nm,g,up):
    return {L:((lambda T,qq:((T+g)/nm,qq/nm,1))(*A.frost_aoe(L,nm,False,up)[:2])) for L in(20,30,40,50,58)}
print('grind only hours 20-60')
for n in('Feral Cat','Ret Paladin','Shadow Priest','Arms Warrior','BM Hunter','Frost Mage'):
    print(n,round(sum(q.B[a]/(2000/sum(1/A.row(bl[n][1],bl[n][0],L,False)[2] for L in q.LV[a])) for a in q.B)/1,1))
for m in(4,6,8):
    p=pack(m,35,.5);print('mage AoE',m,round(sum(q.B[a]*sum(sum(p[L][:2])/(45+5*L) for L in q.LV[a])/2/3600 for a in q.B),1))
    p2={L:(p[L][0],p[L][1]-35/7.56-1.5,1) for L in p}
    print('  mage, every quest kill also in packs',round(ns['total']('Frost Mage',('x',p2))[0],1))
print('quest profile',{a:{k:round(v,1) for k,v in r.items()} for a,r in P.items()})
# world buffs everywhere
o=A.row;q.A.row=lambda f,mv,L,wb:o(f,mv,L,True)
print('WB',sorted((round(q.total(n,bl[n])[0],1),n) for n in bl)[:8])
