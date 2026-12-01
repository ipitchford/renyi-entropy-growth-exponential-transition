import mpmath as mp, json, time
from pathlib import Path
mp.mp.dps=65
start=time.time()

def scaled_D(n,p,t):
 p=mp.mpf(p);t=mp.mpf(t);m=n-1;b=m*(p-1);a=p*m+1
 C=mp.factorial(n)*p**b/mp.gamma(a)
 moment=p**(n+1)*t**(n+b+1)*mp.hyperu(n+1,n+b+2,p*t)
 return 1+m*p*mp.exp((p-1)*t)-C*moment

def L(n,p,t):
 p=mp.mpf(p);t=mp.mpf(t);m=n-1
 if p==1:
  elog=mp.log(t)+mp.exp(t)*sum(mp.expint(k,t) for k in range(1,n+2))
  return m*mp.exp(-t)*(n*(elog-mp.digamma(n))-t-1)
 return mp.exp(-p*t)*scaled_D(n,p,t)/(1-p)

def root(n,p):
 p=mp.mpf(p);m=n-1;b=m*(1-p)
 C=mp.factorial(n)*p**(-b)/mp.gamma(p*m+1);T=C**(1/b)
 lo=mp.mpf('1e-6');hi=T
 assert scaled_D(n,p,lo)<0
 assert scaled_D(n,p,hi)>0
 for i in range(160):
  mid=mp.sqrt(lo*hi)
  if scaled_D(n,p,mid)>0:hi=mid
  else:lo=mid
 return (lo+hi)/2,T

results=[]
for n in [2,3,5]:
 for p in ['.25','.5','.75','.9','1','1.5','2','4']:
  row={'n':n,'p':p,'derivatives':{str(t):mp.nstr(L(n,p,t),35) for t in ['.1','1','5']}}
  if mp.mpf(p)<1:
   t,T=root(n,p)
   row.update({'threshold':mp.nstr(t,35),'T':mp.nstr(T,35),'threshold_over_T':mp.nstr(t/T,20),'sign_at_half_root':int(mp.sign(scaled_D(n,p,t/2))),'sign_at_twice_root':int(mp.sign(scaled_D(n,p,2*t)))})
  else:assert all(mp.mpf(z)<0 for z in row['derivatives'].values())
  results.append(row)
  print(row,flush=True)

# Independent finite difference from explicitly integrated twofold convolution.
def delta2(p,t,eps):
 p=mp.mpf(p);t=mp.mpf(t);eps=mp.mpf(eps);a=1+eps
 Z=1-mp.exp(-t)+mp.exp(-t)/a
 def H(s):
  if s<=t:return s*mp.exp(-s)
  if s<=2*t:return mp.exp(-s)*(2*t-s-2*mp.expm1(-eps*(s-t))/eps)
  return mp.exp(-s-eps*(s-2*t))*(s-2*t-2*mp.expm1(-eps*t)/eps)
 if p==1:
  g=lambda s:H(s)/Z**2
  hg=-mp.quad(lambda s:g(s)*mp.log(g(s)) if s else mp.mpf(0),[0,t,2*t,mp.inf])
  f=lambda x:mp.exp(-x-eps*max(x-t,0))/Z
  hf=-mp.quad(lambda x:f(x)*mp.log(f(x)),[0,t,mp.inf])
  return hg-hf
 intH=mp.quad(lambda s:H(s)**p,[0,t,2*t,mp.inf])
 inth=(1-mp.exp(-p*t)+mp.exp(-p*t)/a)/p
 return (mp.log(intH)-mp.log(inth)-p*mp.log(Z))/(1-p)

def delta0(p):
 p=mp.mpf(p)
 if p==1:return mp.euler
 return (mp.loggamma(p+1)-p*mp.log(p))/(1-p)
checks=[]
for p,t in [('.5','1'),('.5','10'),('1','1'),('2','1'),('4','3')]:
 e=mp.mpf('1e-5');base=delta0(p)
 fd=(delta2(p,t,e)-base)/e
 fdh=(delta2(p,t,e/2)-base)/(e/2)
 extrap=2*fdh-fd;expected=L(2,p,t)
 row={'p':p,'t':t,'kernel':mp.nstr(expected,35),'forward_extrapolation':mp.nstr(extrap,35),'absolute_error':mp.nstr(abs(extrap-expected),20),'relative_error':mp.nstr(abs((extrap-expected)/expected),20)}
 assert abs((extrap-expected)/expected)<mp.mpf('1e-7')
 checks.append(row);print('FD',row,flush=True)

out={'precision_decimal_digits':mp.mp.dps,'elapsed_seconds':time.time()-start,'kernel_checks':results,'finite_difference_checks':checks}
(Path(__file__).resolve().parent / 'independent_numerical_audit.json').write_text(json.dumps(out,indent=2))
print('DONE',time.time()-start,flush=True)
