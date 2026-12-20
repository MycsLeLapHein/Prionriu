import sys; from PIL import Image; import numpy as np
from scipy import ndimage
def key(im,agg=True):
    a=np.asarray(im.convert('RGB')).astype(int); r,g,b=a[...,0],a[...,1],a[...,2]
    gr=np.where(g>(100 if agg else 165),g-np.maximum(r,b),0)
    alpha=np.where(gr>60,0,np.where(gr>25,((60-gr)/35*255),255)).clip(0,255)
    out=np.dstack([r,np.where(gr>25,np.maximum(r,b),g),b,alpha]).astype(np.uint8)
    return out
def cells(arr,cols,rows):
    H,W=arr.shape[:2]; cw,ch=W//cols,H//rows; return {(c,r):arr[r*ch:(r+1)*ch,c*cw:(c+1)*cw] for r in range(rows) for c in range(cols)}
def clean(cell,minarea=250,maxbottom=None):
    a=cell[...,3]>40; lab,n=ndimage.label(ndimage.binary_dilation(a,iterations=6)); out=cell.copy()
    keep=np.zeros_like(a)
    sizes=ndimage.sum(a,lab,range(1,n+1))
    if n==0: return out
    big=max(sizes)
    for k in range(1,n+1):
        m=lab==k; ys,xs=np.where(m&a)
        if len(ys)==0: continue
        if sizes[k-1]<max(minarea,big*.12): continue
        if (ys.max()-ys.min())<45 and (xs.max()-xs.min())>150: continue
        if maxbottom is not None and ys.min()>maxbottom: continue
        keep|=m
    out[...,3]=np.where(keep,out[...,3],0); return out
def trim(c):
    ys,xs=np.where(c[...,3]>40); return c[ys.min():ys.max()+1,xs.min():xs.max()+1]
def pack(frames,H,flip=False,rows=1,cols=4):
    ims=[]
    for f in frames:
        f=trim(f); im=Image.fromarray(f,'RGBA')
        if flip: im=im.transpose(Image.FLIP_LEFT_RIGHT)
        ims.append(im)
    mh=max(i.height for i in ims); s=H/mh; ims=[i.resize((max(1,round(i.width*s)),max(1,round(i.height*s))),Image.LANCZOS) for i in ims]
    cw=max(i.width for i in ims)+16; ch=H+16
    sheet=Image.new('RGBA',(cw*cols,ch*rows),(0,0,0,0))
    for k,i in enumerate(ims):
        c,r=k%cols,k//cols; sheet.paste(i,(c*cw+(cw-i.width)//2,r*ch+ch-8-i.height),i)
    return sheet
def comps(arr,rows,cols,minfrac=.2):
    a=arr[...,3]>40; lab,n=ndimage.label(ndimage.binary_dilation(a,iterations=5))
    info=[]
    for k in range(1,n+1):
        m=lab==k; area=(m&a).sum(); ys,xs=np.where(m); info.append((area,k,ys.min(),ys.max(),xs.min(),xs.max()))
    big=max(i[0] for i in info); info=[i for i in info if i[0]>=big*minfrac]
    H=arr.shape[0]; info.sort(key=lambda i:(int((i[2]+i[3])/2/(H/rows)),(i[4]+i[5])/2))
    out=[]
    for area,k,y0,y1,x0,x1 in info:
        c=arr[y0:y1+1,x0:x1+1].copy(); mk=(lab==k)[y0:y1+1,x0:x1+1]; c[...,3]=np.where(mk,c[...,3],0); out.append(c)
    return out
def cutplank(c):
    c=c.copy(); cnt=(c[...,3]>40).sum(1)
    for y in range(c.shape[0]):
        if cnt[y]>250 and y>c.shape[0]*.6: c[y:,:,3]=0; break
    return c
def key_flood(im,toutes=False):
    a=np.asarray(im.convert('RGB')).astype(int); r,g,b=a[...,0],a[...,1],a[...,2]
    gr=g-np.maximum(r,b); like=(g>165)&(gr>70)
    lab,n=ndimage.label(like); edge=set(lab[0,:])|set(lab[-1,:])|set(lab[:,0])|set(lab[:,-1]); edge.discard(0)
    bg=np.isin(lab,list(edge))|(like if toutes else False); near=ndimage.binary_dilation(bg,iterations=2)&~bg
    alpha=np.where(bg,0,255).astype(np.uint8)
    fr=near&(gr>20); g2=np.where(fr,np.maximum(r,b),g)
    return np.dstack([r,g2,b,alpha]).astype(np.uint8)
