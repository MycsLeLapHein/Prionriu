"""Drapeau du château : détoure la planche Nano Banana (3 poses sur fond #00FF00) -> assets/batiments/drapeau_chateau.png (3 images côte à côte),
et efface l'ancien drapeau rouge des sprites du château (une seule fois, sur les sprites d'origine).
Usage : python3 tools/drapeau_chateau.py planche.png [--efface]"""
import sys
from PIL import Image
CLOTH_W=46          # largeur visée du tissu, en pixels du sprite 504 px
def detoure(src):
    a=Image.open(src).convert("RGBA"); p=a.load()
    for y in range(a.height):
        for x in range(a.width):
            r,g,b,_=p[x,y]
            if g>170 and r<130 and b<130 and g>r+80 and g>b+80: p[x,y]=(0,0,0,0)
            elif g>r+60 and g>b+60 and g>200: p[x,y]=(r,min(g,170),b,120)   # frange
    return a
def planche(src,out):
    a=detoure(src); W=a.width//3; frames=[a.crop((i*W,0,(i+1)*W,a.height)) for i in range(3)]
    boxes=[f.getbbox() for f in frames]
    x0=[b[0] for b in boxes]; top=min(b[1] for b in boxes)
    cw=max(b[2]-b[0] for b in boxes); bot=top+int(cw*1.0)       # on garde le drapeau + un tronçon de hampe
    fr=[f.crop((b[0],top,b[0]+cw,bot)) for f,b in zip(frames,boxes)]
    k=CLOTH_W/cw; w=round(cw*k); h=round((bot-top)*k)
    sheet=Image.new("RGBA",(w*3,h))
    for i,f in enumerate(fr): sheet.paste(f.resize((w,h),Image.LANCZOS),(i*w,0))
    sheet.save(out); print("planche",sheet.size,"frame",w,h)
def efface():
    for path,f in [("assets/saisons/printemps/chateau.png",1),("assets/saisons/automne/chateau.png",1),("assets/saisons/hiver/chateau.png",1),("assets/saisons/nuit/chateau.png",1),("assets/batiments/chateau.png",780/504)]:
        a=Image.open(path).convert("RGBA"); p=a.load()
        for y in range(round(36*f)):
            for x in range(round(246*f),min(a.width,round(304*f))): p[x,y]=(0,0,0,0)
        a.save(path)
if __name__=="__main__":
    planche(sys.argv[1],"assets/batiments/drapeau_chateau.png")
    if "--efface" in sys.argv: efface()
