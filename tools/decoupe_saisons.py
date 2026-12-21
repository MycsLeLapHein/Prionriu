#!/usr/bin/env python3
"""Découpe les planches saisonnières (art/saisons/*.jpg, fond vert #00FF00) en sprites
assets/saisons/<saison>/<nom>.png et écrit assets/saisons/manifest.json (ancrages).
Usage : python3 tools/decoupe_saisons.py"""
import json, os
import numpy as np
from PIL import Image
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..")
SRC=os.path.join(ROOT,"art/saisons"); OUT=os.path.join(ROOT,"assets/saisons")
TW=252

def cle(im,strict=False):
    a=np.asarray(im.convert("RGB")).astype(np.float32)
    d=np.sqrt((a[...,0]-4)**2+(a[...,1]-252)**2+(a[...,2]-3)**2)
    k=d<75
    # ne garde comme fond que la zone verte reliée au bord
    h,w=k.shape; bg=np.zeros_like(k); bg[0,:]|=k[0,:]; bg[-1,:]|=k[-1,:]; bg[:,0]|=k[:,0]; bg[:,-1]|=k[:,-1]
    while True:
        n=bg.copy(); n[1:]|=bg[:-1]; n[:-1]|=bg[1:]; n[:,1:]|=bg[:,:-1]; n[:,:-1]|=bg[:,1:]; n&=k
        if (n==bg).all(): break
        bg=n
    bg|=d<45                       # vert pur enfermé (trous dans le feuillage)
    # vert enfermé plus large (halo, trous entre les branches) : grands trous -> transparents, petites taches -> comblées par les voisins
    m2=((d<115)|((a[...,1]>175)&(a[...,0]<115)&(a[...,2]<115)))&~bg
    if strict: m2|=(a[...,1]>110)&(a[...,1]>a[...,0]+(25 if strict==2 else 45))&(a[...,1]>a[...,2]+(25 if strict==2 else 45))&~bg   # feuilles d'automne / arbres nus : aucun vert vif légitime
    from collections import deque
    seen=np.zeros_like(m2); fill=np.zeros_like(m2)
    for y0,x0 in zip(*np.where(m2)):
        if seen[y0,x0]: continue
        q=deque([(y0,x0)]); seen[y0,x0]=True; pts=[(y0,x0)]
        while q:
            y,x=q.popleft()
            for yy,xx in ((y+1,x),(y-1,x),(y,x+1),(y,x-1)):
                if 0<=yy<h and 0<=xx<w and m2[yy,xx] and not seen[yy,xx]: seen[yy,xx]=True; q.append((yy,xx)); pts.append((yy,xx))
        if len(pts)>=70:
            for y,x in pts: bg[y,x]=True
        else:
            for y,x in pts: fill[y,x]=True
    for _ in range(3):             # petites taches : moyenne des voisins non verts
        todo=fill.copy()
        if not todo.any(): break
        ok=~fill; acc=np.zeros(a.shape,np.float32); cnt=np.zeros(fill.shape,np.float32)
        for dy,dx in ((1,0),(-1,0),(0,1),(0,-1),(1,1),(-1,-1),(1,-1),(-1,1)):
            sh=np.roll(np.roll(a,dy,0),dx,1); so=np.roll(np.roll(ok&~bg,dy,0),dx,1)
            acc+=sh*so[...,None]; cnt+=so
        got=todo&(cnt>0); a[got]=acc[got]/cnt[got][:,None]; fill=fill&~got
    for _ in range(2):             # liseré vert au bord des zones transparentes
        z=bg.copy(); z[1:]|=bg[:-1]; z[:-1]|=bg[1:]; z[:,1:]|=bg[:,:-1]; z[:,:-1]|=bg[:,1:]
        bg|=z&~bg&(a[...,1]>np.maximum(a[...,0],a[...,2])+35)
    alpha=np.where(bg,0.0,1.0)
    # bord : pixels verts voisins du fond -> alpha progressif
    near=np.zeros_like(bg); near[1:]|=bg[:-1]; near[:-1]|=bg[1:]; near[:,1:]|=bg[:,:-1]; near[:,:-1]|=bg[:,1:]
    soft=np.clip((d-60)/60,0,1); alpha=np.where(near&~bg,np.minimum(1,soft),alpha)
    zone=bg.copy()                  # voisinage (4 px) du fond : là seulement on nettoie le vert
    for _ in range(4):
        z=zone.copy(); z[1:]|=zone[:-1]; z[:-1]|=zone[1:]; z[:,1:]|=zone[:,:-1]; z[:,:-1]|=zone[:,1:]; zone=z
    a2=a.copy(); gr=(a[...,1]>np.maximum(a[...,0],a[...,2])+12)&(d<175)&zone&~bg
    a2[...,1]=np.where(gr,np.maximum(a[...,0],a[...,2]),a[...,1])     # despill
    fum=((d<75)|((a[...,1]>200)&(a[...,0]>105)&(a[...,2]>105)&(a[...,1]>a[...,0]+25)))&zone&~bg            # fumée / reflets : mélange avec le vert -> blanc translucide
    for c in range(3): a2[...,c]=np.where(fum,230,a2[...,c])
    alpha=np.where(fum,np.minimum(alpha,np.clip((255-a[...,0])/120+.25,0,1)*0+0.45),alpha)
    out=np.dstack([a2,alpha*255]).clip(0,255).astype(np.uint8)
    return Image.fromarray(out,"RGBA")

def cellules(im,cols,rows):
    w,h=im.size; cw,ch=w/cols,h/rows
    for r in range(rows):
        for c in range(cols):
            yield im.crop((round(c*cw),round(r*ch),round((c+1)*cw),round((r+1)*ch)))

def rogner(im):
    bb=im.getchannel("A").point(lambda v:255 if v>40 else 0).getbbox(); return im.crop(bb)

MAN={}
def sauver(saison,nom,im,kind,**kw):
    d=os.path.join(OUT,saison); os.makedirs(d,exist_ok=True)
    q=im.quantize(colors=255,method=Image.Quantize.FASTOCTREE,dither=Image.Dither.NONE)
    q.save(os.path.join(d,nom+".png"),optimize=True)
    MAN.setdefault(saison,{})[nom]=dict(kind=kind,w=im.width,h=im.height,**kw)

def pied(im):  # abscisse de la pointe basse (moyenne de la dernière rangée opaque)
    a=np.asarray(im.getchannel("A"))>128; ys=np.where(a.any(1))[0]; xs=np.where(a[max(ys[-1]-3,0):ys[-1]+1].any(0))[0]; return float(xs.mean())

def nature(saison,feuille,noms,cols,rows,echelle,epais,flip=()):
    im=Image.open(os.path.join(SRC,feuille)).convert("RGB")
    for nom,cel in zip(noms,cellules(im,cols,rows)):
        s=rogner(cle(cel,strict=2 if saison=="hiver" else 1 if saison=="automne" else False)); s=s.resize((round(s.width*echelle),round(s.height*echelle)),Image.NEAREST)
        sauver(saison,nom,s,"nat",tx=round(pied(s),1),ty=s.height-1-epais)

def sans_liseré(im):
    """Efface le liseré sombre du bord des tuiles d'herbe (les tuiles se raccordent sans lignes visibles)."""
    a=np.asarray(im).copy(); al=a[...,3]>128
    er=al.copy()
    for _ in range(3): z=er.copy(); z[1:]&=er[:-1]; z[:-1]&=er[1:]; z[:,1:]&=er[:,:-1]; z[:,:-1]&=er[:,1:]; er=z
    ring=al&~er
    lum=a[...,:3].astype(float)@[.3,.59,.11]; med=np.median(lum[er]); col=np.median(a[er][:,:3],axis=0)
    dark=ring&(lum<med*.78)&(a[...,1]>=a[...,0]-6)          # vert foncé, pas le brun de la tranche
    a[dark,:3]=col.astype(np.uint8)
    return Image.fromarray(a,"RGBA")

def sol(saison,feuille,noms,cols,rows,flip=()):
    im=Image.open(os.path.join(SRC,feuille)).convert("RGB")
    for nom,cel in zip(noms,cellules(im,cols,rows)):
        if nom is None: continue
        if isinstance(nom,tuple): nom,fl=nom
        else: fl=False
        s=rogner(cle(cel)); e=TW/s.width; s=s.resize((TW,round(s.height*e)),Image.NEAREST)
        if fl: s=s.transpose(Image.FLIP_LEFT_RIGHT)
        if saison in ("printemps","automne") and nom.startswith("herbe"): s=sans_liseré(s)
        c=Image.new("RGBA",(TW,max(144,s.height)),(0,0,0,0)); c.paste(s,(0,c.height-s.height)); 
        if c.height>144: c=c.crop((0,c.height-144,TW,c.height))
        sauver(saison,nom,c,"sol")

def bat(saison,feuille,noms,cols,rows):
    im=Image.open(os.path.join(SRC,feuille)).convert("RGB")
    for nom,cel in zip(noms,cellules(im,cols,rows)):
        if nom is None: continue
        s=rogner(cle(cel)); e=TW/s.width; s=s.resize((TW,round(s.height*e)),Image.NEAREST)
        if saison=="hiver":  # fumée verdie par la clé : on la rend blanche
            p=np.asarray(s).copy(); m=(p[...,1]>p[...,0]+22)&(p[...,1]>p[...,2]+22)&(p[...,1]>150)&(p[...,3]>0)
            p[m,0]=p[m,1]=p[m,2]=235; p[m,3]=110; s=Image.fromarray(p,"RGBA")
        sauver(saison,nom,s,"bat",yt=round(s.height-81-4))

ARBRES=["chene1","chene2","chene3","chene_dense","pin1","pin2","pin3","pin_dense","jeunes_arbres","souches","tronc","buisson"]
for sai,f in [("hiver","arbres_hiver.jpg"),("automne","arbres_automne.jpg"),("printemps","arbres_printemps.jpg")]:
    nature(sai,f,ARBRES,4,3,1.0,8)
nature("hiver","rochers_hiver.jpg",["roche1","roche2","roche3","roche_falaise","cailloux","eboulis","mine","minerai"],4,2,0.857,0)
sol("hiver","terrain_hiver.jpg",["herbe1","herbe2","herbe3","herbe_fleurie","chemin_a","chemin_b","chemin_coude","chemin_croix","champ","falaise","falaise_coin",None],4,3)
sol("hiver","riviere_hiver.jpg",["droit_a","droit_b","source","gue","coude_1","coude_2","coude_3","coude_4","lac","large","meandre","pont"],4,3)
for sai,noms in [("printemps",["herbe_fleurie","herbe1","herbe2",None,None,None]),("automne",[None,None,None,"herbe_fleurie","herbe1","herbe2"])]:
    sol(sai,"herbe_printemps_automne.jpg",noms,3,2)
# herbe3 = herbe2 retournée
for sai in ("printemps","automne"):  # herbe3 = herbe2 retournée
    im=Image.open(os.path.join(OUT,sai,"herbe2.png")).convert("RGBA").transpose(Image.FLIP_LEFT_RIGHT); sauver(sai,"herbe3",im,"sol")
bat("printemps","champs_4saisons.jpg",["champ_ble",None,None,None],4,1)
bat("automne","champs_4saisons.jpg",[None,None,"champ_ble",None],4,1)
bat("hiver","champs_4saisons.jpg",[None,None,None,"champ_ble"],4,1)
bat("hiver","moulin_pecheur_hiver.jpg",["moulin_eau","pecheur"],2,1)
bat("hiver","maisons_ferme_hiver.jpg",["maison1","maison2","ferme",None,None],5,1)

def composantes(im,dil=6):
    """Objets séparés d'une planche (alpha>40), réduits à 1/2 pour aller vite ; renvoie [(bbox, rognage)]"""
    from collections import deque
    al=np.asarray(im.getchannel("A"))>40; h,w=al.shape
    sm=al[::2,::2]; lab=np.zeros(sm.shape,np.int32); n=0; boxes=[]
    # dilatation pour relier les petits morceaux d'un même bâtiment
    d=sm.copy()
    for _ in range(dil): z=d.copy(); z[1:]|=d[:-1]; z[:-1]|=d[1:]; z[:,1:]|=d[:,:-1]; z[:,:-1]|=d[:,1:]; d=z
    for y0 in range(d.shape[0]):
        for x0 in range(d.shape[1]):
            if d[y0,x0] and not lab[y0,x0]:
                n+=1; q=deque([(y0,x0)]); lab[y0,x0]=n; ys=[y0]; xs=[x0]
                while q:
                    y,x=q.popleft()
                    for yy,xx in ((y+1,x),(y-1,x),(y,x+1),(y,x-1)):
                        if 0<=yy<d.shape[0] and 0<=xx<d.shape[1] and d[yy,xx] and not lab[yy,xx]:
                            lab[yy,xx]=n; q.append((yy,xx)); ys.append(yy); xs.append(xx)
                if len(ys)>1500: boxes.append((min(xs)*2-8,min(ys)*2-8,max(xs)*2+10,max(ys)*2+10,len(ys),n))
    global LAB; LAB=np.kron(lab,np.ones((2,2),np.int32))[:h,:w]
    return boxes

def bat_comp(saison,feuille,noms,mode,largeurs=None,dil=6):
    """mode : 'row' (une rangée, tri par x), 'grid' (2 rangées de 3), 'chat' (grand, haut-droit, bas-droit)"""
    im=cle(Image.open(os.path.join(SRC,feuille)).convert("RGB")); b=composantes(im,dil)
    if mode=="row": b.sort(key=lambda t:t[0])
    elif mode=="grid": b.sort(key=lambda t:((t[1]+t[3])/2>im.height*.5,(t[0]+t[2])/2))
    else:
        b.sort(key=lambda t:-t[4]); g=b[0]; r=sorted(b[1:],key=lambda t:t[1]); b=[g]+r
    assert len(b)==len(noms),(feuille,len(b),noms)
    for nom,bb in zip(noms,b):
        if nom is None: continue
        own=im.copy(); a=np.asarray(own).copy(); a[LAB!=bb[5],3]=0; own=Image.fromarray(a,"RGBA")   # ne garde que cet objet
        s=rogner(own.crop((max(bb[0],0),max(bb[1],0),min(bb[2],im.width),min(bb[3],im.height))))
        W=(largeurs or {}).get(nom,TW); e=W/s.width; s=s.resize((W,round(s.height*e)),Image.NEAREST)
        p=np.asarray(s).copy(); hh=int(s.height*.45)   # fumée verdie par la clé
        m=(p[...,1]>p[...,0]+22)&(p[...,1]>p[...,2]+22)&(p[...,1]>150); m[hh:]=False; m&=p[...,3]>0
        p[m,0]=p[m,1]=p[m,2]=235; p[m,3]=110; s=Image.fromarray(p,"RGBA")
        sauver(saison,nom,s,"bat",yt=round(s.height-(144 if nom=="chateau" else 85*W/TW)))

PROD=["scierie","carriere","entrepot","marche","puits","moulin_vent"]; CHAT=["chateau","chapelle","tour"]; MAIS=["maison1","maison2","ferme","champ_ble","potager"]
LARG={"chateau":504}
for sai in ("hiver","nuit","automne","printemps"):
    bat_comp(sai,f"batiments_{sai}_prod.jpg",PROD,"grid")
    bat_comp(sai,f"batiments_{sai}_chateau.jpg",CHAT,"chat",LARG)
    if sai!="hiver": 
        bat_comp(sai,f"batiments_{sai}_moulin_pecheur.jpg",["moulin_eau","pecheur"],"row",dil=2)
        bat_comp(sai,f"batiments_{sai}_maisons.jpg",MAIS,"row",dil=2)

def chemin_plein(saison,feuille,variantes):
    """Tuiles de chemin 100 % terre (raccord porte -> route) : 3 variantes, ramenées à 252x144."""
    im=cle(Image.open(os.path.join(SRC,feuille)).convert("RGB")); b=composantes(im,2); b.sort(key=lambda t:t[0])
    global LAB
    for n,v in enumerate(variantes,1):
        bb=b[v]; own=im.copy(); a=np.asarray(own).copy(); a[LAB!=bb[5],3]=0; own=Image.fromarray(a,"RGBA")
        s=rogner(own.crop((max(bb[0],0),max(bb[1],0),min(bb[2],im.width),min(bb[3],im.height)))).resize((TW,144),Image.NEAREST)
        sauver(saison,f"chemin_plein{n}",s,"sol")
for sai,f,var in [("ete","chemin_plein_ete.jpg",[0,1,2]),("hiver","chemin_plein_hiver.jpg",[0,1,0]),("printemps","chemin_plein_printemps.jpg",[0,1,0]),("automne","chemin_plein_automne.jpg",[0,1,2])]:
    chemin_plein(sai,f,var)
json.dump(MAN,open(os.path.join(OUT,"manifest.json"),"w"),separators=(",",":"))
print({k:len(v) for k,v in MAN.items()})
