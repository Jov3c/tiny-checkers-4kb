import os,json
from urllib.request import Request,urlopen
MP=[4,6,6,4,3,5,5,3,4,6,6,4,6,9,9,6,8,12,12,8,12,16,16,12,18,22,22,18,0,0,0,0]
KP=[0,2,2,0,2,4,4,2,2,6,6,2,4,8,8,4,4,8,8,4,2,6,6,2,2,4,4,2,0,2,2,0]
ST=[];JP=[]
for s in range(32):
 r,k=s//4,s%4;f=2*k+(r&1);st=[];jp=[]
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  r2,f2=r+dr,f+df
  if 0<=r2<8 and 0<=f2<8:
   m=r2*4+(f2-(r2&1))//2;st.append(m)
   r3,f3=r2+dr,f2+df
   jp.append((m,r3*4+(f3-(r3&1))//2) if 0<=r3<8 and 0<=f3<8 else None)
  else:st.append(-1);jp.append(None)
 ST.append(st);JP.append(jp)
TT={};ND=[0];CAP=14000
class X(Exception):pass
def bits(x):
 while x:
  l=x&-x;yield l.bit_length()-1;x^=l
def gen(bm,bk,wm,wk,sd):
 if sd:om,ok,em,ek=wm,wk,bm,bk
 else:om,ok,em,ek=bm,bk,wm,wk
 occ=om|ok|em|ek;caps=[];fw=(0,1) if sd==0 else (2,3);far=7-7*sd
 def B(a,b,c,d):return (a,b,c,d) if sd==0 else (c,d,a,b)
 def jmp(m_,k_,e_,x_,s,king,path):
  any=0
  for d in (range(4) if king else fw):
   t=JP[s][d]
   if t is None:continue
   mid,land=t
   if (e_|x_)>>mid&1 and not (m_|k_|e_|x_)>>land&1:
    any=1
    if e_>>mid&1:e2,x2=e_&~(1<<mid),x_
    else:e2,x2=e_,x_&~(1<<mid)
    if king:m2,k2=m_,(k_&~(1<<s))|(1<<land)
    else:m2,k2=(m_&~(1<<s))|(1<<land),k_
    if not king and land//4==far:caps.append((path+(land,),m2&~(1<<land),k2|(1<<land),e2,x2))
    else:jmp(m2,k2,e2,x2,land,king,path+(land,))
  if not any and len(path)>1:caps.append((path,m_,k_,e_,x_))
 for s in bits(om|ok):jmp(om,ok,em,ek,s,(ok>>s)&1,(s,))
 if caps:return [(p,)+B(a,b,c,d)+(1,) for p,a,b,c,d in caps]
 out=[]
 for s in bits(om|ok):
  king=(ok>>s)&1
  for d in (range(4) if king else fw):
   t=ST[s][d]
   if t>=0 and not occ>>t&1:
    if king:out.append(((s,t),om,(ok&~(1<<s))|(1<<t),em,ek))
    elif t//4==far:out.append(((s,t),om&~(1<<s),ok|(1<<t),em,ek))
    else:out.append(((s,t),(om&~(1<<s))|(1<<t),ok,em,ek))
 return [(p,)+B(a,b,c,d)+(0,) for p,a,b,c,d in out]
def ev(bm,bk,wm,wk,sd):
 s=0
 for i in bits(bm):s+=100+MP[i]
 for i in bits(bk):s+=285+KP[i]
 for i in bits(wm):s-=100+MP[31-i]
 for i in bits(wk):s-=285+KP[i]
 return s if sd==0 else -s
def S(bm,bk,wm,wk,sd,d,a,b,ncp,ply):
 ND[0]+=1
 if ND[0]>CAP:raise X
 if ncp>=40:return 0
 key=(bm,bk,wm,wk,sd);e=TT.get(key);tm=None
 if e:
  if e[0]>=d:
   if e[2]==0:return e[1]
   if e[2]==1:a=max(a,e[1])
   else:b=min(b,e[1])
   if a>=b:return e[1]
  tm=e[3]
 mv=gen(bm,bk,wm,wk,sd)
 if not mv:return -100000+ply
 if d<=0 and not mv[0][5]:return ev(bm,bk,wm,wk,sd)
 if mv[0][5]:mv.sort(key=lambda m:-len(m[0]))
 if tm:
  for i,m in enumerate(mv):
   if m[0]==tm:mv.insert(0,mv.pop(i));break
 best=-10**7;bmv=None;a0=a
 for m in mv:
  sc=-S(*m[1:5],sd^1,d-1 if d>0 else 0,-b,-a,0 if m[5] else ncp+1,ply+1)
  if sc>best:best,bmv=sc,m[0]
  if sc>a:a=sc
  if a>=b:break
 TT[key]=(d,best,1 if best>=b else 0 if best>a0 else 2,bmv)
 return best
def choose(bm,bk,wm,wk,sd,ncp):
 mv=gen(bm,bk,wm,wk,sd)
 if len(mv)==1:return mv[0],0
 p=(bm|bk|wm|wk).bit_count();D=8 if p>14 else 10 if p>8 else 12
 ND[0]=0;best=mv[0];val=-10**7
 for d in range(1,D+1):
  try:
   a=-10**7;cb=best;cv=val
   for m in mv:
    sc=-S(*m[1:5],sd^1,d-1,-10**7,-a,0 if m[5] else ncp+1,1)
    if sc>cv:cv,cb=sc,m
    if sc>a:a=sc
   best,val=cb,cv;mv.remove(cb);mv.insert(0,cb)
  except X:break
 return best,val
def nm(s):return chr(97+2*(s%4)+(s//4&1))+str(s//4+1)
def main():
 U=os.environ['MAKEFUN_ENV_URL']
 def P(p,o):
  q=Request(U+p,data=json.dumps(o).encode(),headers={'Content-Type':'application/json'})
  return json.loads(urlopen(q).read())
 while 1:
  g=P('/game',{})
  if g.get('status')=='done':return
  while g.get('status')=='your_move':
   ps=g['position'].split();bd=ps[0];sd=0 if ps[1]=='b' else 1;ncp=int(ps[2])
   v=[0,0,0,0]
   for i,c in enumerate(bd):
    j='bBwW'.find(c)
    if j>=0:v[j]|=1<<i
   bm,bk,wm,wk=v
   m,v=choose(bm,bk,wm,wk,sd,ncp)
   if v<=-1000:g=P('/resign',{'game':g['game']});continue
   s=''.join(nm(x) for x in m[0])
   if s not in g['legal_moves']:s=g['legal_moves'][0]
   g=P('/move',{'game':g['game'],'move':s})
if __name__=='__main__':main()
