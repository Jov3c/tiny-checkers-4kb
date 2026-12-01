import os,json
from urllib.request import Request,urlopen
U=os.environ.get('MAKEFUN_ENV_URL','')
ST=[];JP=[]
for s in range(32):
 r,k=s//4,s%4;f=2*k+(r&1);a=[];b=[]
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  r2,f2=r+dr,f+df
  if 0<=r2<8 and 0<=f2<8:
   m=r2*4+(f2-(r2&1))//2;a.append(m)
   r3,f3=r2+dr,f2+df
   b.append((m,r3*4+(f3-(r3&1))//2) if 0<=r3<8 and 0<=f3<8 else None)
  else:a.append(-1);b.append(None)
 ST.append(a);JP.append(b)
MP=[4,6,6,4,3,5,5,3,4,6,6,4,6,9,9,6,8,12,12,8,12,16,16,12,18,22,22,18,0,0,0,0]
MR=MP[::-1]
DR=[(0,1),(0,1,2,3),(2,3),(0,1,2,3)]
KP=[0,2,2,0,2,4,4,2,2,6,6,2,4,8,8,4,4,8,8,4,2,6,6,2,2,4,4,2,0,2,2,0]
TT={};ND=[0];CAP=[14000]
class X(Exception):pass
def bits(x):
 while x:
  l=x&-x;yield l.bit_length()-1;x^=l
def gen(bm,bk,wm,wk,sd):
 if sd:M,K,E,EK=wm,wk,bm,bk
 else:M,K,E,EK=bm,bk,wm,wk
 occ=M|K|E|EK;out=[];last=7 if sd==0 else 0
 def B(m,k,e,ek):return (e,ek,m,k) if sd else (m,k,e,ek)
 def jmp(m,k,e,ek,s,pth):
  king=(k>>s)&1;any=0;o=m|k|e|ek
  for d in DR[sd*2+king]:
   t=JP[s][d]
   if not t:continue
   mid,land=t
   if (o>>land)&1 or not (e|ek)>>mid&1:continue
   any=1;e2,ek2=e,ek
   if (e>>mid)&1:e2=e&~(1<<mid)
   else:ek2=ek&~(1<<mid)
   if (m>>s)&1:m2,k2=(m&~(1<<s))|(1<<land),k
   else:m2,k2=m,(k&~(1<<s))|(1<<land)
   if not king and land//4==last:out.append((pth+(land,),)+B(m2,k2,e2,ek2)+(1,))
   else:jmp(m2,k2,e2,ek2,land,pth+(land,))
  if not any and len(pth)>1:out.append((pth,)+B(m,k,e,ek)+(1,))
 for s in bits(M|K):jmp(M,K,E,EK,s,(s,))
 if out:return out
 for s in bits(M|K):
  king=(K>>s)&1
  for d in DR[sd*2+king]:
   t=ST[s][d]
   if t<0 or (occ>>t)&1:continue
   if (M>>s)&1:
    if t//4==last:out.append(((s,t),)+B(M&~(1<<s),K|(1<<t),E,EK)+(0,))
    else:out.append(((s,t),)+B((M&~(1<<s))|(1<<t),K,E,EK)+(0,))
   else:out.append(((s,t),)+B(M,(K&~(1<<s))|(1<<t),E,EK)+(0,))
 return out
def W(x,t,v):
 s=0
 while x:l=x&-x;s+=v+t[l.bit_length()-1];x^=l
 return s
def ev(bm,bk,wm,wk,sd):
 s=W(bm,MP,100)+W(bk,KP,285)-W(wm,MR,100)-W(wk,KP,285)
 return s if sd==0 else -s
def S(bm,bk,wm,wk,sd,d,al,be,ncp,ply):
 ND[0]+=1
 if ND[0]>CAP[0]:raise X
 if ncp>=40:return 0
 key=(bm,bk,wm,wk,sd);e=TT.get(key);tm=e[3] if e else None
 if e and e[0]>=d:
  v,fl=e[1],e[2]
  if fl==0:return v
  if fl==1:al=max(al,v)
  else:be=min(be,v)
  if al>=be:return v
 mv=gen(bm,bk,wm,wk,sd)
 if not mv:return -100000+ply
 if d<=0 and not mv[0][5]:return ev(bm,bk,wm,wk,sd)
 if mv[0][5]:mv.sort(key=lambda m:-len(m[0]))
 if tm:
  for i,m in enumerate(mv):
   if m[0]==tm:mv.insert(0,mv.pop(i));break
 best=-10**7;bp=None;fl=2
 for m in mv:
  sc=-S(m[1],m[2],m[3],m[4],sd^1,d-1,-be,-al,0 if m[5] else ncp+1,ply+1)
  if sc>best:best,bp=sc,m[0]
  if sc>al:al,fl=sc,0
  if al>=be:fl=1;break
 TT[key]=(d,best,fl,bp)
 return best
def choose(bm,bk,wm,wk,sd,ncp):
 mv=gen(bm,bk,wm,wk,sd)
 if len(mv)==1:return mv[0],0
 p=(bm|bk|wm|wk).bit_count()
 D=8 if p>14 else 10 if p>8 else 12
 best=mv[0];val=0
 if len(TT)>300000:TT.clear()
 for d in range(1,D+1):
  ND[0]=0
  try:
   al=-10**7;bv=-10**7;bp=best
   for m in mv:
    sc=-S(m[1],m[2],m[3],m[4],sd^1,d-1,-10**7,-al,0 if m[5] else ncp+1,1)
    if sc>bv:bv,bp=sc,m
    if sc>al:al=sc
   best,val=bp,bv
  except X:break
 return best,val
def nm(s):return chr(97+2*(s%4)+(s//4&1))+str(s//4+1)
def P(p,o):
 r=urlopen(Request(U+p,data=json.dumps(o).encode(),headers={'Content-Type':'application/json'}))
 return json.loads(r.read())
def main():
 while 1:
  g=P('/game',{})
  if g.get('status')=='done':return
  while g.get('status')=='your_move':
   pos=g['position'].split();bd=pos[0];sd=0 if pos[1]=='b' else 1;ncp=int(pos[2])
   bm=bk=wm=wk=0
   for i,c in enumerate(bd):
    if c=='b':bm|=1<<i
    elif c=='B':bk|=1<<i
    elif c=='w':wm|=1<<i
    elif c=='W':wk|=1<<i
   mv,val=choose(bm,bk,wm,wk,sd,ncp)
   s=''.join(nm(x) for x in mv[0])
   if s not in g['legal_moves']:s=g['legal_moves'][0]
   if val<=-1000:g=P('/resign',{'game':g['game']});break
   g=P('/move',{'game':g['game'],'move':s})
if __name__=='__main__':main()
