"""Pull missing icons from a blobless clone of Gethe/wow-ui-textures into data/icons.json (34px JPEG data URIs).
usage: python3 tools/geticons.py path/to/wow-ui-textures"""
import sys,json,subprocess,io,base64,os
from PIL import Image
sys.path.insert(0,'shared');import config
T=sys.argv[1];tw=json.load(open('data/twink.json'));P='data/icons.json';have=json.load(open(P)) if os.path.exists(P) else {}
need={x[3] for c in tw.values() for l in c.values() for x in l}|{w[1] for c in config.C.values() for w in c['white'].values()}|{b[1] for b in config.BUFFS}
L=subprocess.run(['git','-C',T,'ls-tree','-r','--name-only','HEAD','ICONS'],capture_output=True,text=True).stdout.split('\n')
ix={os.path.basename(x).rsplit('.',1)[0].lower():x for x in L if x}
todo=[n for n in sorted(need) if n not in have]
print('missing in repo:',[n for n in todo if n.lower() not in ix])
for n in todo:
    f=ix.get(n.lower())
    if not f:continue
    b=subprocess.run(['git','-C',T,'cat-file','blob','HEAD:'+f],capture_output=True).stdout
    im=Image.open(io.BytesIO(b)).convert('RGB');w=im.width;k=int(w*.07);im=im.crop((k,k,w-k,w-k)).resize((38,38),Image.LANCZOS);o=io.BytesIO();im.save(o,'JPEG',quality=82);have[n]='data:image/jpeg;base64,'+base64.b64encode(o.getvalue()).decode()
json.dump(have,open(P,'w'),separators=(',',':'));print(len(have),'icons')
