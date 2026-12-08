"""Reproduce Group 5's five parameter sweeps. Units follow the labelled CSV columns."""
from pathlib import Path
from math import ceil, log10, pi
import csv
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = Path(__file__).resolve().parent / "results"
OUT.mkdir(exist_ok=True)
plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.prop_cycle": plt.cycler(color=["#14547a", "#b54f1c", "#447343"])})
def chart(name, header, rows, xlab, ylab, series, limit=None, vertical=None):
    with (OUT / (name + ".csv")).open("w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(rows)
    fig, ax = plt.subplots(figsize=(6.65, 2.9), layout="constrained")
    for index, label, marker in series:
        ax.plot([r[0] for r in rows], [r[index] for r in rows], label=label, marker=marker,
                markevery=None if len(rows)<40 else [0,len(rows)-1], linewidth=2)
    if limit:
        ax.axhline(limit[0], color="#535a62", linestyle="--", label=limit[1])
    if vertical:
        ax.axvline(vertical[0], color="#777", linestyle=":", label=vertical[1])
    ax.set(xlabel=xlab, ylabel=ylab)
    ax.grid(axis="y", alpha=.22)
    ax.legend(frameon=False, fontsize=8, loc="best")
    fig.savefig(OUT / (name + ".png"), dpi=190)
    plt.close(fig)

fleet = [(n,.168*n,.20*n,.008*n,.01*n) for n in (10,20,40)]
chart("fleet",["robots","active_UL_Mbps","UL_target_Mbps","DL_Mbps","DL_target_Mbps"],
      fleet,"Fleet size (robots)","Application rate (Mb/s)",[(1,"Hazard-active uplink","o"),(2,"Uplink target","s"),(4,"Downlink target","^")])
def rx(distance, loss=15):
    return 20 - (32.44 + 20*log10(5000) + 20*log10(distance/1000)) - loss
distance=[(d,rx(d)+66,rx(d)+82) for d in range(10,82)]
chart("distance",["distance_m","48_Mbps_margin_dB","6_Mbps_margin_dB"],distance,
      "Robot–AP distance (m)","Link margin (dB)",[(1,"48 Mb/s","o"),(2,"6 Mb/s","s")],(0,"Sensitivity threshold"))
def exchange(payload, rate):
    # IP payload includes the UDP header only once. Fragment data limit is 1480 B.
    remaining=payload+8
    duration=0
    while remaining:
        chunk=min(remaining,1480)
        remaining-=chunk
        frame=chunk+20+36
        symbols=ceil((16+8*frame+6)/(rate*4))
        duration+=34+67.5+20+4*symbols+16+44
    return duration
def occupancy(payload, rates):
    status=sum(exchange(payload,r) for r in rates)
    short=sum(exchange(100,r) for r in rates)
    return 10*((20000/payload)*status+20*short)/10000
sizes=sorted(set(range(100,2501,5))|{1472,1473})
payload=[(s,occupancy(s,[6]),occupancy(s,[18,36])) for s in sizes]
chart("payload",["payload_B","direct_airtime_pct","relay_airtime_pct"],payload,"Status payload (B)",
      "Channel occupancy (%)",[(1,"R1 direct",""),(2,"R2 shared relay","")],(80,"Planning limit"),(1472,"MTU payload limit"))
speeds=[(v,60*(v/3.6)*(10/6000)*60/pi,120*(v/3.6)*(10/6000)*60/pi) for v in (2.5,5,10)]
chart("mobility",["speed_kmh","one_way_crossings_min","two_way_updates_min"],speeds,"Robot speed (km/h)",
      "Fleet events per minute",[(1,"One direction","o"),(2,"Both directions","s")])
def position(h):
    k=10**(h/20)
    return (25+75*k)/(1+k)
handoff=[(h,position(h),rx(position(h)-25),rx(75-position(h))) for h in [0,3,6,8]]
chart("handoff",["margin_dB","position_m","serving_dBm","target_dBm"],handoff,
      "Required target advantage (dB)","Trigger position x (m)",[(1,"AP1 → AP2 trigger","o")],(25+10**((72+rx(1))/20),"Serving AP reaches −72 dBm"))
assert round(occupancy(1000,[6]),1)==40.2 and round(occupancy(1000,[18,36]),1)==30.0
assert round(distance[-1][2],2)==2.41 and round(position(3),2)==54.27
assert round(speeds[1][2],2)==5.31
