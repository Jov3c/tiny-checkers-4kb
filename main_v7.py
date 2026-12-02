import os,json
from urllib.request import*
P=[x-64 for x in b'J\x8d\x8f\x80Gh`LIBUF.O?A1$.+--K(+E^X@@@@4Sbd7CJH+@78A";7EUAMHR=XV=W1@@@@=B9=@FF?<R@<9J57>7E>)8VK?ELm9SkK2J A3HT>%DGK1=K)28A1PU4?YUD#TB9C']
def Q(r,f):return r*4+(f-(r&1))//2 if 0<=r<8 and 0<=f<8 else-1
JP=[[(Q(r+d,f+e),Q(r+2*d,f+2*e))for d,e in((1,-1),(1,1),(-1,-1),(-1,1))]for s in range(32)for r,f in[(s//4,s*2%8+(s//4&1))]]
N=int.bit_count
TT={};KL={};ND=[0];CAP=24000;I=10**7
class X(Exception):pass
def bits(x):
 while x:l=x&-x;yield l.bit_length()-1;x^=l
def gen(bm,bk,wm,wk,sd):
 if sd:om,ok,em,ek=wm,wk,bm,bk
 else:om,ok,em,ek=bm,bk,wm,wk
 caps=[];out=[];fw=(2*sd,2*sd+1);far=7-7*sd
 def B(a,b,c,d):return(c,d,a,b)if sd else(a,b,c,d)
 def jmp(m_,k_,e_,x_,s,king,path):
  any=0
  for d in (range(4) if king else fw):
   t=JP[s][d]
   if t[1]>=0 and (e_|x_)>>t[0]&1 and not (m_|k_|e_|x_)>>t[1]&1:
    any=1;q=1<<t[0];e2,x2=e_&~q,x_&~q;m2,k2=m_&~(1<<s),k_&~(1<<s);p=t[1]
    if king or p//4==far:k2|=1<<p
    else:m2|=1<<p
    if king or p//4!=far:jmp(m2,k2,e2,x2,p,king,path+(p,))
    else:caps.append((path+(p,),m2,k2,e2,x2))
  if not any and len(path)>1:caps.append((path,m_,k_,e_,x_))
 for s in bits(om|ok):
  jmp(om,ok,em,ek,s,king:=(ok>>s)&1,(s,))
  for d in (range(4) if king else fw):
   t=JP[s][d][0]
   if t>=0 and not (om|ok|em|ek)>>t&1:
    a,b=om&~(1<<s),ok&~(1<<s)
    if king or t//4==far:b|=1<<t
    else:a|=1<<t
    out.append(((s,t),a,b,em,ek))
 return[(p,)+B(a,b,c,d)+(caps!=[],)for p,a,b,c,d in caps or out]
def ev(bm,bk,wm,wk,sd):
 nm=N(bm)-N(wm);nk=N(bk)-N(wk);t=N(bm|bk|wm|wk)
 mg=153*nm+143*nk;eg=-40*nm-3*nk
 for b,o in((bm,0),(bk,64)):
  for s in bits(b):mg+=P[o+s];eg+=P[o+32+s]
 for b,o in((wm,0),(wk,64)):
  for s in bits(b):mg-=P[o+31-s];eg-=P[o+63-s]
 s=(mg*t+eg*(24-t))//24+(1091*nm+1328*nk)//t
 h=5*nm+7*nk
 if t<11 and h:
  x,y,v=(bk,wm|wk,-9)if h>0 else(wk,bm|bk,9)
  while y and x&~y:
   s+=v*N(x&~y)
   for u in bits(y):
    for w in JP[u]:
     if w[0]>=0:y|=1<<w[0]
 return-s if sd else s
def S(bm,bk,wm,wk,sd,d,a,b,ncp,ply):
 ND[0]+=1
 if ND[0]>CAP:raise X
 if ncp>=40:return 0
 mv=gen(bm,bk,wm,wk,sd)
 if not mv:return -99999-d
 c=mv[0][5]
 if d<=0 and not c:return ev(bm,bk,wm,wk,sd)*(110-ncp)//110
 key=(bm,bk,wm,wk,sd,(ncp>12)*ncp);e=TT.get(key);tm=None
 if e:
  if e[0]>=d:
   if e[2]==0:return e[1]
   if e[2]==1:a=max(a,e[1])
   else:b=min(b,e[1])
   if a>=b:return e[1]
  tm=e[3]
 K=KL.get(ply,())
 if K and not c:mv.sort(key=lambda m:m[0]not in K)
 if tm:mv.sort(key=lambda m:m[0]!=tm)
 best=-I;bmv=None;a0=a
 for i,m in enumerate(mv):
  nc=(1-m[5])*(ncp+1)
  red=2 if i>1 and d>2 and not c else 0
  if i:
   sc=-S(*m[1:5],sd^1,d-1-red,~a,-a,nc,ply+1)
   if sc>a and (red or sc<b):sc=-S(*m[1:5],sd^1,d-1,-b,-a,nc,ply+1)
  else:sc=-S(*m[1:5],sd^1,d-1,-b,-a,nc,ply+1)
  if sc>best:best,bmv=sc,m[0]
  if sc>a:a=sc
  if a>=b:
   if not m[5] and m[0] not in K[:1]:KL[ply]=m[0],*K[:1]
   break
 TT[key]=(d,best,(best>=b)+2*(best<=a0),bmv)
 return best
def choose(bm,bk,wm,wk,sd,ncp):
 global CAP,TT;CAP=24000<<((N(bm|bk|wm|wk)<10)&(-22<5*(N(bm)-N(wm))+7*(N(bk)-N(wk))<22))
 if len(TT)>3e5:TT={}
 mv=gen(bm,bk,wm,wk,sd)
 if len(mv)==1:return mv[0],0
 ND[0]=0;best=mv[0];val=-I
 for d in range(1,40):
  cb=None;cv=-I;a=-I
  try:
   for m in mv:
    sc=-S(*m[1:5],sd^1,d-1,-I,-a,(1-m[5])*(ncp+1),1)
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
   bm,bk,wm,wk=[sum(1<<i for i,c in enumerate(bd)if c==k)for k in'bBwW']
   m,v=choose(bm,bk,wm,wk,sd,ncp)
   s=''.join(chr(97+2*(x%4)+(x//4&1))+str(x//4+1)for x in m[0])
   if s not in g['legal_moves']:s=g['legal_moves'][0]
   g=P('/move',{'game':g['game'],'move':s})
if __name__=='__main__':main()
