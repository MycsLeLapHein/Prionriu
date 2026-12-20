"""Remplace le drapeau rouge à fleur de lys du château (tous sprites) par un fanion au blason de la commune.
Usage : python3 tools/drapeau_chateau.py   (idempotent seulement sur les sprites d'origine ; ne pas relancer sur des sprites déjà modifiés)"""
import math
from PIL import Image
BLEU=(36,86,170,255); VERT=(52,150,60,255); BLANC=(240,244,236,255); CONTOUR=(24,30,52,255)
def fanion():
    W,H=46,30; im=Image.new("RGBA",(W,H),(0,0,0,0)); px=im.load()
    for x in range(W):
        top=2+round(1.4*math.sin(x/6.5)); bot=top+22
        if x>28:                       # queue d'aronde
            cut=round((x-28)/17*11); top+=cut; bot-=cut
            if top>=bot: continue
        for y in range(top,bot+1):
            u=(x-15)/14.0; v=(y-top)/22.0; c=BLEU
            if x<=28:
                if v>=.32:             # écu : flancs verts en V, pointe blanche
                    if abs(u)>1.0-(v-.32)*1.55 and v<.92: c=VERT
                    elif v>=.82 and abs(u)<.5: c=BLANC
                if v<.32:              # trois croissants blancs sur la bande bleue
                    for cx in (-.62,0,.62):
                        dx=u-cx; dy=v-.15
                        if (dx*14)**2+(dy*22)**2<=9 and (dx*14-1.3)**2+(dy*22)**2>5.5: c=BLANC
            if y in (top,bot) or x in (0,W-1): c=CONTOUR
            px[x,y]=c
    return im
def traite(path,facteur=1.0,sombre=1.0,froid=False):
    a=Image.open(path).convert("RGBA"); p=a.load()
    f=fanion()
    if sombre!=1.0:
        q=f.load()
        for y in range(f.height):
            for x in range(f.width):
                r,g,b,al=q[x,y]
                if al: q[x,y]=(int(r*sombre),int(g*sombre),int(b*sombre*1.05) if b*sombre*1.05<255 else 255,al)
    if facteur!=1.0: f=f.resize((round(f.width*facteur),round(f.height*facteur)),Image.NEAREST)
    x0=round(254*facteur); w=round(48*facteur); h=round(38*facteur)
    for y in range(h):
        for x in range(x0,x0+w):
            if x<a.width: p[x,y]=(0,0,0,0)
    a.alpha_composite(f,(x0,round(3*facteur))); a.save(path)
if __name__=="__main__":
    for s in ("printemps","automne","hiver"): traite(f"assets/saisons/{s}/chateau.png")
    traite("assets/saisons/nuit/chateau.png",sombre=.6)
    traite("assets/batiments/chateau.png",facteur=780/504)
