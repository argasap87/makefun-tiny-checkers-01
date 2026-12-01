import json,os,urllib.request as u
U=os.environ["MAKEFUN_ENV_URL"]
R=[i//4 for i in range(32)]
L=[(i%4)*2+(i//4)%2 for i in range(32)]
A=[];S=[]
for i in range(32):
 r,f=R[i],L[i];a=[];b=[]
 for d,g in((1,1),(1,-1),(-1,1),(-1,-1)):
  x,y=r+d,f+g
  if 0<=x<8 and 0<=y<8:
   b.append((x*4+y//2,d));x+=d;y+=g
   if 0<=x<8 and 0<=y<8:a.append((b[-1][0],x*4+y//2,d))
 A.append(a);S.append(b)
M=(1<<64)-1
K=0x9E3779B97F4A7C15
Z=[[(i*97+p*57)*K&M for p in range(5)] for i in range(32)]
Zs=K
Zn=[n*K&M for n in range(41)]
P=(0,2,4,7,10,14,19,26)
C={9:3,10:3,13:6,14:6,17:6,18:6,21:3,22:3}
N=10**9
G=100000
class E:
 def __init__(s):
  s.n=0;s.t={};s.h={};s.x=0;s.b=None
 def mv(s,b,d):
  m=(1,2);e=(3,4)
  if d:m,e=e,m
  c=[]
  for i,p in enumerate(b):
   if p in m:s.jp(b,i,p,e,(i,),(),c)
  if c:return c
  o=[]
  for i,p in enumerate(b):
   if p in m:
    if p in(1,3):
     w=1 if p==1 else -1
     for a,r in S[i]:
      if r==w and b[a]==0:o.append(((i,a),()))
    else:
     for a,r in S[i]:
      if b[a]==0:o.append(((i,a),()))
  return o
 def jp(s,b,q,p,e,h,c,o):
  f=0;w=1 if p==1 else (-1 if p==3 else 0)
  for a,l,r in A[q]:
   if w and r!=w:continue
   if b[a] in e and b[l]==0:
    f=1;v=b[a];b[a]=0;b[q]=0;b[l]=p
    if p in(1,3) and R[l] in(0,7):o.append((h+(l,),c+(a,)))
    else:s.jp(b,l,p,e,h+(l,),c+(a,),o)
    b[l]=0;b[q]=p;b[a]=v
  if not f and c:o.append((h,c))
 def ap(s,b,m,n):
  h,c=m;p=b[h[0]];b[h[0]]=0;d=Z[h[0]][p];q=[]
  for x in c:
   q.append((x,b[x]));d^=Z[x][b[x]];b[x]=0
  w=p in(1,3) and R[h[-1]] in(0,7);t=p+1 if w else p;b[h[-1]]=t;d^=Z[h[-1]][t]
  y=0 if c else min(40,n+1);d^=Zn[n]^Zn[y]
  return (p,q,w),d,y
 def un(s,b,m,i):
  h,c=m;p,q,w=i;b[h[-1]]=0;b[h[0]]=p
  for x,v in q:b[x]=v
 def ev(s,b,d,n):
  v=0
  for i,p in enumerate(b):
   if p:
    r=R[i] if p<3 else 7-R[i]
    v+=(100+P[r] if p&1 else 200+C.get(i,0))*(1 if p<3 else -1)
  if n>20:v=int(v*max(.05,(40-n)/20))
  return v if d==0 else -v
 def sr(s,b,d,p,a,e,y,z,n):
  s.n+=1
  if s.n>s.o:s.x=1;return 0
  t=s.t.get(z)
  if t and t[0]>=p and(t[1]==0 or(t[1]==1 and t[2]>=e)or(t[1]==2 and t[2]<=a)):return t[2]
  if p<=0:return s.qu(b,d,a,e,y,z,0,n)
  m=s.mv(b,d)
  if not m:return -G+y
  q=t[3] if t else None
  h=s.h
  m.sort(key=lambda v:((v!=q),-len(v[1]),-h.get(v,0)))
  r=None;w=-N;g=2;f=a
  for v in m:
   i,x,j=s.ap(b,v,n);o=z^x^Zs
   u=-s.sr(b,1-d,p-1+(1 if i[2] else 0),-e,-f,y+1,o,j)
   s.un(b,v,i)
   if s.x:return 0
   if u>w:w=u;r=v
   if u>f:f=u;g=0
   if f>=e:
    g=1
    if not v[1]:
     h[v]=h.get(v,0)+p*p
    break
  if not s.x:
   if len(s.t)>150000:s.t.clear()
   s.t[z]=(p,g,w,r)
  return w
 def qu(s,b,d,a,e,y,z,q,n):
  s.n+=1
  if s.n>s.o:s.x=1;return 0
  v=s.ev(b,d,n)
  if v>=e:return e
  if v>a:a=v
  if q>12:return a
  m=s.mv(b,d)
  if not m:return -G+y
  c=[x for x in m if x[1]]
  if not c:return a
  c.sort(key=lambda x:-len(x[1]))
  for v in c:
   i,x,j=s.ap(b,v,n);o=z^x^Zs
   u=-s.qu(b,1-d,-e,-a,y+1,o,q+1,j)
   s.un(b,v,i)
   if s.x:return 0
   if u>a:a=u
   if a>=e:break
  return a
 def ch(s,t):
  b=['.bBwW'.index(x) for x in t[:32]]
  d=t[33]=='w';n=int(t[35:]);pc=sum(map(bool,b))
  s.o=30000-6000*(pc>=6)-10000*(pc>=12)-6000*(pc>=20)
  m=s.mv(b,d)
  if len(m)==1:return s.ms(m[0])
  z=Zn[n]
  for i,p in enumerate(b):
   if p:z^=Z[i][p]
  if d:z^=Zs
  r=m[0]
  for p in range(1,13):
   s.n=0;s.x=0;s.b=None
   s.rt(b,d,p,z,n)
   if s.x or s.b is None:break
   r=s.b
  return s.ms(r)
 def rt(s,b,d,p,z,n):
  m=s.mv(b,d)
  if not m:return
  if s.b in m:m.remove(s.b);m.insert(0,s.b)
  r=None;w=-N;a=-N
  for v in m:
   i,x,j=s.ap(b,v,n);o=z^x^Zs
   u=-s.sr(b,1-d,p-1,-N,-a,1,o,j)
   s.un(b,v,i)
   if s.x:s.b=None;return
   if u>w:w=u;r=v
   if u>a:a=u
  s.b=r
 @staticmethod
 def ms(m):return "".join(chr(97+L[x])+str(R[x]+1) for x in m[0])
post=lambda p,y:json.load(u.urlopen(u.Request(U+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})))
e=E()
while 1:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=post("/move",{"game":g["game"],"move":e.ch(g["position"])})
