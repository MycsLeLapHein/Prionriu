import sys; sys.path.insert(0,'tools'); from pack import *
src='/mnt/user-data/uploads/29ce2344-Generated_Image_December_20__2026_-_10_19PM.jpg'
im=Image.open(src); W,H=im.size; cw,ch=W//8,H//8
arr=key_flood(im,True)
# recolor : brun -> gris chaud clair, en gardant le contour sombre
rgb=arr[...,:3].astype(float); L=(rgb*[.3,.59,.11]).sum(2)
t=np.clip((L-35)/(175-35),0,1)[...,None]
dark=np.array([58,52,48.]); light=np.array([236,232,224.])
arr[...,:3]=(dark+(light-dark)*t).astype(np.uint8)
out='/home/user/prionriu/assets/vie'
for name,row,HH in [('fumee',0,140),('fumee1',3,95),('fumee2',4,140)]:
    cells=[arr[row*ch:(row+1)*ch,k*cw:(k+1)*cw] for k in range(8)]
    # boîte englobante commune (base ancrée en bas, centre = milieu de la boîte)
    ys=[];xs=[]
    for c in cells:
        yy,xx=np.where(c[...,3]>40)
        if len(yy): ys+= [yy.min(),yy.max()]; xs+=[xx.min(),xx.max()]
    y0,y1,x0,x1=min(ys),max(ys),min(xs),max(xs)
    fr=[Image.fromarray(c[y0:y1+1,x0:x1+1],'RGBA') for c in cells]
    s=HH/(y1-y0+1); fw,fh=round((x1-x0+1)*s),HH
    sheet=Image.new('RGBA',(fw*8,140),(0,0,0,0))
    for k,f in enumerate(fr): sheet.paste(f.resize((fw,fh),Image.LANCZOS),(k*fw,140-fh))
    sheet.save(f'{out}/{name}.png'); print(name,sheet.size)
