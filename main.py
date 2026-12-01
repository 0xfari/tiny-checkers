import json,os,sys,urllib.request as u,urllib.error as r
U=os.getenv("MAKEFUN_ENV_URL") or sys.exit(1)
B=6000;N=[0];T={};K={};H={}
class A(Exception):pass
G=[[(lambda a,b:a*4+(b-(a&1))//2 if 0<=a<8 and 0<=b<8 else -1)(r+d,2*k+(r&1)+e)for d,e in((1,1),(1,-1),(-1,1),(-1,-1))]for r in range(8)for k in range(4)]
M=(3,2,2,3,2,4,4,2,4,6,6,4,4,8,8,4,6,10,10,6,8,14,14,8,12,20,20,12)
P=(-2,-2,-2,-2,-1,0,0,-1,0,2,2,0,0,4,4,0,0,4,4,0,0,2,2,0,-1,0,0,-1,-2,-2,-2,-2)
def m(p):return"".join(chr(97+s%4*2+(s//4&1))+str(s//4+1)for s in p)
def q(a):
 b=int(a[1])-1;c=ord(a[0])-97;return b*4+(c-(b&1))//2
def i(x):
 while x:
  y=x&-x;x^=y;yield y.bit_length()-1
def D(p):
 a=p.split();s=a[0];v=[0,0,0,0]
 for j,c in enumerate(s):
  if c!='.':v["bBwW".index(c)]|=1<<j
 return(*v,a[1]>'b',int(a[2]))
def V(a,b,c,d,s):
 x=0
 for j in i(a):x+=100+M[j]
 for j in i(c):x-=100+M[31-j]
 for j in i(b):x+=200+P[j]
 for j in i(d):x-=200+P[31-j]
 y=(a|b|c|d).bit_count();x+=x*(24-y)//64
 return x*(1-2*s)
def W(a,b,c,d,s):
 if s==0:M,K,E,w,Z=a,b,c|d,(0,1),28
 else:M,K,E,w,Z=c,d,a|b,(2,3),3
 O=a|b|c|d;o=[]
 def j(x,E,O,k,p,v):
  f=0
  for z in((0,1,2,3)if k else w):
   y=G[x][z]
   if y>=0 and E>>y&1:
    l=G[y][z]
    if l>=0 and not O>>l&1:
     f=1;h=1<<y
     if not k and(l>=Z if s==0 else l<=Z):o.append((p+(l,),v|h))
     else:j(l,E&~h,O&~h,k,p+(l,),v|h)
  if not f and len(p)>1:o.append((p,v))
 for x in i(M|K):j(x,E,O^(1<<x),K>>x&1,(x,),0)
 if o:return o
 for x in i(M|K):
  d=(0,1,2,3)if K>>x&1 else w
  for z in d:
   t=G[x][z]
   if t>=0 and not O>>t&1:o.append(((x,t),0))
 return o
def Y(a,b,c,d,s,v):
 p,w=v;f,t=p[0],p[-1]
 if s==0:
  if b>>f&1:b&=~(1<<f);b|=1<<t
  else:
   a&=~(1<<f)
   if t>=28:b|=1<<t
   else:a|=1<<t
  c&=~w;d&=~w
 else:
  if d>>f&1:d&=~(1<<f);d|=1<<t
  else:
   c&=~(1<<f)
   if t<4:d|=1<<t
   else:c|=1<<t
  a&=~w;b&=~w
 return a,b,c,d
def S(a,b,c,d,s,e,f,h,i,j):
 N[0]+=1
 if N[0]>B:raise A
 if j>=40:return 0
 if e<=0:
  z=W(a,b,c,d,s)
  if not z:return-99999+i
  if not z[0][1]:
   y=V(a,b,c,d,s)
   if y>=f:return f
   return max(h,y)
 else:
  k=(a,b,c,d,s);t=T.get(k)
  if t and t[0]>=e:
   y=t[1]
   if t[2]==0:return y
   if t[2]==1 and y>=f:return y
   if t[2]==2 and y<=h:return y
  z=W(a,b,c,d,s)
  if not z:return-99999+i
  u=t[3] if t else None
  z.sort(key=lambda v:(v!=u,-v[1].bit_count(),K.get(i)!=v,-H.get((v[0][0],v[0][-1]),0)))
 y=-10**9;v=None;g=2
 for w in z:
  if e<=0 and not w[1]:continue
  x=-S(*Y(a,b,c,d,s,w),1-s,e-1,-h,-f,i+1,0 if w[1] else j+1)
  if x>y:y=x;v=w
  if x>h:h=x;g=0
  if h>=f:
   g=1
   if not w[1]:K[i]=w;H[(w[0][0],w[0][-1])]=H.get((w[0][0],w[0][-1]),0)+e*e
   break
 if e>0:T[(a,b,c,d,s)]=(e,y,g,v)
 return y
def t(a,b,c,d,s,j,l):
 z={m(p):(p,v)for p,v in W(a,b,c,d,s)}
 z=[z[v] for v in l]
 if len(z)==1:return l[0]
 z.sort(key=lambda v:(-v[1].bit_count(),v))
 y=z[0];N[0]=0
 for e in range(1,50):
  try:
   w=None;x=-10**9
   for k,v in enumerate(z):
    f=-x if k else 10**9
    x2=-S(*Y(a,b,c,d,s,v),1-s,e-1,f,-10**9,1,0 if v[1] else j+1)
    if x2>x:x=x2;w=v
   y=w;z.remove(y);z.insert(0,y)
  except A:break
 return m(y[0])
def L(l,a,b,c,d,s):
 def k(v):
  p=[q(v[i:i+2])for i in range(0,len(v),2)];f=28 if s==0 else 3
  return(-(len(p)-1 if abs(p[1]//4-p[0]//4)==2 else 0),p[-1]<f if s==0 else p[-1]>f,(b if s==0 else d)>>p[0]&1)
 return min(l,key=k)
def R(p,b):
 w=u.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(w) as x:return json.load(x)
 except r.HTTPError as e:return{"_":e.code}
 except Exception as e:return{"_":str(e)}
if __name__=="__main__":
 c=-1
 while 1:
  g=R("/game",{})
  if g.get("status")=="done" or "_" in g:break
  if g.get("game")!=c:c=g["game"];T={}
  while g.get("status")=="your_move":
   a,b,d,e,s,j=D(g["position"])
   try:v=t(a,b,d,e,s,j,g["legal_moves"])
   except Exception:v=L(g["legal_moves"],a,b,d,e,s)
   h=R("/move",{"game":g["game"],"move":v})
   if "_" in h:h=R("/move",{"game":g["game"],"move":g["legal_moves"][0]})
   g=h
