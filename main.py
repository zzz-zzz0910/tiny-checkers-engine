import json,os,urllib.request as u
R=[i//4 for i in range(32)];F=[(i%4)*2+(i//4)%2 for i in range(32)];L="abcdefgh"
def q(r,f):return r*4+(f-r%2)//2 if 0<=r<8 and 0<=f<8 and(r+f)%2==0 else-1
N=[[q(R[i]+a,F[i]+b)for a,b in((1,-1),(1,1),(-1,-1),(-1,1))]for i in range(32)]
J=[[N[N[i][d]][d]if N[i][d]>=0 else-1 for d in range(4)]for i in range(32)]
S=[L[F[i]]+str(R[i]+1)for i in range(32)];D={S[i]:i for i in range(32)}
A=[0,0,2,4,7,11,16,0]
M=[A[R[i]]+(3 if 2<=R[i]<=5 and 2<=F[i]<=5 else 0)+(8 if R[i]==0 and F[i] in(2,6)else(4 if R[i]==0 and F[i]==4 else 0))for i in range(32)]
K=[3*(min(F[i],7-F[i])+min(R[i],7-R[i]))-6 for i in range(32)]
B=20000;KV=130;W=100000;n=0;T={}
def t(p,v):return[[sum(v+p[y*8+k]for k in range(8)if x>>k&1)for x in range(256)]for y in range(4)]
MB=t(M,100);KB=t(K,KV);MW=t([M[31-i]for i in range(32)],100)
class X(Exception):pass
def C(p,s):
 g,h=p[s*2],p[s*2+1];o,u=p[2-s*2],p[3-s*2];y=o|u;z=p[0]|p[1]|p[2]|p[3];w=[];v=g|h
 while v:
  l=v&-v;r=l.bit_length()-1;v^=l;k=(h>>r)&1;f=range(4)if k else range(2*s,2*s+2);m=7-7*s;E=[(r,0,[r],z)]
  while E:
   x,j,l2,q2=E.pop();G=False
   for d2 in f:
    n2=N[x][d2];o2=J[x][d2]
    if n2<0 or o2<0 or not(y>>n2)&1 or(j>>n2)&1 or(q2>>o2)&1:continue
    j2=j|1<<n2;q3=(q2&~(1<<n2)&~(1<<x))|1<<o2
    if not k and R[o2]==m:w.append((l2+[o2],j2,1))
    else:E.append((o2,j2,l2+[o2],q3));G=True
   if not G and len(l2)>1:w.append((l2,j,0))
 return w
def Q(p,s):
 z=p[0]|p[1]|p[2]|p[3];w=[];v=p[s*2]|p[s*2+1]
 while v:
  l=v&-v;r=l.bit_length()-1;v^=l;k=(p[s*2+1]>>r)&1
  for d2 in(range(4)if k else range(2*s,2*s+2)):
   x=N[r][d2]
   if x>=0 and not(z>>x)&1:w.append(([r,x],0,1 if not k and R[x]==7-7*s else 0))
 return w
def A2(p,s,m):
 a,c,d,e=p;l=m[0];r=l[0];x=l[-1];j=m[1];o=m[2]
 if s==0:
  if o or(c>>r)&1:c=c&~(1<<r)|1<<x
  else:a=a&~(1<<r)|1<<x
  d&=~j;e&=~j
 else:
  if o or(e>>r)&1:e=e&~(1<<r)|1<<x
  else:d=d&~(1<<r)|1<<x
  a&=~j;c&=~j
 return(a,c,d,e)
def E2(p,s):
 v=sum(g*(t[0][b&255]+t[1][b>>8&255]+t[2][b>>16&255]+t[3][b>>24])for b,t,g in((p[0],MB,1),(p[1],KB,1),(p[2],MW,-1),(p[3],KB,-1)))
 return v if s==0 else-v
def O(p,s,w,u):
 def k(m):
  j=m[1];v=0
  while j:
   l=j&-j;i=l.bit_length()-1;j^=l;v+=KV if((p[1]|p[3])>>i)&1 else 100
  return(-v,0 if u is not None and m[0]==u else 1)
 return sorted(w,key=k)
def Z(p,s,a,c,y):
 global n;n+=1
 if n>B:raise X
 w=C(p,s)
 if not w and not Q(p,s):return-W+y
 v=E2(p,s)
 if v>=c:return c
 if v>a:a=v
 if not w:return a
 for m in O(p,s,w,None):
  v=-Z(A2(p,s,m),1-s,-c,-a,y+1)
  if v>=c:return c
  if v>a:a=v
 return a
def F(p,s,d,a,c,y):
 global n;n+=1
 if n>B:raise X
 k=(p,s);t2=T.get(k);u=None
 if t2 is not None and t2[0]>=d:
  _,f,v,m=t2
  if f==0:return v
  if f==1 and v>a:a=v
  elif f==2 and v<c:c=v
  if a>=c:return v
  u=m
 if d<=0:return Z(p,s,a,c,y)
 w=C(p,s)or Q(p,s)
 if not w:return-W+y
 v2=-W;z=None;a0=a
 for m in O(p,s,w,u):
  v=-F(A2(p,s,m),1-s,d-1,-c,-a,y+1)
  if v>v2:v2=v;z=m[0]
  if v2>a:a=v2
  if a>=c:break
 f=2 if v2<=a0 else(1 if v2>=c else 0)
 if len(T)>3e5:T.clear()
 T[k]=(d,f,v2,z)
 return v2
def Y(p,s,l):
 global n;w=C(p,s)or Q(p,s);h={}
 for x in l:
  z=[D[x[i:i+2]]for i in range(0,len(x),2)];h[(z[0],z[-1])]=x
 if len(w)==1:
  x="".join(S[i]for i in w[0][0])
  if x in l:return x
 z=None;n=0;T.clear()
 try:
  for d in range(2,13):
   o=None;v=-W-1;a=-W
   for m in O(p,s,w,None):
    u=-F(A2(p,s,m),1-s,d-1,-W,-a,1)
    if u>v:v=u;o=m
    if u>a:a=u
   z=o
   if v>W-100:break
 except X:pass
 if z is not None and(z[0][0],z[0][-1])in h:return h[(z[0][0],z[0][-1])]
 return l[0]
U=os.environ["MAKEFUN_ENV_URL"]
def P(t,y):
 q=u.Request(U+t,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(q)as r:return json.load(r)
 except Exception as e:sys.exit(e)
def V(t):
 b=[0,0,0,0];f=t.split()
 for i,ch in enumerate(f[0]):
  if ch in"bBwW":b["bBwW".index(ch)]|=1<<i
 return tuple(b),0 if f[1]=="b" else 1
while True:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  p,s=V(g["position"]);g=P("/move",{"game":g["game"],"move":Y(p,s,g["legal_moves"])})
