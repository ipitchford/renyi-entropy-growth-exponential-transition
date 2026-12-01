"""Reproduce the two-panel entropy phase figure and threshold data.

Solid curves solve the exact beta-gamma kernel equation numerically using
SciPy's confluent hypergeometric U function. No asymptotic substitution is
used for a solid curve. Dashed curves show the stated p -> 1 leading formula,
only for p >= .72. The high-precision table uses mpmath with 90 decimal digits.
Run: python figures/make_phase_figure.py (from the bundle directory).
"""
from pathlib import Path
import csv
import math
import numpy as np
from scipy import special, optimize
import mpmath as mp
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

OUT=Path(__file__).resolve().parent
mp.mp.dps=90

def exact_scaled(n,p,t):
    if t==0:return 0.0
    m=n-1;b=m*(p-1);a=p*m+1
    moment=(p**(n+1)*t**(n+b+1)
            *special.hyperu(n+1,n+b+2,p*t))
    C=math.exp(special.gammaln(n+1)+b*math.log(p)-special.gammaln(a))
    value=1+m*p*math.exp((p-1)*t)-C*moment
    if not np.isfinite(value):
        return float(exact_scaled_mp(n,mp.mpf(str(p)),mp.mpf(str(t))))
    return value

def exact_scaled_mp(n,p,t):
    m=n-1;b=m*(p-1);a=p*m+1
    moment=p**(n+1)*t**(n+b+1)*mp.hyperu(n+1,n+b+2,p*t)
    C=mp.factorial(n)*p**b/mp.gamma(a)
    return 1+m*p*mp.exp((p-1)*t)-C*moment

def threshold(n,p):
    m=n-1;b=m*(1-p)
    logC=special.gammaln(n+1)-b*math.log(p)-special.gammaln(p*m+1)
    T=math.exp(logC/b)
    lo=.1
    while exact_scaled(n,p,lo)>=0:lo/=2
    return optimize.brentq(lambda t:exact_scaled(n,p,t),lo,T,xtol=1e-11,rtol=2e-12)

def threshold_mp(n,pstring):
    p=mp.mpf(pstring);m=n-1;b=m*(1-p)
    C=mp.factorial(n)*p**(-b)/mp.gamma(p*m+1)
    T=C**(1/b);lo=mp.mpf('.000001');hi=T
    for _ in range(220):
        mid=mp.sqrt(lo*hi)
        if exact_scaled_mp(n,p,mid)>0:hi=mid
        else:lo=mid
    return (lo+hi)/2,T

palette={2:'#6B3C74',3:'#147D82',5:'#B58429'}
pgrid=np.linspace(.25,.9,64)
curves={n:np.array([threshold(n,p) for p in pgrid]) for n in palette}
with (OUT/'threshold_curves.csv').open('w',newline='') as f:
    writer=csv.writer(f);writer.writerow(['n','p','numerical_threshold','method'])
    for n in palette:
        for p,t in zip(pgrid,curves[n]):writer.writerow([n,format(p,'.16g'),format(t,'.16g'),'exact kernel; scipy hyperu; brentq'])

stats=[]
for pstring in ['.5','.8','.9','.95','.99']:
    t,T=threshold_mp(2,pstring);p=mp.mpf(pstring)
    lead=mp.exp(mp.digamma(2))*mp.power(2,1/(1-p))
    stats.append({'n':2,'p':pstring,'threshold':mp.nstr(t,60),'T_p':mp.nstr(T,60),
                  'leading_asymptotic':mp.nstr(lead,60),
                  'ratio_to_leading':mp.nstr(t/lead,35),
                  'T_minus_threshold':mp.nstr(T-t,35),
                  'working_precision_decimal_digits':90})
with (OUT/'threshold_table_90digits.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=stats[0].keys());w.writeheader();w.writerows(stats)

plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,
    'axes.titlesize':12,'axes.labelsize':11,'axes.edgecolor':'#697078',
    'text.color':'#30343B','axes.labelcolor':'#30343B','xtick.color':'#50565D',
    'ytick.color':'#50565D','pdf.fonttype':42,'ps.fonttype':42,
    'axes.spines.top':False,'axes.spines.right':False,
    'savefig.facecolor':'white'})
fig,axes=plt.subplots(1,2,figsize=(11.2,4.7),gridspec_kw={'width_ratios':[1.12,1]})
fig.subplots_adjust(left=.075,right=.985,top=.83,bottom=.20,wspace=.31)
ax=axes[0]
for n,color in palette.items():
    ax.plot(pgrid,curves[n],color=color,lw=2.15,label=fr'$n={n}$')
    pa=np.linspace(.72,.9,80)
    approx=np.exp(special.digamma(n))*n**(1/((n-1)*(1-pa)))
    ax.plot(pa,approx,color=color,lw=1.25,ls=(0,(4,3)),alpha=.72)
ax.set_yscale('log');ax.set_xlim(.25,.9);ax.set_ylim(.3,2600)
ax.set_xlabel(r'R\'enyi order $p$'.replace("R\\'enyi",'Rényi'))
ax.set_ylabel(r'Unique hinge threshold $t_{p,n}$')
ax.set_xticks([.25,.4,.55,.7,.8,.9])
ax.grid(axis='y',which='major',color='#E8E8E5',lw=.65)
ax.set_title('Instability moves into the tail',loc='left',pad=12)
handles=[Line2D([0],[0],color=palette[n],lw=2.15,label=fr'$n={n}$') for n in palette]
handles.append(Line2D([0],[0],color='#727579',lw=1.25,ls=(0,(4,3)),label=r'$p\uparrow1$ asymptotic'))
ax.legend(handles=handles,loc='upper left',frameon=False,fontsize=9.2,handlelength=2.5)
ax.text(-.15,1.12,'A',transform=ax.transAxes,fontweight='bold',fontsize=14,color='#30343B')

ax=axes[1];p=.5;n=2
root=threshold(n,p)
tgrid=np.linspace(0,10,500)
values=np.array([exact_scaled(n,p,t) for t in tgrid])
ax.axhline(0,color='#8E959A',lw=.85)
ax.plot(tgrid,values,color=palette[2],lw=2.15)
ax.fill_between(tgrid,values,0,where=tgrid<=root,color=palette[2],alpha=.10,interpolate=True)
ax.fill_between(tgrid,values,0,where=tgrid>=root,color=palette[3],alpha=.10,interpolate=True)
ax.axvline(root,color='#8E959A',lw=1,ls=(0,(3,3)))
ax.scatter([root],[0],s=30,color=palette[2],zorder=5)
ax.annotate(f'$t_{{p,n}}={root:.5f}$',xy=(root,0),xytext=(3.7,-.037),fontsize=9.6,
    arrowprops={'arrowstyle':'-','color':'#8E959A','lw':.8})
ax.text(1.45,-.013,'decreases',ha='center',va='bottom',fontsize=9,color=palette[2])
ax.text(7.0,.07,'increases',ha='center',va='bottom',fontsize=9,color=palette[3])
ax.text(.02,.97,r'$n=2,\ p=0.5$',transform=ax.transAxes,va='top',fontsize=10)
ax.set_xlabel(r'Hinge location $t$')
ax.set_ylabel(r'Scaled variation $e^{pt}D_{p,n}(t)$')
ax.set_xlim(0,10);ax.set_ylim(-.045,.215)
ax.set_title('One change of sign below Shannon',loc='left',pad=12)
ax.grid(axis='y',color='#E8E8E5',lw=.65)
ax.text(-.18,1.12,'B',transform=ax.transAxes,fontweight='bold',fontsize=14,color='#30343B')
fig.text(.075,.965,'Directional phase transition at the exponential density',fontsize=14.2,fontweight='bold',va='top')
fig.text(.075,.09,r'$D_{p,n}=(1-p)\,\partial_\varepsilon\Delta_{p,n}$; for $p<1$, positive values mean a larger entropy increment.',fontsize=9.4)
fig.text(.075,.045,'Solid curves: numerical roots of the exact kernel. Dashed curves: the leading asymptotic, shown only near p = 1.',fontsize=9.1,color='#60666C')
fig.savefig(OUT/'entropy_phase_transition.pdf',bbox_inches='tight')
fig.savefig(OUT/'entropy_phase_transition.png',dpi=220,bbox_inches='tight')
plt.close(fig)
print('Created PDF, PNG, numerical curve data, and 90-digit working-precision table.')
for row in stats:print(row)
