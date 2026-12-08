import os, geopandas as gpd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from matplotlib.lines import Line2D

p = os.path.join(os.path.dirname(gpd.__file__), 'datasets', 'naturalearth_lowres', 'naturalearth_lowres.shp')
g = gpd.read_file(p)
SEA="#CFE0DC"; FOREST="#1A2E1A"; GREEN="#2D5A27"; ORANGE="#E8834A"
visited = {"Netherlands","Belgium","France","Germany","Switzerland","Italy","Austria","Luxembourg"}

fig = plt.figure(figsize=(16,9), dpi=150, facecolor=SEA)
ax1 = fig.add_axes([0.0,0.0,0.56,1.0]); ax2 = fig.add_axes([0.58,0.04,0.40,0.92])

def base(ax, xlim, ylim):
    ax.set_facecolor(SEA)
    g[~g.name.isin(visited)].plot(ax=ax,color="#DCD5C7",edgecolor="white",linewidth=0.8)
    g[g.name.isin(visited)].plot(ax=ax,color="#FBF8F1",edgecolor="#B9C7B1",linewidth=1.0)
    ax.set_aspect(1.5,adjustable="datalim"); ax.set_xlim(*xlim); ax.set_ylim(*ylim)
    ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values(): s.set_visible(False)

def path(ax,pts,color,lw,ls="-",z=5):
    xs,ys=zip(*pts); ax.plot(xs,ys,color=color,lw=lw,ls=ls,solid_capstyle="round",dash_capstyle="round",zorder=z)

car=[(4.90,52.37),(4.40,51.22),(3.72,51.05),(2.35,48.86),(7.36,48.08),(7.85,47.99)]
camper_out=[(7.85,47.99),(7.59,47.56),(7.45,46.95),(7.86,46.69),(7.91,46.59),(8.34,46.57),(8.42,46.57),(8.59,46.63),
            (9.00,46.72),(9.53,46.85),(9.33,46.51),(9.40,46.32)]
camper_back=[(9.40,46.32),(9.33,46.51),(9.53,46.85),(9.52,47.14),(8.54,47.38),(7.85,47.99)]
def dot(ax,x,y,s=170): ax.scatter([x],[y],s=s,color=FOREST,zorder=8,edgecolor="white",linewidth=2)
def lab(ax,x,y,t,ha="left",fs=12,bold=True,style="normal"):
    ax.text(x,y,t,fontsize=fs,fontweight="bold" if bold else "normal",color=FOREST,ha=ha,va="center",zorder=9,style=style,
            bbox=dict(boxstyle="round,pad=0.28",fc="white",ec="none",alpha=0.9))

base(ax2,(6.7,11.3),(45.6,48.4))
path(ax2,camper_out,ORANGE,4.5); path(ax2,camper_back,ORANGE,4,ls=(0,(2,1.6)))
big=[(7.85,47.99,"Freiburg",(0.0,0.2),"center"),(7.91,46.59,"Lauterbrunnen\nday 8",(-0.12,-0.12),"right"),
     (8.59,46.63,"Andermatt · day 9",(0.0,-0.24),"center"),(9.40,46.32,"Chiavenna · day 10",(0.14,-0.12),"left"),
     (9.52,47.14,"Vaduz · day 11",(0.14,0.1),"left")]
for x,y,t,(dx,dy),ha in big: dot(ax2,x,y,200); lab(ax2,x+dx,y+dy,t,ha,fs=12.5)
for x,y,t,dx,dy,ha in [(8.38,46.57,"Grimsel & Furka passes",0.0,0.22,"center"),(9.53,46.85,"Chur",0.12,0.0,"left"),
                        (7.45,46.95,"Bern",-0.1,0.0,"right"),(7.59,47.56,"Basel",-0.1,0.0,"right"),(8.54,47.38,"Zurich",-0.1,0.0,"right")]:
    ax2.scatter([x],[y],s=60,color=FOREST,zorder=8,edgecolor="white",linewidth=1.2); lab(ax2,x+dx,y+dy,t,ha,fs=10.5,bold=False,style="italic")
ax2.text(8.1,45.75,"ITALY",fontsize=12,color="#8E9C88",fontweight="bold",ha="center",zorder=3)
ax2.text(9.3,47.85,"SWITZERLAND",fontsize=12,color="#8E9C88",fontweight="bold",ha="center",zorder=3)
ax2.text(10.65,46.75,"AUSTRIA",fontsize=12,color="#8E9C88",fontweight="bold",ha="center",zorder=3)
x0,x1=ax2.get_xlim(); y0,y1=ax2.get_ylim()
for s in ax2.spines.values(): s.set_visible(True); s.set_color(FOREST); s.set_linewidth(1.4); s.set_linestyle("--")

base(ax1,(-1.2,11.8),(45.4,53.2))
path(ax1,car,GREEN,4); path(ax1,camper_out,ORANGE,4); path(ax1,camper_back,ORANGE,3.5,ls=(0,(2,1.6)))
ax1.add_patch(Rectangle((x0,y0),x1-x0,y1-y0,fill=False,ec=FOREST,lw=1.4,ls="--",zorder=6))
for (x,y,t,ha,dx,dy) in [(4.90,52.37,"Amsterdam · days 1–2","left",0.25,0.0),(3.72,51.05,"Ghent · day 3","right",-0.25,-0.1),
                         (2.35,48.86,"Paris · days 4–5","right",-0.25,0.0),(7.85,47.99,"Freiburg · days 6–7, 11","left",0.0,0.0)]:
    dot(ax1,x,y)
    if t.startswith("Freiburg"): lab(ax1,x-0.5,y+0.75,t,"right")
    else: lab(ax1,x+dx,y+dy,t,ha)
for (x,y,t,ha,dx,dy) in [(4.40,51.22,"Antwerp","left",0.2,0.15),(7.36,48.08,"Colmar","right",-0.2,-0.25)]:
    ax1.scatter([x],[y],s=55,color=FOREST,zorder=8,edgecolor="white",linewidth=1.2); lab(ax1,x+dx,y+dy,t,ha,fs=10,bold=False,style="italic")
ax1.text((x0+x1)/2,y0-0.1,"Alps close-up →",fontsize=10.5,color=FOREST,style="italic",ha="center",va="top",zorder=9)
for t,x,y in [("NETHERLANDS",5.9,52.9),("BELGIUM",4.6,50.45),("FRANCE",1.4,47.4),("GERMANY",9.4,50.6)]:
    ax1.text(x,y,t,fontsize=10,color="#8E9C88",fontweight="bold",ha="center",zorder=3)
leg=[Line2D([0],[0],color=GREEN,lw=4,label="By car · days 1–7"),
     Line2D([0],[0],color=ORANGE,lw=4,label="By camper · days 8–11"),
     Line2D([0],[0],color=ORANGE,lw=3.5,ls=(0,(2,1.6)),label="Return leg · day 11")]
ax1.legend(handles=leg,loc="lower left",bbox_to_anchor=(0.03,0.03),frameon=True,facecolor="white",edgecolor="none",fontsize=12)
plt.savefig("route_map.png",facecolor=SEA)
print("ok")
