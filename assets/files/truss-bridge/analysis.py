"""ENGRD 2020 preliminary planar truss study. Run from any directory."""
import numpy as np, csv, itertools, pathlib
from scipy.linalg import solve
ROOT=pathlib.Path(__file__).resolve().parents[3]; OUT=pathlib.Path(__file__).parent; IMG=ROOT/'assets/images/truss-bridge'
E=200e9; FY=345e6; RHO=7850.; G=9.81; Q=1250.; ET=11e9; RT=500.; W=2.; SPAN=12.
GROUPS=['bottom chord','top chord','vertical','side diagonal','floor beam','bottom tie','plan brace','cross brace']
COL=['#236aa3','#b54440','#44816a','#b28a31','#7955a0','#777777','#c06b31','#1696a0']
# AISC v16 tabulated US properties, transcribed from BuildRefs (W,A,Ix) and RodX (RHS Iy).
# Nominal W in lb/ft; A in in^2; Ix,Iy in in^4. Keys: (width, depth, nominal wall) in inches.
DATA={
 (1.5,1.5,.125):(2.20,.608,.188,.188),
 (1.5,1.5,.1875):(3.04,.845,.236,.236),
 (2,2,.125):(3.05,.84,.486,.486),
 (2,2,.1875):(4.32,1.19,.641,.641),
 (2,2,.25):(5.41,1.51,.747,.747),
 (2.5,2.5,.125):(3.90,1.07,.998,.998),
 (2.5,2.5,.1875):(5.59,1.54,1.35,1.35),
 (3,3,.125):(4.75,1.30,1.78,1.78),
 (3,3,.1875):(6.87,1.89,2.46,2.46),
 (4,4,.125):(6.46,1.77,4.40,4.40),
 (4,4,.1875):(9.42,2.58,6.21,6.21),
 (2,3,.125):(3.90,1.07,1.30,.693),
 (2,3,.1875):(5.59,1.54,1.77,.931),
 (2,4,.125):(4.75,1.30,2.65,.899),
 (2,4,.1875):(6.87,1.89,3.66,1.22),
 (3,4,.125):(5.61,1.54,3.52,2.27),
 (3,4,.1875):(8.15,2.24,4.93,3.16),
 (2,5,.125):(5.61,1.54,4.65,1.11),
 (3,6,.125):(7.31,2.,9.43,3.23),
}
SQ=[s for s in DATA if s[0]==s[1]];BEAM=[s for s in DATA if s[0]!=s[1]];AUX=[(2,2,.125)]*3
IN=.0254; LBFT=0.45359237/0.3048

def prop(s,design=True):
 w,a,ix,iy=DATA[s];return a*IN**2,ix*IN**4,iy*IN**4

def unitmass(s):return DATA[s][0]*LBFT

def secstr(s):
 from fractions import Fraction
 def fmt(v):
  f=Fraction(v);q,rem=divmod(f.numerator,f.denominator)
  return str(q)+(('-'+str(Fraction(rem,f.denominator))) if rem else '') if q else str(f)
 return 'HSS '+ '×'.join(fmt(v) for v in (s[1],s[0],s[2]))
class Model:
 def __init__(self,n,h,kind='Pratt'):
  self.n=n;self.h=h;self.kind=kind;self.dx=SPAN/n;self.xy=np.array([(k*self.dx,z*h) for z in range(2) for k in range(n+1)],float);self.names=[f'{"B" if z==0 else "T"}{k}' for z in range(2) for k in range(n+1)];self.mem=[]
  def add(a,b,g):self.mem.append((a,b,g))
  for k in range(n):
   add(k,k+1,0);add(n+1+k,n+2+k,1)
   desc=(k<n/2)==(kind!='Howe');add(k+(n+1)*int(desc),k+1+(n+1)*int(not desc),3)
   if kind=='X':add(k+(n+1)*int(not desc),k+1+(n+1)*int(desc),3)
  for k in range(n+1):add(k,n+1+k,2)
  self.mem=np.array(self.mem);self.a,self.b,self.g=self.mem.T;v=self.xy[self.b]-self.xy[self.a];self.L=np.linalg.norm(v,axis=1);d=v/self.L[:,None];self.B=np.zeros((len(self.mem),2*len(self.xy)))
  for i,(a,b,g) in enumerate(self.mem):self.B[i,2*a:2*a+2]=-d[i];self.B[i,2*b:2*b+2]=d[i]
  # Qmat maps tension-positive axial forces and support reactions to external-force balancing vectors.
  self.fix=np.array([0,1,2*n+1]);self.free=np.setdiff1d(np.arange(2*len(self.xy)),self.fix);self.Bf=self.B[:,self.free]
  R=np.eye(2*len(self.xy))[:,self.fix];self.Qmat=np.column_stack([-self.B.T,R]);assert np.linalg.matrix_rank(self.Qmat)==len(self.Qmat)
  self.Qinv=np.linalg.inv(self.Qmat) if kind!='X' else None;self.trib=np.full(n+1,self.dx);self.trib[[0,-1]]*=.5
  # full-width ancillary member endpoints as (side, plane joint). Each item is one physical member.
  self.aux=[]
  def ax(a,b,g):self.aux.append((a,b,g))
  for k in range(n+1):
   ax((0,n+1+k),(1,n+1+k),4);ax((0,k),(1,k),5)
   ax((0,k),(1,n+1+k),7);ax((0,n+1+k),(1,k),7)
  for z in range(2):
   for k in range(n):
    a=z*(n+1)+k
    ax((0,a),(1,a+1),6);ax((1,a),(0,a+1),6)
  self.auxL=np.array([np.sqrt(np.sum((self.xy[a[1]]-self.xy[b[1]])**2)+W**2) for a,b,g in self.aux]);self.auxG=np.array([g for a,b,g in self.aux])
  self.virtual=None if kind=='X' else np.array([self.Qinv @ np.eye(2*len(self.xy))[:,2*j+1] for j in range(len(self.xy))])[:,:len(self.mem)]
 def calc(self,sec,deck,target=2.):
  A,Ix,Iy=np.array([prop(sec[g]) for g in self.g]).T; mass=np.array([unitmass(sec[g]) for g in self.g])*self.L
  auxmass=np.array([unitmass(sec[g]) for g in self.auxG])*self.auxL; dm=SPAN*W*deck*RT
  dead=np.zeros((2,len(self.xy))); live=np.zeros(len(self.xy)); np.add.at(dead[0],self.a,mass*G/2);np.add.at(dead[0],self.b,mass*G/2);dead[1]=dead[0]
  for (a,b,g),m in zip(self.aux,auxmass):dead[a]+=m*G/2;dead[b]+=m*G/2
  dead[:,self.n+1:]+=RT*G*deck*W*self.trib/2; live[self.n+1:]=Q*W*self.trib/2
  assert np.allclose(dead[0],dead[1]);p=np.zeros(2*len(self.xy));p[1::2]=-dead[0]-live
  K=self.Bf.T@((E*A/self.L)[:,None]*self.Bf);u=np.zeros_like(p);u[self.free]=solve(K,p[self.free],assume_a='pos',check_finite=False)
  stiffnessN=(E*A/self.L)*(self.B@u)
  if self.Qinv is not None:
   f=self.Qinv@(-p);N=f[:len(self.mem)];reac=f[len(self.mem):];virtual=self.virtual
  else:
   N=stiffnessN;reac=(self.B.T@N-p)[self.fix];f=np.r_[N,reac]
   vp=-np.eye(len(p))[:,1::2];vu=solve(K,vp[self.free],assume_a='pos',check_finite=False);virtual=((E*A/self.L)[:,None]*(self.Bf@vu)).T
  resid=self.Qmat@f+p
  Fe=np.pi**2*E*np.minimum(Ix,Iy)/(A*self.L**2);Fcr=np.where(FY/Fe<=2.25,FY*.658**(FY/Fe),.877*Fe);cap=np.where(N<0,np.minimum(Fcr,FY),FY)*A
  util=np.abs(N)/cap;stress=N/A; fs=np.divide(1,util,out=np.full_like(util,np.inf),where=util>1e-12)
  delta=virtual@(N*self.L/(E*A));
  # independently solve compatibility using stiffness matrix, downward positive reported
  err=np.max(np.abs(delta+u[1::2]));forceerr=np.max(np.abs(N-(E*A/self.L)*(self.B@u)))
  assert err<1e-9 and forceerr<1e-4
  # transverse floor beams: simply supported; separate bending/shear from main truss.
  beamidx=np.where(self.auxG==4)[0];bm=auxmass[beamidx]; b,h,t=np.array(sec[4])*IN;t*=.93; ba,bi,_=prop(sec[4]);w=(Q+RT*G*deck)*self.trib+bm*G/W;M=w*W**2/8;V=w*W/2;bs=M*h/2/bi;bv=V/(2*t*(h-2*t));bd=5*w*W**4/(384*E*bi);bfs=np.minimum(FY/bs,.6*FY/bv)
  wt=Q+RT*G*deck;sm=wt*self.dx**2/8/(deck**2/6);sv=1.5*(wt*self.dx/2)/deck;du=5*wt*self.dx**4/(384*ET*(deck**3/12));tfs=min(24e6/sm,4e6/sv)
  bound=np.max(np.abs(delta))+bd.max()+du; minfs=min(fs.min(),bfs.min(),tfs);local=max((max(s[:2])-3*.93*s[2])/(.93*s[2]) for s in sec);localok=local<=1.40*np.sqrt(E/FY);slend=np.max(self.L/np.sqrt(np.minimum(Ix,Iy)/A))
  total=2*mass.sum()+auxmass.sum()+dm
  assert abs(2*(live.sum()+dead[0].sum())-(30000+total*G))<1e-6
  return dict(virtual=virtual,sec=sec,deck=deck,A=A,Ix=Ix,Iy=Iy,mass=mass,auxmass=auxmass,dm=dm,total=total,dead=dead[0],live=live,p=p,N=N,reac=reac,resid=np.max(np.abs(resid)),stress=stress,cap=cap,Fe=Fe,Fcr=Fcr,fs=fs,minfs=minfs,delta=delta,bound=bound,err=err,forceerr=forceerr,beamw=w,beamM=M,beamV=V,bs=bs,bv=bv,bd=bd,bfs=bfs,sm=sm,sv=sv,du=du,tfs=tfs,slend=slend,local=local,ok=minfs>=target and bound<=.025 and localok and slend<=300 and np.all(self.L[N< -1e-6]/np.sqrt(np.minimum(Ix,Iy)[N< -1e-6]/A[N< -1e-6])<=200))

def search(m,target):
 best=None
 for dt in [.04,.05,.06]:
  sec=[(4,4,.1875)]*4+[(3,4,.1875)]+AUX;r=m.calc(sec,dt,target)
  if not r['ok']:continue
  for _ in range(3):
   changed=False
   for g in [4,1,2,3,0]:
    for s in sorted(BEAM if g==4 else SQ,key=unitmass):
     cand=sec.copy();cand[g]=s;rr=m.calc(cand,dt,target)
     if rr['ok'] and rr['total']<r['total']-1e-6:sec=cand;r=rr;changed=True;break
   if not changed:break
  if best is None or r['total']<best['total']:best=r
 return best
if __name__=='__main__':
 base=Model(6,2.5);baseline=base.calc([(4,4,.1875)]*4+[(3,4,.1875)]+AUX,.05,2.2);cases=[('Baseline',base,baseline)]
 for kind,n,h in itertools.product(['Pratt','Howe','X'],[4,6,8],[2.,2.5,3.]):
  m=Model(n,h,kind);r=search(m,2.2)
  if r:cases.append((f'{kind}-{n}-{h:g}',m,r));print(cases[-1][0],round(r['total'],2),round(r['minfs'],3),round(r['bound']*1000,2),flush=True)
 label,m,r=min((c for c in cases if c[2]['ok']),key=lambda c:c[2]['total']);print('FINAL',label,r['sec'],r['deck'],r['total'],r['minfs'],r['bound'],flush=True)
 from report import export
 export(cases,label,m,r)
