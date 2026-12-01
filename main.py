import json,os,urllib.request
U=os.environ["MAKEFUN_ENV_URL"]
N=12000
S=[[-1]*4 for _ in range(32)]
J=[[(-1,-1)]*4 for _ in range(32)]
M=[];K=[]
for q in range(32):
 r=q>>2;f=(q&3)*2+(q>>2&1);v=[0,0,2,4,7,11,16,0][r]
 if 2<=r<=5 and 2<=f<=5:v+=3
 v-=f in(0,7)
 if r==0:v+=8*(f in(2,6))+4*(f==4)
 M.append(v);K.append(3*(min(f,7-f)+min(r,7-r))-6)
 for d,(a,b) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:
   w=x*4+(y>>1);S[q][d]=w
   if 0<=x+a<8 and 0<=y+b<8:J[q][d]=(w,(x+a)*4+((y+b)>>1))
def n(s):return chr(97+(s&3)*2+(s>>2&1))+str((s>>2)+1)
def P(p):
 s,d,q=p.split();B=[0]*4
 for i,ch in enumerate(s):
  if ch!='.':B['bBwW'.index(ch)]|=1<<i
 return *B,0 if d=='b' else 1,int(q)
D=((0,1),(2,3))
def B(x):
 while x:
  l=x&-x;x^=l;yield l.bit_length()-1
def G(bm,bk,wm,wk,sd):
 if sd:bm,bk,wm,wk=wm,wk,bm,bk
 o=bm|bk|wm|wk;C=[]
 def f(b0,k0,w0,W0,o,sq,pa,kg,cv):
  fd=False
  for d in range(4) if kg else D[sd]:
   m,l=J[sq][d]
   if l>=0 and(w0|W0)>>m&1 and ~o>>l&1:
    fd=True
    nw,nW=w0&~(1<<m),W0&~(1<<m)
    cr=not kg and(l>=28 if sd==0 else l<4)
    nb=b0&~(1<<sq)|(0 if kg or cr else 1<<l)
    nk=(k0&~(1<<sq) if kg else k0)|(1<<l if kg or cr else 0)
    v=cv+(3 if(W0>>m)&1 else 1)
    C.append((pa+(l,),(nb,nk,nw,nW),v))if cr else f(nb,nk,nw,nW,nb|nk|nw|nW,l,pa+(l,),kg,v)
  if not fd and len(pa)>1:C.append((pa,(b0,k0,w0,W0),cv))
 for sq in B(bm|bk):f(bm,bk,wm,wk,o,sq,(sq,),(bk>>sq)&1,0)
 if C:return [(p,b[2:]+b[:2] if sd else b,v) for p,b,v in C],True
 t=[]
 for sq in B(bm|bk):
  kg=(bk>>sq)&1
  for d in range(4) if kg else D[sd]:
   l2=S[sq][d]
   if l2>=0 and ~o>>l2&1:
    cr=not kg and(l2>=28 if sd==0 else l2<4)
    nb=(bm&~(1<<sq)|(0 if kg or cr else 1<<l2),(bk&~(1<<sq) if kg else bk)|(1<<l2 if kg or cr else 0),wm,wk)
    t.append(((sq,l2),nb,0))
 return [(p,b[2:]+b[:2] if sd else b,v) for p,b,v in t],False
def E(bm,bk,wm,wk):
 s=m=0;c=(bm|bk|wm|wk).bit_count()
 for b,Q,v in((bm,M,100),(bk,K,130),(wm,M,-100),(wk,K,-130)):
  while b:
   l=b&-b;i=l.bit_length()-1;b^=l;j=31-i if v<0 else i;x=abs(v)+Q[j]
   s+=x if v>0 else-x;m+=v
 return s+int(m*(24-c)/96)
W=10**9;Z=[0];T={};Y=[[None]*2 for _ in range(128)];H=[[0]*1024 for _ in range(2)]
class A(Exception):pass
def R(bm,bk,wm,wk,sd,dp,al,be,q,pl):
 Z[0]+=1
 if Z[0]>N:raise A()
 if q>=40:return 0
 k=bm|bk<<32|wm<<64|wk<<96|sd<<128|q<<129
 e=T.get(k)
 if e and e[0]>=dp and(e[2]==0 or e[2]==1 and e[1]>=be or e[2]==2 and e[1]<=al):return e[1]
 mv,cp=G(bm,bk,wm,wk,sd)
 if not mv:return -100000+pl
 if dp<=0 and not cp:
  v=E(bm,bk,wm,wk)+(2 if sd==0 else-2)*len(mv)
  return v if sd==0 else-v
 def o(m):
  if e and m[0]==e[3]:return 100000
  if cp:return 1000+m[2]*10+len(m[0])
  p=m[0]
  if pl<128 and p in Y[pl]:return 500
  return H[sd][p[0]*32+p[-1]]
 mv.sort(key=o,reverse=True)
 bs=-W;bg=None;a=al;fl=2
 def z(x,y):return -R(*nb,1-sd,dp-1,x,y,nq,pl+1)
 for mi,(pa,nb,cv) in enumerate(mv):
  nq=0 if cp else q+1
  if mi==0 or dp<=1:v=z(-be,-a)
  else:
   v=z(-a-1,-a)
   if v>a and v<be:v=z(-be,-a)
  if v>bs:bs=v;bg=pa
  if v>a:a=v
  if a>=be:
   if not cp and pl<128:
    if Y[pl][0]!=pa:Y[pl][1]=Y[pl][0];Y[pl][0]=pa
    H[sd][pa[0]*32+pa[-1]]+=dp*dp
   fl=1;break
 else:fl=2 if bs<=al else 0
 if len(T)>600000:T.clear()
 T[k]=(dp,bs,fl,bg)
 return bs
def C(ps,lg):
 bm,bk,wm,wk,sd,q=P(ps)
 mv,cp=G(bm,bk,wm,wk,sd)
 if not mv:return lg[0]
 if len(mv)==1:return ''.join(n(s) for s in mv[0][0])
 Z[0]=0;bs=mv[0][0]
 try:
  for d in range(1,30):
   mv.insert(0,mv.pop([m[0] for m in mv].index(bs)))
   al=bb=-W;be=W;cu=None
   for pa,nb,cv in mv:
    nq=0 if cp else q+1
    v=-R(*nb,1-sd,d-1,-be,-al,nq,1)
    if v>bb:bb=v;cu=pa
    if v>al:al=v
   if cu:bs=cu
   if bb>90000:break
 except A:pass
 r=''.join(n(s) for s in bs)
 return r if r in lg else lg[0]
def O(p,b):
 with urllib.request.urlopen(U+p,json.dumps(b).encode()) as s:return json.load(s)
while True:
 g=O("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":g=O("/move",{"game":g["game"],"move":C(g["position"],g["legal_moves"])})
