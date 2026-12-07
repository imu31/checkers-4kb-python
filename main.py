import json,os,sys,urllib.request
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
F="abcdefgh"
def S(r,f):return r*4+(f-(r&1))//2
Q=[[] for _ in range(32)];C=[[] for _ in range(32)];M2=[[-1]*32 for _ in range(32)]
for i in range(32):
 r=i>>2;f=(i&3)*2+(r&1)
 for dr in(-1,1):
  for df in(-1,1):
   r2=r+dr;f2=f+df
   if 0<=r2<8 and 0<=f2<8 and not (r2+f2)&1:
    j=S(r2,f2);Q[i].append(j)
    r3=r+2*dr;f3=f+2*df
    if 0<=r3<8 and 0<=f3<8 and not (r3+f3)&1:
     k=S(r3,f3);C[i].append((k,j));M2[i][k]=j
M=[100+(i>>2)*6+(3 if 2<=((i&3)*2+((i>>2)&1))<=5 else 0)+(4 if (i>>2)==0 else 0) for i in range(32)]
G=[200+(4 if 2<=(i>>2)<=5 else 0)+(2 if 2<=((i&3)*2+((i>>2)&1))<=5 else 0) for i in range(32)]
def ev(b,M=M,G=G):
 s=0
 for i,x in enumerate(b):
  if x==1:s+=M[i]
  elif x==2:s+=G[i]
  elif x==-1:s-=M[31-i]
  elif x==-2:s-=G[31-i]
 return s
def jm(b,i,x,s,p,o,C=C):
 for k,m in C[i]:
  if abs(x)==1 and (k>>2)-(i>>2)!=(2 if x==1 else -2):continue
  if b[k]==0 and b[m]*s<0:
   y=b[m];b[m]=0;b[i]=0
   n=2 if x==1 and (k>>2)==7 else -2 if x==-1 and (k>>2)==0 else x
   b[k]=n
   if n!=x:o.append(p+(k,))
   else:
    z=len(o);jm(b,k,n,s,p+(k,),o)
    if len(o)==z:o.append(p+(k,))
   b[k]=0;b[m]=y;b[i]=x
def gen(b,s,C=C,Q=Q,jm=jm):
 o=[]
 for i,x in enumerate(b):
  if x*s>0:
   for k,m in C[i]:
    if b[k]==0 and b[m]*s<0:jm(b,i,x,s,(i,),o);break
 if o:return o
 for i,x in enumerate(b):
  if x*s>0:
   r=i>>2
   for j in Q[i]:
    if b[j]==0 and (abs(x)==2 or (s>0 and (j>>2)>r) or (s<0 and (j>>2)<r)):o.append((i,j))
 return o
def ap(b,m,M2=M2):
 c=b[:];x=c[m[0]];c[m[0]]=0
 for a,z in zip(m,m[1:]):
  d=M2[a][z]
  if d>=0:c[d]=0
 z=m[-1]
 if x==1 and (z>>2)==7:x=2
 elif x==-1 and (z>>2)==0:x=-2
 c[z]=x
 return c
T={};H=[[0]*32 for _ in range(32)];KL=[[None,None] for _ in range(64)]
N=0;BD=20000
class A(Exception):pass
def srch(b,s,d,al,be,pl,T=T,H=H,KL=KL):
 global N
 N+=1
 if N>BD:raise A
 k=(tuple(b),s);e=T.get(k);bm=None
 if e and e[0]>=d:
  sc,fl,bm=e[1],e[2],e[3]
  if fl==0:return sc
  if fl==1 and sc>al:al=sc
  elif fl==2 and sc<be:be=sc
  if al>=be:return sc
 mv=gen(b,s)
 if not mv:return -99999+pl
 if d<=0:
  cp=[m for m in mv if len(m)>2 or (m[1]>>2)-(m[0]>>2) in (2,-2)]
  if not cp:return s*ev(b)
  mv=cp
 ao=al
 if bm and bm in mv:mv.remove(bm);mv.insert(0,bm)
 mv.sort(key=lambda m:(-len(m),-H[m[0]][m[-1]]))
 bs=-999999;bb=None
 for m in mv:
  sc=-srch(ap(b,m),-s,d-1,-be,-al,pl+1)
  if sc>bs:bs=sc;bb=m
  if bs>al:al=bs
  if al>=be:break
 if bs<=ao:T[k]=(d,bs,2,bb)
 elif bs>=be:T[k]=(d,bs,1,bb)
 else:T[k]=(d,bs,0,bb)
 if bb and al>=be:
  KL[pl][1]=KL[pl][0];KL[pl][0]=bb;H[bb[0]][bb[-1]]+=d*d
 return bs
def root(b,s,mv):
 global N,BD
 if len(mv)==1:return mv[0]
 n=sum(map(bool,b));BD=2000 if n>16 else 4500 if n>8 else 8000
 N=0;best=mv[0]
 for d in range(1,13):
  try:
   o=mv[:]
   if best in o:o.remove(best);o.insert(0,best)
   bs=-999999;bb=None
   for m in o:
    sc=-srch(ap(b,m),-s,d-1,-999999,999999,1)
    if sc>bs:bs=sc;bb=m
   best=bb
  except A:break
 return best
def nm(m):return "".join(F[(i&3)*2+((i>>2)&1)]+str((i>>2)+1) for i in m)
def ps(p):
 f=p.split();b=[0]*32;D={'.':0,'b':1,'B':2,'w':-1,'W':-2}
 for i,c in enumerate(f[0]):b[i]=D[c]
 return b,1 if f[1]=='b' else -1
def post(p,y):
 q=urllib.request.Request(U+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 try:
  with urllib.request.urlopen(q) as r:return json.load(r)
 except urllib.error.HTTPError as e:sys.exit(f"{p}: HTTP {e.code}")
def main():
 while True:
  g=post("/game",{});T.clear()
  if g["status"]=="done":break
  while g["status"]=="your_move":
   b,s=ps(g["position"])
   mv=gen(b,s)
   if not mv:
    lm=g["legal_moves"][0]
    mv=[tuple((lambda r,f:r*4+(f-(r&1))//2)(int(lm[i+1])-1,ord(lm[i])-97) for i in range(0,len(lm),2))]
   g=post("/move",{"game":g["game"],"move":nm(root(b,s,mv))})
  print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
 print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
if __name__=="__main__":main()
