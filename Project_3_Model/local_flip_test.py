"""Phép thử lật riêng vùng biển (mục 3.8, 3.9 của báo cáo), cùng cách làm với notebook 04_Evaluation.

Chạy từ thư mục gốc:
    python Project_3_Model/local_flip_test.py <weights.pt> <ketqua.csv> <thư mục dataset chứa valid/>
Ví dụ dùng Project_1_Backend/weights/exp2_final_fliplr0.pt. Chạy trên CPU, mất khoảng 7 phút.
"""
import sys,time,cv2,numpy as np,pandas as pd
from pathlib import Path
from ultralytics import YOLO
w,out=sys.argv[1],sys.argv[2]
DATA=Path(sys.argv[3]); m=YOLO(w); names=[m.names[i] for i in range(56)]; idx={n:i for i,n in enumerate(names)}
PAIRS=[("P-103b","P-103c"),("P-123a","P-123b"),("R-301d","R-301e"),("R-302a","R-302b"),("W-201a","W-201b"),("W-202a","W-202b"),("W-203b","W-203c"),("W-207b","W-207c")]
MIRROR={}
for a,b in PAIRS: MIRROR[idx[a]]=idx[b]; MIRROR[idx[b]]=idx[a]
def iou(a,b):
    tl=np.maximum(a[:,None,:2],b[None,:,:2]); br=np.minimum(a[:,None,2:],b[None,:,2:]); i=np.clip(br-tl,0,None).prod(2)
    return i/((a[:,2:]-a[:,:2]).prod(1)[:,None]+(b[:,2:]-b[:,:2]).prod(1)[None]-i+1e-9)
def pred(im):
    r=m.predict(im,imgsz=640,conf=.25,verbose=False,device='cpu')[0]; return r.boxes.xyxy.numpy(),r.boxes.cls.numpy().astype(int)
def match(box,b,c):
    if len(b)==0: return None
    v=iou(np.array([box],float),b)[0]; j=int(v.argmax()); return int(c[j]) if v[j]>=.5 else None
g=[]
for lf in sorted((DATA/'valid/labels').glob('*.txt')):
    for l in lf.read_text().splitlines():
        c,x,y,W,H=l.split()[:5]; g.append((lf.stem,int(c),float(x),float(y),float(W),float(H)))
mir=[t for t in g if t[1] in MIRROR]; ctl=[t for t in g if t[1] not in MIRROR]; rng=np.random.default_rng(0)
ctl=[ctl[i] for i in rng.choice(len(ctl),size=min(1000,len(ctl)),replace=False)]; rows=[];cache={};t0=time.time()
for grp,items in (('đối xứng',mir),('đối chứng',ctl)):
    for s,c,x,y,w_,h_ in items:
        im=cv2.imread(str(DATA/'valid/images'/(s+'.jpg'))); H,W=im.shape[:2]
        box=[max(0,int((x-w_/2)*W)),max(0,int((y-h_/2)*H)),min(W,int((x+w_/2)*W)),min(H,int((y+h_/2)*H))]
        if s not in cache: cache[s]=pred(im)
        if match(box,*cache[s])!=c: continue
        z=im.copy(); x1,y1,x2,y2=box; z[y1:y2,x1:x2]=z[y1:y2,x1:x2][:,::-1]; p=match(box,*pred(z))
        rows.append({'group':grp,'class':names[c],'result':'đổi sang lớp đối xứng' if p==MIRROR.get(c) else 'giữ lớp cũ' if p==c else 'khác / mất'})
d=pd.DataFrame(rows); d.to_csv(out,index=False); print(len(mir),time.time()-t0); print(d.groupby(['group','result']).size())
