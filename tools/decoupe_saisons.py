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

def cle(im):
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
        s=rogner(cle(cel)); s=s.resize((round(s.width*echelle),round(s.height*echelle)),Image.NEAREST)
        sauver(saison,nom,s,"nat",tx=round(pied(s),1),ty=s.height-1-epais)

def sol(saison,feuille,noms,cols,rows,flip=()):
    im=Image.open(os.path.join(SRC,feuille)).convert("RGB")
    for nom,cel in zip(noms,cellules(im,cols,rows)):
        if nom is None: continue
        if isinstance(nom,tuple): nom,fl=nom
        else: fl=False
        s=rogner(cle(cel)); e=TW/s.width; s=s.resize((TW,round(s.height*e)),Image.NEAREST)
        if fl: s=s.transpose(Image.FLIP_LEFT_RIGHT)
        c=Image.new("RGBA",(TW,max(144,s.height)),(0,0,0,0)); c.paste(s,(0,c.height-s.height)); 
        if c.height>144: c=c.crop((0,c.height-144,TW,c.height))
        sauver(saison,nom,c,"sol")

def bat(saison,feuille,noms,cols,rows):
    im=Image.open(os.path.join(SRC,feuille)).convert("RGB")
    for nom,cel in zip(noms,cellules(im,cols,rows)):
        if nom is None: continue
        s=rogner(cle(cel)); e=TW/s.width; s=s.resize((TW,round(s.height*e)),Image.NEAREST)
        if saison=="hiver":  # fumée verdie par la clé : on la rend blanche
            p=np.asarray(s).copy(); m=(p[...,1]>p[...,0]+22)&(p[...,1]>p[...,2]+22)&(p[...,1]>150)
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
json.dump(MAN,open(os.path.join(OUT,"manifest.json"),"w"),separators=(",",":"))
print({k:len(v) for k,v in MAN.items()})
