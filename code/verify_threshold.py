from pathlib import Path
import mpmath as mp
import json
mp.mp.dps=90

def scaled_D(t,p,n):
 m=n-1;b=m*(1-p);C=mp.factorial(n)*p**(-b)/mp.gamma(n-b)
 A=(p*t)**(n+1)*mp.hyperu(n+1,n+2-b,p*t)
 return 1+m*p*mp.exp(-(1-p)*t)-C*t**(-b)*A

out=[]
for n,pstr in [(2,'0.2'),(2,'0.5'),(2,'0.8'),(2,'0.9'),(2,'0.95'),(2,'0.99'),(3,'0.5'),(3,'0.9'),(5,'0.9'),(10,'0.95')]:
 p=mp.mpf(pstr);m=n-1;b=m*(1-p);C=mp.factorial(n)*p**(-b)/mp.gamma(n-b);T=C**(1/b)
 lo=T*mp.mpf('1e-8'); hi=T
 assert scaled_D(lo,p,n)<0 and scaled_D(hi,p,n)>0
 # Use bracketing, avoiding loss at extreme near-affine t=0.
 for k in range(180):
  mid=(lo+hi)/2
  if scaled_D(mid,p,n)>0:hi=mid
  else:lo=mid
 root=(lo+hi)/2
 approx0=mp.exp(mp.digamma(n))*n**(1/b)
 approx1=T-(n+1)/p
 approx2=approx1+(b+1)*(n+1)/(2*p*p*T)
 rec={'n':n,'p':pstr,'threshold':mp.nstr(root,40),'T':mp.nstr(T,40),'T_minus_root':mp.nstr(T-root,25),'mu':mp.nstr((n+1)/p,25),'relative_leading_error':mp.nstr(approx0/root-1,12),'additive_refinement_error':mp.nstr(approx2-root,12),'residual':mp.nstr(scaled_D(root,p,n),8)}
 out.append(rec);print(json.dumps(rec),flush=True)
Path(__file__).with_name('threshold_checks.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
