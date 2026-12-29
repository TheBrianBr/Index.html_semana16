import numpy as np,cv2
B4=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16.-.47
_c={}
def shade(im,k=1.0):
    h,w=im.shape[:2]; f=im.astype(np.float32); d=np.abs(f-np.array([18,8,18],np.float32)).max(2); ln=(d<27).astype(np.uint8)
    dist=cv2.distanceTransform(1-ln,cv2.DIST_L2,5)
    H=np.zeros((h,w),np.float32)
    for R,g,s in((4,.6,.7),(11,.95,1.4),(30,.20,3.0)):
        q=np.minimum(dist,R); H+=cv2.GaussianBlur(np.sqrt(np.maximum(R*R-(R-q)**2,0)),(0,0),s)*g
    # relevo tambem pelos detalhes de cor
    lum=(f@np.array([.3,.59,.11],np.float32)); H+=cv2.GaussianBlur(lum,(0,0),1.0)*.010
    gx=cv2.Sobel(H,cv2.CV_32F,1,0,ksize=3)/8;gy=cv2.Sobel(H,cv2.CV_32F,0,1,ksize=3)/8
    nz=1/np.sqrt(gx*gx+gy*gy+1); nx=-gx*nz;ny=-gy*nz
    L=(-.52*nx-.62*ny+.59*nz); base=.59; rb=f[...,0]-f[...,2]; sk=((rb>38)&(rb<140)&(f[...,0]>85)&(f[...,0]<250)&(f[...,1]<f[...,0]*.84)&(f[...,1]>f[...,0]*.52)&(f[...,2]<f[...,1]*.92)).astype(np.float32); sk=cv2.GaussianBlur(sk,(0,0),2.0); t=np.clip((L-base)*1.95*k*(1-.58*sk),-1,1)
    sh=np.clip(-t,0,1)[...,None];hi=np.clip(t,0,1)[...,None]
    o=f*(1-sh*(np.array([.58,.68,.42],np.float32)*(1-sk[...,None])+np.array([.40,.54,.54],np.float32)*sk[...,None])); o=o+(np.array([255,240,205],np.float32)-o)*hi*np.array([.50,.46,.34],np.float32)
    sp=np.clip(L-.93,0,1)*14; o+= (np.array([255,252,240],np.float32)-o)*np.clip(sp,0,.7)[...,None]*(1-.75*sk[...,None])*(lum>60)[...,None]
    # luz geral: canto de cima mais claro, embaixo mais escuro
    if (h,w) not in _c:
        Y,X=np.mgrid[0:h,0:w]; v=1.14-.13*(Y/h)-.07*(X/w); r=np.random.default_rng(3).normal(0,1,(h,w)); _c[h,w]=(v.astype(np.float32)[...,None],np.tile(B4,(h//4+1,w//4+1))[:h,:w].astype(np.float32)[...,None],r.astype(np.float32)[...,None])
    v,b,r=_c[h,w]; rim=np.clip(nx*.9+ny*.25-.52,0,1)[...,None]*(1-.5*sk[...,None]); o=o+(np.array([120,150,255],np.float32)-o)*rim*.55; o=o*v+cv2.GaussianBlur(r,(0,0),.7)[...,None]*7.0
    # sombra projetada do contorno
    s=cv2.GaussianBlur(np.roll(np.roll(ln,3,0),2,1).astype(np.float32),(0,0),1.6)[...,None]; o*=1-.34*s
    o=np.where(ln[...,None]>0,np.array([22,9,26],np.float32),o)
    g_=o@np.array([.3,.59,.11],np.float32); o=g_[...,None]+(o-g_[...,None])*1.16; x_=np.clip(o/255.,0,1); o=255*(x_*.55+(x_*x_*(3-2*x_))*.45)
    return o,b
def dith(o,b,lut,amp=30):
    q=(o+b*amp).clip(0,255).astype(np.uint8); return lut[(q[...,0]>>3).astype(int)*1024+(q[...,1]>>3).astype(int)*32+(q[...,2]>>3)]
def mklut(frs,n=84):
    from PIL import Image
    a=np.hstack([f.clip(0,255).astype(np.uint8) for f in frs]); im=Image.fromarray(a); q=im.quantize(n,kmeans=2,dither=0); pal=np.array(q.getpalette()[:n*3]).reshape(-1,3).astype(float)
    v=np.arange(32)*8+4.; c=np.stack(np.meshgrid(v,v,v,indexing='ij'),-1).reshape(-1,3); return pal[(((c[:,None]-pal[None])**2)*np.array([.3,.59,.11])).sum(2).argmin(1)].astype(np.uint8)
