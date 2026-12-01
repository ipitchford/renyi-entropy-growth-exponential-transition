from pathlib import Path
import mpmath as mp,json
mp.mp.dps=80
out=[]
for n,pstr,tstr in [(2,'0.5','3.362560663411984713365423529845052907083'),(2,'0.8','53.36369418431258596945269013144345945316'),(2,'0.9','1676.879584847131055680790620016630267695'),(2,'0.95','1657340.8580371332003643070531696099345'),(3,'0.9','647.9509727587469043133052496611063279683')]:
 p=mp.mpf(pstr);threshold=mp.mpf(tstr);m=n-1;b=m*(1-p);C=mp.factorial(n)*p**(-b)/mp.gamma(n-b);T=C**(1/b)
 def eq(t):
  A=(p*t)**n*mp.hyperu(n,n+1-b,p*t)
  return 1+m*mp.exp(-(1-p)*t)-C*t**(-b)*A
 lo=threshold;hi=T
 assert eq(lo)<0 and eq(hi)>0
 for _ in range(150):
  mid=(lo+hi)/2
  if eq(mid)>0:hi=mid
  else:lo=mid
 u=(lo+hi)/2
 A=(p*u)**(n+1)*mp.hyperu(n+1,n+2-b,p*u)
 F=1+m*p*mp.exp(-(1-p)*u)-C*u**(-b)*A
 L=mp.exp(-p*u)*F/(1-p)
 approxu=T-n/p+(b+1)*n/(2*p*p*T)
 approxL=m*mp.exp(n-p*T)/(p*T)
 rec={'n':n,'p':pstr,'optimal_hinge':mp.nstr(u,35),'hinge_minus_threshold':mp.nstr(u-threshold,25),'maximum_first_variation':mp.nstr(L,18),'optimal_hinge_asymptotic_error':mp.nstr(approxu-u,12),'gain_asymptotic_relative_error':mp.nstr(approxL/L-1,12)}
 out.append(rec);print(json.dumps(rec),flush=True)
Path(__file__).with_name('optimal_hinge_checks.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
