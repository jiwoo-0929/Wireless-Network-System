import math, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from pathlib import Path
from runpy import run_path
import csv
ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'results'
OUT.mkdir(exist_ok=True)
airtime = run_path(str(ROOT / 'code.py'))['airtime']

def write_data(name, headers, rows):
    with (OUT / (name + '.csv')).open('w', newline='') as stream:
        writer = csv.writer(stream)
        writer.writerow(headers)
        writer.writerows(rows)

B,O,A='#257de0','#f47230','#00b894'
G='#6b6b6b'
plt.rcParams.update({'font.family':'DejaVu Serif','font.size':9,'axes.spines.top':False,'axes.spines.right':False,
 'axes.grid':True,'grid.color':'#e6e6e6','grid.linewidth':0.6,'axes.edgecolor':'#555','lines.linewidth':2,'legend.frameon':False,'savefig.dpi':300})
def save(f,n): f.tight_layout(); f.savefig(OUT / (n.removeprefix('fig_').replace('speed', 'mobility') + '.png'),bbox_inches='tight'); plt.close(f)

# Fig A fleet size
N=np.linspace(10,40,301)
f,(a1,a2)=plt.subplots(1,2,figsize=(7,2.7))
a1.plot(N,0.168*N,color=B,label='Hazard-active uplink demand')
a1.plot(N,0.20*N,color=O,ls='--',label='Uplink target (25% margin)')
a1.axhline(2.0,color=G,lw=1,ls=':',label='Original 2.00 Mb/s target')
a1.plot([11.9],[2.0],'o',color=B,ms=6,mec='white',mew=1.5)
a1.annotate('11.9 robots',(11.9,2.0),xytext=(15,0.6),fontsize=8,arrowprops=dict(arrowstyle='-',color=G,lw=0.7))
a1.set_xlabel('Fleet size N (robots)'); a1.set_ylabel('Application rate (Mb/s)'); a1.set_title('(a) Uplink demand and target',fontsize=9)
a1.set_xlim(10,40); a1.set_ylim(0,8.5); a1.legend(fontsize=7,loc='upper left')
a2.plot(N,100*N*airtime(1000,'R1',1),color=B,label='R1 direct, 6 Mb/s')
a2.plot(N,100*N*airtime(1000,'R2',1),color=O,label='R2 relay, 18 + 36 Mb/s')
a2.axhline(80,color=G,lw=1,ls='--',label='80% planning limit')
for n,c in [(19.9,B),(26.6,O)]:
    a2.plot([n],[80],'o',color=c,ms=6,mec='white',mew=1.5); a2.annotate(f'{n} robots',(n,80),xytext=(n+0.8,64 if c==B else 92),fontsize=8,arrowprops=dict(arrowstyle='-',color=G,lw=0.7))
a2.set_xlabel('Fleet size N (robots)'); a2.set_ylabel('Channel airtime (%)'); a2.set_title('(b) One-cell airtime, L = 1,000 B',fontsize=9)
a2.set_xlim(10,40); a2.set_ylim(0,170); a2.legend(fontsize=7,loc='upper left')
save(f,'fig_fleet')

# Fig B distance
d=np.linspace(5,150,600)
fspl=lambda d:20*np.log10(d/1000)+20*np.log10(5000)+32.44
pr=20-fspl(d)-15
f,a=plt.subplots(figsize=(6.2,2.8))
a.plot(d,pr+66,color=B,label='48 Mb/s (P$_{sens}$ = −66 dBm)')
a.plot(d,pr+82,color=O,label='6 Mb/s (P$_{sens}$ = −82 dBm)')
a.axhline(0,color=G,lw=1,ls='--',label='Zero margin')
for x in [40,81]: a.axvline(x,color='#aaa',lw=0.8,ls=':')
a.text(40.8,19,'normal edge\n40 m',fontsize=7.5,color=G,va='top'); a.text(81.8,19,'fallback\n81 m',fontsize=7.5,color=G,va='top')
for x,c in [(16.9,B),(106.9,O)]:
    a.plot([x],[0],'o',color=c,ms=6,mec='white',mew=1.5); a.annotate(f'{x} m',(x,0),xytext=(x+3,-6),fontsize=8)
a.plot([81],[2.41],'s',color=O,ms=6,mec='white',mew=1.5); a.annotate('+2.41 dB',(81,2.41),xytext=(86,6),fontsize=8)
a.set_xlabel('Robot–AP distance d (m), L = 15 dB'); a.set_ylabel('Link margin (dB)'); a.set_xlim(5,150); a.set_ylim(-25,25)
a.legend(fontsize=7.5,loc='lower left'); save(f,'fig_distance')

# Fig C payload
Ls=np.arange(100,2501)
r1=[100*airtime(L,'R1') for L in Ls]; r2=[100*airtime(L,'R2') for L in Ls]
f,a=plt.subplots(figsize=(6.2,2.9))
a.plot(Ls,r1,color=B,label='R1 direct'); a.plot(Ls,r2,color=O,label='R2 relay')
a.axhline(80,color=G,lw=1,ls='--',label='80% planning limit')
a.axvline(1472,color=G,lw=1,ls=':',label='No fragmentation, L ≤ 1,472 B')
a.axvline(1937,color='#999',lw=1,ls='-.',label='Interval + T$_{E2E}$ = 100 ms (R1)')
a.plot([1000],[40.2],'o',color=B,ms=6,mec='white',mew=1.5); a.plot([1000],[30.0],'o',color=O,ms=6,mec='white',mew=1.5)
a.annotate('design point 1,000 B\n40.2% / 30.0%',(1000,35),xytext=(620,58),fontsize=7.5,arrowprops=dict(arrowstyle='-',color=G,lw=0.7))
a.annotate('121 B / 134 B',(128,80),xytext=(260,90),fontsize=7.5,arrowprops=dict(arrowstyle='-',color=G,lw=0.7))
a.set_xlabel('Status payload L (B), 160 kb/s per robot, 10 robots'); a.set_ylabel('Channel airtime (%)'); a.set_xlim(0,2500); a.set_ylim(0,105)
a.legend(fontsize=7,loc='upper center',bbox_to_anchor=(0.5,-0.2),ncol=3); save(f,'fig_payload')

# Fig D speed
v=np.linspace(0.5,10,200); rho=10/6000
lam=2*(v/3.6)*rho*60/math.pi*60
f,a=plt.subplots(figsize=(6.2,2.7))
a.plot(v,lam,color=B,label='Update on AP change (both directions)')
a.axhline(600,color=O,ls='--',label='Periodic update, 1 s timer')
for s,val in [(2.5,2.65),(5,5.31),(10,10.61)]:
    a.plot([s],[val],'o',color=B,ms=6,mec='white',mew=1.5); a.annotate(f'{val}/min',(s,val),xytext=(s-0.3,val*2.2),fontsize=8)
a.set_yscale('log'); a.set_ylim(0.3,2000); a.set_xlim(0,10.5)
a.set_xlabel('Robot speed v (km/h), ρ = 10/6,000 robots/m², L = 60 m'); a.set_ylabel('Location updates per minute (log)')
a.legend(fontsize=7.5,loc='lower right'); save(f,'fig_speed')

# Fig E handoff
H=np.linspace(0,10,201); k=10**(H/20); x=(25+75*k)/(1+k); res=-41.42-20*np.log10(x-25)+72
f,(a1,a2)=plt.subplots(1,2,figsize=(7,2.7))
a1.plot(H,x,color=B,label='Trigger position')
a1.axhline(58.81,color=G,lw=1,ls='--',label='AP1 reaches −72 dBm (58.81 m)')
a1.set_xlabel('Handoff margin H (dB)'); a1.set_ylabel('Trigger position x (m)'); a1.set_title('(a) Where the robot switches',fontsize=9)
a2.plot(H,res,color=O,label='AP1 RSS above −72 dBm')
a2.axhline(0,color=G,lw=1,ls='--',label='Planning threshold')
a2.axvline(6.40,color='#999',lw=0.8,ls=':'); a2.text(6.55,2.3,'H = 6.40 dB',fontsize=7.5,color=G)
for h,c,ax,yv in [(0,B,a1,50.0),(3,B,a1,54.27),(6,B,a1,58.31),(8,B,a1,60.76)]:
    ax.plot([h],[yv],'o',color=c,ms=5.5,mec='white',mew=1.2)
for h,yv in [(0,2.62),(3,1.25),(6,0.13),(8,-0.49)]:
    a2.plot([h],[yv],'o',color=O,ms=5.5,mec='white',mew=1.2)
a2.annotate('3 dB: +1.25 dB',(3,1.25),xytext=(3.4,1.9),fontsize=7.5)
a2.set_xlabel('Handoff margin H (dB)'); a2.set_ylabel('Serving reserve (dB)'); a2.set_title('(b) Serving AP reserve at trigger',fontsize=9)
a1.legend(fontsize=7,loc='upper left'); a2.legend(fontsize=7,loc='lower left'); a2.set_ylim(-1.5,3.2)
save(f,'fig_handoff')

write_data('fleet', ['robots','active_UL_Mbps','UL_target_Mbps','DL_Mbps','DL_target_Mbps','direct_airtime_pct','relay_airtime_pct'],
           [(n,.168*n,.20*n,.008*n,.01*n,100*airtime(1000,'R1',n),100*airtime(1000,'R2',n)) for n in N])
write_data('distance',['distance_m','48_Mbps_margin_dB','6_Mbps_margin_dB'],
           zip(d,pr+66,pr+82))
write_data('payload',['payload_B','direct_airtime_pct','relay_airtime_pct'],zip(Ls,r1,r2))
speeds = sorted(set(v) | {2.5,5,10})
write_data('mobility',['speed_kmh','one_way_crossings_min','two_way_updates_min','periodic_updates_min'],
           [(s,(s/3.6)*rho*3600/math.pi,2*(s/3.6)*rho*3600/math.pi,600) for s in speeds])
write_data('handoff',['margin_dB','position_m','serving_dBm','target_dBm','serving_reserve_dB'],
           zip(H,x,res-72,res-72+H,res))
