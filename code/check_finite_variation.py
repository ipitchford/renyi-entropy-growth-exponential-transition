from pathlib import Path
import mpmath as mp,json
mp.mp.dps=60

def delta2(p,t,eta):
 Z=1-eta*mp.exp(-t)/(1+eta)
 def g(s):
  if s<=t: return s*mp.exp(-s)
  if s<=2*t: return mp.exp(-s)*(2*t-s+2*(-mp.expm1(-eta*(s-t)))/eta)
  return mp.exp(-s-eta*(s-2*t))*(s-2*t+2*(-mp.expm1(-eta*t))/eta)
 If=(1-mp.exp(-p*t)+mp.exp(-p*t)/(1+eta))/p
 Ig=mp.quad(lambda s:g(s)**p,[0,t,2*t,mp.inf])
 return (mp.log(Ig)-mp.log(If)-p*mp.log(Z))/(1-p)

def deriv(p,t):
 a=p+1
 I=mp.quad(lambda u:u**2*(t+u)**(p-1)*mp.exp(-p*u),[0,mp.inf])
 D=p*mp.exp(-t)+mp.exp(-p*t)-p*p**a/mp.gamma(a)*mp.exp(-p*t)*I
 return D/(1-p)
out=[]
for pstr,tstr in [('0.5','1'),('0.5','4'),('0.8','60'),('2','1'),('3','4')]:
 p=mp.mpf(pstr);t=mp.mpf(tstr)
 base=(mp.log(mp.gamma(p+1))-p*mp.log(p))/(1-p)
 theoretical=deriv(p,t)
 estimates=[]
 for etastr in ['0.001','0.00001']:
  eta=mp.mpf(etastr);est=(delta2(p,t,eta)-base)/eta
  estimates.append({'eta':etastr,'finite_difference':mp.nstr(est,25),'error':mp.nstr(est-theoretical,10)})
 rec={'p':pstr,'t':tstr,'derivative':mp.nstr(theoretical,25),'checks':estimates}
 out.append(rec);print(json.dumps(rec),flush=True)
Path(__file__).with_name('finite_variation_checks.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print('p2 exact sanity',mp.nstr(deriv(2,1)+2*mp.exp(-2)*(mp.e-2),25))
