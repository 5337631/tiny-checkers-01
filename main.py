import json,os,urllib.request as u
U=os.environ["MAKEFUN_ENV_URL"]
N=40000#nodes, no clock
G=10**9
Z=range(32)
F=[(q&3)*2+(q>>2&1)for q in Z]
A=[chr(97+F[q])+str(q//4+1)for q in Z]
S=[[q+3+(q>>2&1)if F[q] and q>>2<7 else-1,q+4+(q>>2&1)if F[q]<7 and q>>2<7 else-1,q-5+(q>>2&1)if F[q] and q>>2 else-1,q-4+(q>>2&1)if F[q]<7 and q>>2 else-1]for q in Z]
J=[[S[S[q][d]][d]if S[q][d]>=0 else-1 for d in range(4)]for q in Z]
Q={n:i for i,n in enumerate(A)}
def h(x):return[Q[x[i:i+2]]for i in range(0,len(x),2)]
C=(0xF0000000,15)
P=[ord(c)-65 for c in'@IEIAAA@BFFCEHHDGKKHLOOKPQQQAAA@']
Y=[ord(c)-70 for c in'@FICFLICFLOILROIIORLIOLFCILFCIF@']
R=((0,1),(2,3),(0,3))
n=0;T={};L=[[0,0]for _ in range(128)]
def tk():
 global n;n+=1
 if n>N:raise TimeoutError
def j(s,o,h,a,b,c,f,p,O):
 t=0
 for d in range(a,b+1):
  l=J[s][d]
  if l<0 or(o>>l)&1:continue
  m=S[s][d]
  if not(h>>m)&1:continue
  t=1;w=p|(1<<m)
  if(c>>l)&1:O.append((f,l,w,1))
  else:j(l,o&~(1<<m),h&~(1<<m),a,b,c,f,w,O)
 if not t and p:O.append((f,s,p,0))
def g(B,W,K,s,q=0):
 us=B if s==0 else W;th=W if s==0 else B;oc=B|W;cr=C[s];O=[]
 m=us
 while m:
  l=m&-m;z=l.bit_length()-1;m^=l;k=(K>>z)&1
  a,b=R[2 if k else s]
  j(z,oc&~(1<<z),th,a,b,cr,z,0,O)
 if O or q:return O
 m=us
 while m:
  l=m&-m;z=l.bit_length()-1;m^=l;k=(K>>z)&1
  a,b=R[2 if k else s]
  for d in range(a,b+1):
   t=S[z][d]
   if t>=0 and not(oc>>t)&1:O.append((z,t,0,1 if(cr>>t)&1 and not k else 0))
 return O
def ap(B,W,K,s,m):
 f,t,c,r=m;F=1<<f;T=1<<t;k=(K>>f)&1
 K=K&~F&~c
 if k or r:K|=T
 if s==0:return(B&~F)|T,W&~c,K
 return B&~c,(W&~F)|T,K
def e(B,W,K):
 a=b=0
 for m,g in((B,1),(W,-1)):
  while m:
   l=m&-m;q=l.bit_length()-1;m^=l;z=q if g>0 else 31-q
   if(K>>q)&1:a+=g*175;b+=g*Y[z]
   else:a+=g*100;b+=g*P[z]
 return a+b+a*(24-(B|W).bit_count())//96
def o(M,t,B,W,K,s,p):
 if not M:return M
 kl=L[p]
 def k(m):
  v=0
  if m==t:v+=100000
  c=m[2]
  while c:
   x=c&-c;q=x.bit_length()-1;c^=x;v+=175 if(K>>q)&1 else 100
  if m[3]:v+=60
  elif m in kl:v+=5000
  return -v
 return sorted(M,key=k)
def q(B,W,K,s,A,B_,p):
 tk();d=e(B,W,K)
 if s:d=-d
 if d>=B_:return B_
 if d>A:A=d
 if p>24:return A
 for m in o(g(B,W,K,s,1),0,B,W,K,s,p):
  B2,W2,K2=ap(B,W,K,s,m)
  v=-q(B2,W2,K2,1-s,-B_,-A,p+1)
  if v>=B_:return B_
  if v>A:A=v
 return A
def se(B,W,K,s,d,A,B_,p):
 tk();z=(B,W,K,s);E=T.get(z);t=0
 if E and E[0]>=d:
  t=E[3]
  if E[1]==0:return E[2]
  if E[1]==1 and E[2]>A:A=E[2]
  elif E[1]==2 and E[2]<B_:B_=E[2]
  if A>=B_:return E[2]
 if d<=0:return q(B,W,K,s,A,B_,p)
 M=g(B,W,K,s)
 if not M:return -100000+p
 M=o(M,t,B,W,K,s,p)
 v=-G;w=M[0];a=A
 for i,m in enumerate(M):
  B2,W2,K2=ap(B,W,K,s,m)
  if i==0:x=-se(B2,W2,K2,1-s,d-1,-B_,-A,p+1)
  else:
   x=-se(B2,W2,K2,1-s,d-1,-A-1,-A,p+1)
   if A<x<B_:x=-se(B2,W2,K2,1-s,d-1,-B_,-A,p+1)
  if x>v:v=x;w=m
  if x>A:A=x
  if A>=B_:
   if not m[2]:
    kl=L[p]
    if kl[0]!=m:kl[1]=kl[0];kl[0]=m
   break
 if len(T)<3e5:#cap
  T[z]=(d,(v>=B_)+2*(v<=a),v,w)
 return v
def mv(m,L):
 for x in L:
  y=h(x)
  if y[0]==m[0] and y[-1]==m[1]:return x
 return L[0]
def r(B,W,K,s,L):
 M=g(B,W,K,s)
 if len(M)==1:return mv(M[0],L)
 D={}
 for x in L:
  y=h(x);c=0
  for a,b in zip(y,y[1:]):
   if abs((a>>2)-(b>>2))==2:
    r=((a>>2)+(b>>2))//2;f=(F[a]+F[b])//2;c|=1<<(r*4+(f>>1))
  D[(y[0],y[-1],c)]=x
 global n;n=0;w=M[0]
 try:
  for d in range(40):
   a=-G;v=-G;u=None
   E=T.get((B,W,K,s))
   O=o(M,E[3]if E else 0,B,W,K,s,0)
   for m in O:
    B2,W2,K2=ap(B,W,K,s,m)
    x=-se(B2,W2,K2,1-s,d,-G,-a,1)
    if x>v:v=x;u=m
    if x>a:a=x
   w=u or M[0]
   if v>99900:break
 except TimeoutError:pass
 return D.get((w[0],w[1],w[2]))or mv(w,L)
def p(t):
 t,side,_=t.split();B=W=K=0
 for i,ch in enumerate(t):
  k='bBwW'.find(ch)
  if k<0:continue
  if k<2:B|=1<<i
  else:W|=1<<i
  if k&1:K|=1<<i
 return B,W,K,0 if side=='b' else 1
def w(p,b):
 with u.urlopen(u.Request(U+p,data=json.dumps(b).encode()))as r:return json.load(r)
while True:
 y=w("/game",{})
 if y["status"]=="done":break
 while y["status"]=="your_move":
  B,W,K,s=p(y["position"]);y=w("/move",{"game":y["game"],"move":r(B,W,K,s,y["legal_moves"])})
