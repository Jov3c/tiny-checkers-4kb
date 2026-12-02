import os,json
from urllib.request import Request,urlopen
W=b"MPT_MbatAKScL^cwMOKNJRQZFHOQJQV]MGFFEGGKHFJLCEKLMMIKJMKPGFFGGKKOMHJLJFKLJIIMGINNMLOLLLPNKMIKHLMMMTPKTJM<LFF1L9>&"+b'M'*16
R='084C2A6E195D3B7F'
ST=[];JP=[]
def Q(r,f):return r*4+(f-(r&1))//2 if 0<=r<8 and 0<=f<8 else -1
for s in range(32):
 r,k=s//4,s%4;f=2*k+(r&1);st=[];jp=[]
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  m=Q(r+dr,f+df);st.append(m);l=Q(r+2*dr,f+2*df)
  jp.append((m,l) if m>=0 and l>=0 else None)
 ST.append(st);JP.append(jp)
TT={};KL={};ND=[0];CAP=16000
class X(Exception):pass
def bits(x):
 while x:
  l=x&-x;yield l.bit_length()-1;x^=l
def gen(bm,bk,wm,wk,sd):
 if sd:om,ok,em,ek=wm,wk,bm,bk
 else:om,ok,em,ek=bm,bk,wm,wk
 caps=[];out=[];fw=(0,1) if sd==0 else (2,3);far=7-7*sd
 def B(a,b,c,d):return(c,d,a,b)if sd else(a,b,c,d)
 def jmp(m_,k_,e_,x_,s,king,path):
  any=0
  for d in (range(4) if king else fw):
   t=JP[s][d]
   if t and (e_|x_)>>t[0]&1 and not (m_|k_|e_|x_)>>t[1]&1:
    any=1;q=1<<t[0];e2,x2=e_&~q,x_&~q;m2,k2=m_&~(1<<s),k_&~(1<<s)
    if king or t[1]//4==far:k2|=1<<t[1]
    else:m2|=1<<t[1]
    if king or t[1]//4!=far:jmp(m2,k2,e2,x2,t[1],king,path+(t[1],))
    else:caps.append((path+(t[1],),m2,k2,e2,x2))
  if not any and len(path)>1:caps.append((path,m_,k_,e_,x_))
 for s in bits(om|ok):
  jmp(om,ok,em,ek,s,king:=(ok>>s)&1,(s,))
  for d in (range(4) if king else fw):
   t=ST[s][d]
   if t>=0 and not (om|ok|em|ek)>>t&1:
    a,b=om&~(1<<s),ok&~(1<<s)
    if king or t//4==far:b|=1<<t
    else:a|=1<<t
    out.append(((s,t),a,b,em,ek))
 if caps:return[(p,)+B(a,b,c,d)+(1,)for p,a,b,c,d in caps]
 return[(p,)+B(a,b,c,d)+(0,)for p,a,b,c,d in out]
def ev(bm,bk,wm,wk,sd):
 n=bm.bit_count()-wm.bit_count()
 s=3*sum(W[16*r+int(R[bm>>4*r&15],16)]-W[16*r+(wm>>28-4*r&15)]for r in range(8))+100*n
 z=bk.bit_count()-wk.bit_count();h=5*n+7*z;t=(bm|bk|wm|wk).bit_count()
 s+=140*z+100*h//t
 if t<11 and h:
  x,y,v=(bk,wm|wk,-9)if h>0 else(wk,bm|bk,9)
  while y and x&~y:
   s+=v*(x&~y).bit_count()
   for u in bits(y):
    for w in ST[u]:
     if w>=0:y|=1<<w
 return s if not sd else -s
def S(bm,bk,wm,wk,sd,d,a,b,ncp,ply):
 ND[0]+=1
 if ND[0]>CAP:raise X
 if ncp>=40:return 0
 mv=gen(bm,bk,wm,wk,sd)
 if not mv:return -99999-d
 if d<=0 and not mv[0][5]:return ev(bm,bk,wm,wk,sd)*(110-ncp)//110
 key=(bm,bk,wm,wk,sd,(ncp>12)*ncp);e=TT.get(key);tm=None
 if e:
  if e[0]>=d:
   if e[2]==0:return e[1]
   if e[2]==1:a=max(a,e[1])
   else:b=min(b,e[1])
   if a>=b:return e[1]
  tm=e[3]
 K=KL.get(ply,())
 if K and not mv[0][5]:mv.sort(key=lambda m:m[0]not in K)
 if tm:
  for i,m in enumerate(mv):
   if m[0]==tm:mv.insert(0,mv.pop(i));break
 best=-10**7;bmv=None;a0=a
 for i,m in enumerate(mv):
  for r in((2,0)if i>1<d-1 and not mv[0][5] else(0,)):
   sc=-S(*m[1:5],sd^1,d-1-r,~a if r else-b,-a,(1-m[5])*(ncp+1),ply+1)
   if sc<=a:break
  if sc>best:best,bmv=sc,m[0]
  if sc>a:a=sc
  if a>=b:
   if not m[5] and m[0] not in K[:1]:KL[ply]=m[0],*K[:1]
   break
 TT[key]=(d,best,(best>=b)+2*(best<=a0),bmv)
 return best
def choose(bm,bk,wm,wk,sd,ncp):
 if len(TT)>3e5:TT.clear()
 mv=gen(bm,bk,wm,wk,sd)
 if len(mv)==1:return mv[0],0
 ND[0]=0;best=mv[0];val=-10**7
 for d in range(1,40):
  cb=None;cv=-10**7;a=-10**7
  try:
   for m in mv:
    sc=-S(*m[1:5],sd^1,d-1,-10**7,-a,(1-m[5])*(ncp+1),1)
    if sc>cv:cv,cb=sc,m
    if sc>a:a=sc
  except X:pass
  if cb is None:break
  best,val=cb,cv;mv.remove(cb);mv.insert(0,cb)
 return best,val
def main():
 U=os.environ['MAKEFUN_ENV_URL']
 def P(p,o):
  q=Request(U+p,data=json.dumps(o).encode(),headers={'Content-Type':'application/json'})
  return json.loads(urlopen(q).read())
 while 1:
  g=P('/game',{})
  if g.get('status')=='done':return
  while g.get('status')=='your_move':
   bd,si,nc=g['position'].split();sd=si=='w';ncp=int(nc)
   v=[sum(1<<i for i,c in enumerate(bd)if c==k)for k in'bBwW']
   bm,bk,wm,wk=v
   m,v=choose(bm,bk,wm,wk,sd,ncp)
   s=''.join(chr(97+2*(x%4)+(x//4&1))+str(x//4+1)for x in m[0])
   if s not in g['legal_moves']:s=g['legal_moves'][0]
   g=P('/move',{'game':g['game'],'move':s})
if __name__=='__main__':main()
