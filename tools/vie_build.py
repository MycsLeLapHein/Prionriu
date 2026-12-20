import sys; sys.path.insert(0,'tools'); from vie_pack import *
import os; out='/home/user/prionriu/assets/vie'; os.makedirs(out,exist_ok=True)
L=lambda n:key(Image.open(f'/tmp/up/{n}.png'))
# villageois : 5 feuilles 4x2
for n,name in zip([0,1,2,3,4],['villageois','villageois1','villageois2','villageois3','villageois4']):
    cs=cells(key_flood(Image.open(f'/tmp/up/{n}.png')),4,2); fr=[clean(cs[(c,r)]) for r in range(2) for c in range(4)]
    pack(fr,150,rows=2).save(f'{out}/{name}.png')
cs=cells(key_flood(Image.open('/tmp/up/5.png')),3,3); pack([clean(cs[k]) for k in [(0,0),(1,0),(1,1),(2,2)]],70).save(f'{out}/canard.png')
cs=cells(L(7),3,3)
cs=cells(L(7),2,2); pack([clean(cs[k]) for k in [(0,0),(1,0),(0,1),(1,1)]],110,flip=True).save(f'{out}/renard.png')
cs=cells(L(8),3,2) if False else None
fr=comps(L(8),3,3); print(len(fr)); pack([fr[k] for k in [1,4,7,5]],110).save(f'{out}/oiseau.png')
cs=cells(L(9),3,2); pack([clean(cs[k]) for k in [(1,0),(1,1),(2,0),(2,1)]],90).save(f'{out}/papillon.png')
cl=cells(L(6),3,2)  # lapin
fr=[clean(cl[(0,0)]),clean(cl[(1,0)]),cutplank(clean(cl[(1,1)])),clean(cl[(2,0)])]
pack(fr,100).save(f'{out}/lapin.png')
