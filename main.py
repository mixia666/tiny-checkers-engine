import json,os,sys,urllib.request,urllib.error
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
MAN=100;KING=300;ADV=6;MATE=100000;NB=25000;QMAX=6
DEPTHS=(2,4,6,8,10,12)
F="abcdefgh"
def nb(i):
 r=i//4;f=(i%4)*2+(r&1);t=[]
 for dr,df in((1,1),(1,-1),(-1,1),(-1,-1)):
  a,b=r+dr,f+df
  t.append(4*a+(b-(a&1))//2 if 0<=a<8 and 0<=b<8 and(a+b)%2==0 else-1)
 return tuple(t)
N=[nb(i)for i in range(32)]
J={}
for i in range(32):
 for k in range(4):
  m=N[i][k]
  if m>=0:
   l=N[m][k]
   if l>=0:J[i,l]=m
SQ={}
for i in range(32):
 r=i//4;SQ[F[(i%4)*2+(r&1)]+str(r+1)]=i
VM=[MAN+ADV*(i//4)for i in range(32)]
VK=[KING+(3 if 8<=i<24 and i%4 in(1,2)else 0)for i in range(32)]
C={'.':0,'b':1,'B':2,'w':-1,'W':-2}
DR=[(0,1,2,3),(2,3),(),(0,1),(0,1,2,3)]
T={}
nn=0
class Ab(Exception):pass
def caps(b,i,p,s,path,out):
 for k in DR[p+2]:
  m=N[i][k]
  if m<0:continue
  l=N[m][k]
  if l>=0 and b[m]*s<0 and b[l]==0:
   c=b[:];c[m]=0;c[i]=0
   q=2*s if(s>0 and l//4==7)or(s<0 and l//4==0)else p
   c[l]=q;n=path+(l,)
   if q!=p:out.append(n)
   else:
    z=len(out);caps(c,l,q,s,n,out)
    if len(out)==z:out.append(n)
def capall(b,s):
 o=[]
 for i,p in enumerate(b):
  if p*s>0:caps(b,i,p,s,(i,),o)
 return o
def gen(b,s):
 o=[];w=[]
 for i,p in enumerate(b):
  if p*s>0:
   caps(b,i,p,s,(i,),o)
   for k in DR[p+2]:
    j=N[i][k]
    if j>=0 and b[j]==0:w.append((i,j))
 return o or w
def has(b,s):
 for i,p in enumerate(b):
  if p*s>0:
   for k in DR[p+2]:
    j=N[i][k]
    if j>=0 and b[j]==0:return 1
 return 0
def ap(b,mv):
 c=b[:];p=c[mv[0]];c[mv[0]]=0
 for a,z in zip(mv,mv[1:]):
  if abs(z//4-a//4)==2:c[J[a,z]]=0
 r=mv[-1]//4
 c[mv[-1]]=2*(1 if p>0 else-1)if(p==1 and r==7)or(p==-1 and r==0)else p
 return c
def ev(b):
 s=0
 for i,p in enumerate(b):
  if p==1:s+=VM[i]
  elif p==2:s+=VK[i]
  elif p==-1:s-=VM[31-i]
  elif p==-2:s-=VK[31-i]
 return s
def qs(b,s,a,be,qd,ms=None):
 global nn;nn+=1
 if nn>NB:raise Ab
 st=ev(b)*s
 if st>=be:return be
 if st>a:a=st
 if qd>=QMAX:return a
 o=capall(b,s)if ms is None else[m for m in ms if abs(m[1]//4-m[0]//4)==2]
 if not o:return-MATE+qd if not has(b,s)else a
 for m in o:
  v=-qs(ap(b,m),-s,-be,-a,qd+1)
  if v>a:a=v
  if a>=be:return be
 return a
def sr(b,s,d,a,be,pl):
 global nn;nn+=1
 if nn>NB:raise Ab
 k=(tuple(b),s);e=T.get(k);bm=None
 if e:
  if e[0]>=d:
   if e[2]==0:return e[1]
   if e[2]==1:a=max(a,e[1])
   elif e[2]==2:be=min(be,e[1])
   if a>=be:return e[1]
  bm=e[3]
 ms=gen(b,s)
 if not ms:return-MATE+pl
 if d==0:return qs(b,s,a,be,0,ms)
 ms.sort(key=lambda m:-(len(m)-1)if abs(m[1]//4-m[0]//4)==2 else 0)
 if bm in ms:ms.remove(bm);ms.insert(0,bm)
 bf=-MATE;ba=a;bo=None
 for m in ms:
  v=-sr(ap(b,m),-s,d-1,-be,-a,pl+1)
  if v>bf:bf=v;bo=m
  if v>a:a=v
  if a>=be:break
 T[k]=(d,bf,1 if bf>=be else 2 if bf<=ba else 0,bo)
 return bf
def choose(pos,legal):
 global nn
 f=pos.split();b=[C[c]for c in f[0]];s=1 if f[1]=='b' else-1
 nn=0;best=legal[0]
 for D in DEPTHS:
  try:
   sc=[]
   for m in legal:
    mv=tuple(SQ[m[i:i+2]]for i in range(0,len(m),2))
    sc.append(-sr(ap(b,mv),-s,D-1,-MATE,MATE,1))
   best=legal[sc.index(max(sc))]
  except Ab:break
 return best
def post(p,bo):
 r=urllib.request.Request(U+p,data=json.dumps(bo).encode(),headers={"content-type":"application/json"})
 try:
  with urllib.request.urlopen(r)as x:return json.load(x)
 except urllib.error.HTTPError as e:sys.exit(f"{p}: HTTP {e.code}")
lg=0
while 1:
 g=post("/game",{})
 if g["status"]=="done":break
 if g["game"]!=lg:T.clear();lg=g["game"]
 while g["status"]=="your_move":
  g=post("/move",{"game":g["game"],"move":choose(g["position"],g["legal_moves"])})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
