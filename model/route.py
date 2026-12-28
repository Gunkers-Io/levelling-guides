import os;HERE=os.path.dirname(os.path.abspath(__file__));WSF=os.environ.get('WSF','forever')
import json,math,collections,statistics as st
Q=json.load(open(HERE+'/../data/quests.json'));R={}
def tour(b):
    # nearest-neighbour with precedence: giver -> objectives -> hand-in
    todo=[]
    for i,q in enumerate(b):todo.append([i,0])
    stt={i:0 for i in range(len(b))};left={i:len(q['p']) for i,q in enumerate(b)}
    pos=b[0]['g'][1:];legs=[];acts=[('g',i,q['g'][1:]) for i,q in enumerate(b)]
    while acts:
        j=min(range(len(acts)),key=lambda j:math.dist(pos,acts[j][2]));a=acts.pop(j)
        legs.append(math.dist(pos,a[2]));pos=a[2];i=a[1];q=b[i]
        if a[0]=='g':
            acts+=[('p',i,p[1:]) for p in q['p']] or [('e',i,q['e'][1:])]
        elif a[0]=='p':
            left[i]-=1
            if not left[i]:acts.append(('e',i,q['e'][1:]))
    return legs
def bands(N=8):
    out={}
    for a in(20,30,40,50):
        S=[q for q in Q if a<=q['lv']<a+10 and q['same'] and math.dist(q['g'][1:],q['e'][1:])<2500]
        B=collections.defaultdict(list)
        for q in S:B[(q['z'],q['g'][0])].append(q)
        legs=[];n=0;K=O=X=0
        for z,l in B.items():
            l.sort(key=lambda q:q['lv'])
            for i in range(0,len(l),N):
                b=l[i:i+N]
                if len(b)<3:continue
                L=tour(b);legs+=L;n+=len(b)
                K+=sum(q['k'] for q in b);O+=sum(q['o'] for q in b);X+=sum(q['xp'] for q in b)
        out[a]=dict(n=n,kills=K/n,obj=O/n,xp=X/n,yd=sum(legs)/n,long=sum(x>60 for x in legs)/n)
    return out
if __name__=='__main__':
    for N in(4,8,15):
        print('batch',N)
        for a,r in bands(N).items():print(a,{k:round(v,2) for k,v in r.items()})
