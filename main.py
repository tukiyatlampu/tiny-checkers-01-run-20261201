import json,os,urllib.request as q
U=os.getenv("MAKEFUN_ENV_URL")
ND=[0];AB=[0];TT={};N=12000;G=10**5;KV=175
ST=[-1]*128;JU=[-1]*128
AD=(0,0,2,4,7,11,16,0);MP=[0]*32;KP=[0]*32
for y in range(32):
 r=y//4;f=(y%4)*2+r%2
 for d,(a,b) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  c=r+a;e=f+b
  if 0<=c<8 and 0<=e<8:ST[y*4+d]=c*4+(e>>1)
  c=r+2*a;e=f+2*b
  if 0<=c<8 and 0<=e<8:JU[y*4+d]=c*4+(e>>1)
 m=AD[r]+(3 if 2<=r<=5 and 2<=f<=5 else 0)-(1 if f in(0,7) else 0)
 if r==0:m+=8 if f in(2,6) else 4 if f==4 else 0
 MP[y]=m;KP[y]=3*(min(f,7-f)+min(r,7-r))-6
MP=tuple(MP);KP=tuple(KP)
DR=((0,1),(2,3),(0,3))
def ap(a,b,m,c):
 if(m,c)not in zip(a,b):a.append(m);b.append(c)
def jp(ms,cs,sd,q,kg,o,t,k,s):
 a=0;d0,d1=DR[2 if kg else sd]
 for d in range(d0,d1+1):
  ln=JU[q*4+d]
  if ln<0 or o>>ln&1:continue
  md=ST[q*4+d]
  if not t>>md&1:continue
  a=1;u=k|1<<md
  if not kg and((sd==0 and ln>=28)or(sd and ln<4)):ms.append(s|ln<<5|1024);cs.append(u)
  else:jp(ms,cs,sd,ln,kg,o&~(1<<md),t&~(1<<md),u,s)
 if not a and k:ap(ms,cs,s|q<<5,k)
def gen(B,W,K,sd):
 us=B if sd==0 else W;th=W if sd==0 else B;oc=B|W;ms=[];cs=[]
 b=us
 while b:
  l=b&-b;y=l.bit_length()-1;b^=l;jp(ms,cs,sd,y,K>>y&1,oc&~(1<<y),th,0,y)
 if ms:return ms,cs
 b=us
 while b:
  l=b&-b;y=l.bit_length()-1;b^=l;kg=K>>y&1
  d0,d1=DR[2 if kg else sd]
  for d in range(d0,d1+1):
   t=ST[y*4+d]
   if t>=0 and not oc>>t&1:ms.append(y|t<<5|(1024 if not kg and((sd==0 and t>=28)or(sd and t<4)) else 0));cs.append(0)
 return ms,cs
def ev(B,W,K):
 m=p=0
 for X,S in((B,1),(W,-1)):
  b=X
  while b:
   l=b&-b;y=l.bit_length()-1;b^=l;z=y if S>0 else 31-y
   if K>>y&1:m+=S*KV;p+=S*KP[z]
   else:m+=S*100;p+=S*MP[z]
 return m+p+m*(24-(B|W).bit_count())//96
def mk(B,W,K,sd,m,c):
 f=m&31;t=m>>5&31;v=(1<<f)^(1<<t);u=K&~c
 n=u^v if K>>f&1 else u|(1<<t) if m>>10&1 else u
 return(B^v,W&~c,n)if sd==0 else(B&~c,W^v,n)
def neg(B,W,K,sd,qt,dp,al,be,pl):
 ND[0]+=1
 if ND[0]>N:AB[0]=1;return 0
 if qt>=40:return 0
 ms,cs=gen(B,W,K,sd)
 if not ms:return -G+pl
 cap=cs[0]!=0
 if dp<=0 and not cap:
  s=ev(B,W,K);return s if sd==0 else -s
 key=B|W<<32|K<<64|sd<<96|qt<<97
 e=TT.get(key)
 if e and e[0]>=dp:
  s=e[1]
  if e[2]==0 or(e[2]==1 and s>=be)or(e[2]==2 and s<=al):return s
 pk=e[3] if e else -1
 n=len(ms);sc=[0]*n
 for i in range(n):
  m=ms[i];c=cs[i]
  if m|(c<<11)==pk:sc[i]=1<<30
  elif c:sc[i]=(1<<29)+c.bit_count()*16+(c&K).bit_count()*8+(16 if m>>10&1 else 0)
  elif m>>10&1:sc[i]=1<<28
  else:sc[i]=0
 od=sorted(range(n),key=sc.__getitem__,reverse=True)
 a0=al;bs=-G-1;bm=ms[od[0]];bc=cs[od[0]]
 for i in od:
  m=ms[i];c=cs[i]
  nB,nW,nK=mk(B,W,K,sd,m,c)
  s=-neg(nB,nW,nK,sd^1,0 if c else qt+1,dp-1,-be,-al,pl+1)
  if AB[0]:return 0
  if s>bs:bs=s;bm=m;bc=c
  if s>al:al=s
  if al>=be:break
 if abs(bs)<G-200:TT[key]=(dp,bs,2 if bs<=a0 else 1 if bs>=be else 0,bm|(bc<<11))
 if len(TT)>4e5:TT.clear()
 return bs
def search(B,W,K,sd,qt):
 ms,cs=gen(B,W,K,sd)
 if len(ms)==1:return ms[0],cs[0]
 n=len(ms);sc=[0]*n;od=list(range(n));bm=ms[0];bc=cs[0];ND[0]=0
 for d in range(1,65):
  AB[0]=0;al=-G-1
  for i in od:
   m=ms[i];c=cs[i]
   nB,nW,nK=mk(B,W,K,sd,m,c)
   s=-neg(nB,nW,nK,sd^1,0 if c else qt+1,d-1,-G-1,-al,1)
   sc[i]=s
   if AB[0]:break
   if s>al:al=s
  if AB[0]:break
  od.sort(key=sc.__getitem__,reverse=True)
  bm=ms[od[0]];bc=cs[od[0]]
 return bm,bc
def choose(P,L):
 s=P.split();B=W=K=0
 for i,ch in enumerate(s[0]):
  if ch=='b':B|=1<<i
  elif ch=='B':B|=1<<i;K|=1<<i
  elif ch=='w':W|=1<<i
  elif ch=='W':W|=1<<i;K|=1<<i
 sd=0 if s[1]=='b' else 1;qt=int(s[2])
 m,c=search(B,W,K,sd,qt)
 ms,cs=gen(B,W,K,sd)
 for i in range(len(ms)):
  if ms[i]==m and cs[i]==c:return L[i]
 return L[0]
def post(p,b):
 try:
  with q.urlopen(q.Request(U+p,data=json.dumps(b).encode())) as r:return json.load(r)
 except Exception:return {"_err":1}
if __name__=="__main__":
 while True:
  g=post("/game",{})
  if g.get("status")=="done":break
  while g.get("status")=="your_move":
   l=g["legal_moves"];mv=choose(g["position"],l)
   g=post("/move",{"game":g["game"],"move":mv})
   if "_err" in g:g=post("/move",{"game":g["game"],"move":l[0]})
