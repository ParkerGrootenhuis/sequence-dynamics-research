import matplotlib.pyplot as plt
import csv
from pathlib import Path
from statistics import mean
rows=list(csv.DictReader(open('trajectory.csv')))
fig,axs=plt.subplots(1,2,figsize=(11,5.4))
fig.subplots_adjust(left=.08,right=.97,bottom=.17,top=.75,wspace=.27)
fig.patch.set_facecolor('#fcfbf7')
ink='#1e3549'
fig.text(.055,.91,'From the same three digits, five different trajectories',fontsize=19,color=ink,weight='bold')
fig.text(.055,.837,'Seed 103 in each base. Each point averages 10,000 consecutive states.',fontsize=12,color=ink)
colors=['#aa4e1c','#007867','#50428e','#2477ab','#bf486d']
for i,b in enumerate([6,10,18,34,66]):
    a=axs[int(b>10)]
    v=[float(r['mean_last_window']) for r in rows if int(r['base'])==b and int(r['step'])]
    a.plot(range(10,501,10),[mean(v[j:j+10]) for j in range(0,500,10)],lw=2.3,color=colors[i],label=f'Base {b}')
for ax in axs:
    ax.set_facecolor('#fcfbf7')
    ax.set_ylim(bottom=0)
    ax.set_xlim(0,505)
    ax.legend(frameon=False,loc='upper left',ncol=2,fontsize=9)
    ax.set_ylabel('Mean digit count',color=ink)
    ax.set_xlabel('Steps from 103 (thousands)',color=ink)
    ax.spines[['top','right','left']].set_visible(False)
    ax.grid(axis='y',color='#d6dfe4')
    ax.set_axisbelow(True)
    ax.tick_params(colors=ink)
axs[0].set_ylim(0,500)
fig.savefig('Family_103.png',dpi=150)
