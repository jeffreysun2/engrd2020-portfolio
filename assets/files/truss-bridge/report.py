from analysis import *
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle
from matplotlib.lines import Line2D
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans','axes.spines.top':False,'axes.spines.right':False,'figure.facecolor':'white','savefig.facecolor':'white'})

def save(fig,name):
 fig.savefig(IMG/(name+'.png'),dpi=180,bbox_inches='tight',pad_inches=.15);plt.close(fig)
def axis(ax):ax.set_aspect('equal');ax.axis('off')
def arrow(ax,x,y,dx,dy,c):ax.annotate('',(x+dx,y+dy),(x,y),arrowprops=dict(arrowstyle='-|>',color=c,lw=1.5,mutation_scale=12))
def dim(ax,x1,y1,x2,y2,text,off=.12):
 ax.annotate('',(x2,y2),(x1,y1),arrowprops=dict(arrowstyle='<->',color='#454545',lw=.8));ax.text((x1+x2)/2,(y1+y2)/2+off,text,ha='center',va='bottom',fontsize=9,bbox=dict(fc='white',ec='none',pad=.5))
def supports(ax,m):
 for k in (0,m.n):
  x=k*m.dx;ax.add_patch(Polygon([(x,0),(x-.13,-.23),(x+.13,-.23)],closed=True,fc='white',ec='black',lw=1));
  if k: 
   for v in [-.07,.07]:ax.add_patch(plt.Circle((x+v,-.28),.045,fc='white',ec='black'))
  ax.plot([x-.22,x+.22],[-.34 if k else -.24]*2,color='black',lw=.8)
def side(ax,m,colors=None,labels=False,support=True,ids=False):
 for i,(a,b,g) in enumerate(m.mem):
  v=m.xy[[a,b]];c=colors[i] if colors is not None else COL[g];ax.plot(*v.T,color=c,lw=2.2,zorder=1)
  if ids:
   xx,yy=v.mean(axis=0); ox,oy=([0,-.14] if g==0 else [0,.22] if g==1 else [.20,0] if g==2 else [0,.23]); ax.text(xx+ox,yy+oy,f'M{i+1:02}',ha='left' if g==2 else 'center',va='center',fontsize=8,zorder=4)
 ax.scatter(*m.xy.T,s=13,c='#20242b',zorder=3)
 if labels:
  for (x,y),name in zip(m.xy,m.names):ax.text(x+.06,y+(.20 if y else .16),name,fontsize=8,ha='left',va='center')
 if support:supports(ax,m)
 ax.set_xlim(-.8,12.8);ax.set_ylim(-.65,m.h+.65);axis(ax)
def plan(ax,m,title,top=True):
 for y in [0,W]:ax.plot([0,12],[y,y],color=COL[1 if top else 0],lw=2)
 for x in np.arange(m.n+1)*m.dx:ax.plot([x,x],[0,W],color=COL[4 if top else 5],lw=2)
 for k in range(m.n):
  x=k*m.dx;ax.plot([x,x+m.dx],[0,W],color=COL[6],lw=1.25);ax.plot([x,x+m.dx],[W,0],color=COL[6],lw=1.25)
 dim(ax,0,-.38,12,-.38,'12.000 m');ax.annotate('',(12.45,W),(12.45,0),arrowprops=dict(arrowstyle='<->',lw=.8));ax.text(12.63,W/2,'2.000 m',rotation=90,va='center',fontsize=9);ax.set_title(title,loc='left',fontweight='bold');ax.set_xlim(-.5,13.1);ax.set_ylim(-.65,W+.3);axis(ax)
def figref(name,caption):return f"![{caption}]({{{{ '/assets/images/truss-bridge/{name}.png' | relative_url }}}})\n\n*{caption}*\n"
def link(name,label):return f"[{label}]({{{{ '/assets/files/truss-bridge/{name}' | relative_url }}}})"
def table(headers,rows):return '| '+' | '.join(headers)+' |\n|'+'|'.join(['---']*len(headers))+'|\n'+''.join('| '+' | '.join(map(str,row))+' |\n' for row in rows)+'\n'
def writecsv(name,headers,rows):
 with open(OUT/name,'w',newline='') as f:w=csv.writer(f);w.writerow(headers);w.writerows(rows)
def export(cases,label,m,r):
    IMG.mkdir(exist_ok=True,parents=True)
    sec=r['sec']; n=m.n; h=m.h; dx=m.dx; j=len(m.xy); nm=len(m.mem); N=r['N']; d=r['delta']; fs=r['fs']; mid=n+1+n//2
    axr,ay,by=r['reac']/1000; total=r['total']; dead=total*G/1000; live=r['live']/1000; dw=r['dead']/1000
    steel=total-r['dm']; baseline=cases[0][2]['total']; limit=int(np.argmin(fs)); group_mass=[]; schedule=[]
    for g in range(8):
        mask=(m.g==g) if g<4 else (m.auxG==g); lengths=(m.L if g<4 else m.auxL)[mask]; masses=(r['mass'] if g<4 else r['auxmass'])[mask]; qty=len(lengths)*(2 if g<4 else 1); mass=masses.sum()*(2 if g<4 else 1); group_mass.append(mass)
        b,hh,t=np.array(sec[g])*25.4; A,Ix,Iy=prop(sec[g]); schedule.append([GROUPS[g],secstr(sec[g]),f'{b:.2f} × {hh:.2f} × {t:.3f}',qty,f'{lengths[0]:.3f}',f'{unitmass(sec[g]):.4f}',f'{mass:.2f}',f'{A*1e6:.1f}',f'{min(Ix,Iy)*1e12:.0f}'])
    assert abs(sum(group_mass)+r['dm']-total)<1e-8
    # final side elevation — the first figure is the complete proposed side drawing
    fig,ax=plt.subplots(figsize=(12,4.9));side(ax,m,labels=True,ids=True);ax.set_ylim(-.95,h+1.45);ax.set_xlim(-.95,13.15)
    ax.plot([0,12],[h+.07,h+.07],color='#a78150',lw=4,solid_capstyle='butt',zorder=0)
    dim(ax,0,h+.98,12,h+.98,'12.000 m span');
    for k in range(n):dim(ax,k*dx,h+.59,(k+1)*dx,h+.59,f'{dx:.3f} m',.025)
    ax.annotate('',(-.45,h),(-.45,0),arrowprops=dict(arrowstyle='<->',lw=.8));ax.text(-.65,h/2,f'{h:.3f} m',rotation=90,va='center');ax.text(0,-.56,'A — pin',ha='center');ax.text(12,-.56,'B — roller',ha='center')
    handles=[Line2D([0],[0],color=COL[g],lw=3,label=f'{GROUPS[g].title()}: {secstr(sec[g])} in | L = {m.L[m.g==g][0]:.3f} m') for g in range(4)]
    handles.append(Line2D([0],[0],color='#a78150',lw=4,label=f'Timber deck: {r["deck"]*1000:.0f} mm thick; nominal width 2.000 m'))
    ax.legend(handles=handles,loc='upper center',bbox_to_anchor=(.5,-.01),ncol=2,frameon=False,fontsize=9);ax.set_title('FINAL DESIGN | Longitudinal side elevation — one of two identical trusses',loc='left',fontweight='bold',pad=12);save(fig,'final-elevation')
    # concepts on identical geometry for comparison
    fig,axs=plt.subplots(3,1,figsize=(10,6.4));
    for ax,kind in zip(axs,['Pratt','Howe','X']):
        mm=Model(4,2,kind);side(ax,mm,colors=['#536575' if g!=3 else '#236aa3' for g in mm.g]);ax.set_title(f'{"X-braced" if kind=="X" else kind} — {len(mm.mem)} members per side; four-panel illustration',loc='left',fontsize=10,fontweight='bold')
    fig.tight_layout();save(fig,'initial-sketches')
    # actual full bridge FBD, no pedestrian-only figure
    fig,ax=plt.subplots(figsize=(12,4));ax.plot([0,12],[0,0],color='#546170',lw=4);axis(ax);ax.set_xlim(-.95,12.95);ax.set_ylim(-1.55,2.05)
    for k in range(n+1):
        x=k*dx;P=2*(live[k]+live[n+1+k]);D=2*(dw[k]+dw[n+1+k]);arrow(ax,x,1.05,0,-1.01,'#b54440');ax.text(x,1.14,f'P {P:.3f} + D {D:.3f}\n= {P+D:.3f}',ha='center',va='bottom',fontsize=10,color='#873c32')
    for x,R in [(0,2*ay),(12,2*by)]:arrow(ax,x,-.85,0,.80,'#22734c');ax.text(x,-1.02,f'{R:.3f} kN',ha='center',color='#22734c')
    ax.text(6,-.72,f'Pedestrian = 30.000 kN  |  Dead = {dead:.3f} kN  |  Total = {30+dead:.3f} kN',ha='center',fontsize=10);ax.text(6,-1.23,'Each upward reaction is the sum of two support reactions. All force labels in kN.',ha='center',fontsize=9);ax.set_title('WHOLE BRIDGE FBD | Combined pedestrian + self-weight',loc='left',fontweight='bold');save(fig,'global-fbd')
    # side FBD: bottom downward arrows start at joint, upward support arrows start at joint too, for endpoint put separate directions above/below with annotation
    fig,ax=plt.subplots(figsize=(12,5.5));side(ax,m,['#236aa3' if g==3 else '#b8bfc6' for g in m.g],support=False);ax.set_xlim(-1.05,13.05);ax.set_ylim(-2.05,h+1.65)
    for i,(a,b,g) in enumerate(m.mem):
        if g!=3:continue
        x,y=m.xy[[a,b]].mean(axis=0);v=m.xy[b]-m.xy[a];ang=np.degrees(np.arctan2(v[1],v[0]));ang=(ang+90)%180-90;ax.text(x,y+.20,f'M{i+1:02}: {abs(N[i]/1000):.3f} {"T" if N[i]>=0 else "C"}',rotation=ang,rotation_mode='anchor',ha='center',va='bottom',color='#236aa3',fontsize=9,fontweight='bold')
    for k in range(n+1):
        x=k*dx;t=n+1+k
        arrow(ax,x,h+.82,0,-.78,'#b54440');ax.text(x,h+.91,f'P {live[t]:.3f} + D {dw[t]:.3f}\n= {live[t]+dw[t]:.3f}',ha='center',va='bottom',fontsize=9,color='#873c32');ax.text(x+.10,h+.12,m.names[t],fontsize=8)
        # arrow goes from above into bottom node, same vertical line; endpoint reaction from below into same joint
        arrow(ax,x,.57,0,-.54,'#b77922');ax.text(x+.12,.58,f'D {dw[k]:.3f}',color='#986310',fontsize=9,ha='left');ax.text(x+.10,-.15,m.names[k],fontsize=8)
    for x,R in [(0,ay),(12,by)]:arrow(ax,x,-.92,0,.88,'#22734c');ax.text(x,-1.08,f'{"Ay" if x==0 else "By"} = {R:.3f}',ha='center',color='#22734c',fontsize=10)
    ax.text(-.1,-1.39,'Ax = 0',ha='center',fontsize=9);ax.text(6,-1.42,f'One side: P = {live.sum():.3f}, D = {dw.sum():.3f}, P + D = {live.sum()+dw.sum():.3f} kN',ha='center',fontsize=10);ax.text(6,-1.75,'Blue diagonal labels = internal axial forces (T: tension; C: compression), not external loads.',ha='center',fontsize=9,color='#236aa3');ax.set_title('PLANAR FBD + DIAGONAL MEMBER FORCES | Combined service load (kN)',loc='left',fontweight='bold');save(fig,'planar-fbd')
    # joint examples: arrows along force vectors with all vectors at node; at B0 net external explicitly split numerically in report
    fig,axs=plt.subplots(1,2,figsize=(10,4.0));
    for ax,ji in zip(axs,[0,n+1]):
        ax.scatter([0],[0],s=32,c='black',zorder=5);axis(ax);ax.set_xlim(-1.7,1.9);ax.set_ylim(-1.7,1.7)
        for i,(a,b,g) in enumerate(m.mem):
            if ji not in (a,b):continue
            v=(m.xy[b if a==ji else a]-m.xy[ji])/m.L[i];F=N[i]/1000
            if abs(F)<1e-8:ax.plot([0,v[0]],[0,v[1]],ls='--',color='#999');ax.text(v[0],v[1]+.13,f'M{i+1:02} = 0',ha='center');continue
            end=v*np.sign(F)*.82;c='#236aa3' if F>0 else '#b54440';arrow(ax,0,0,*end,c);ax.text(end[0]*1.24-.07,end[1]*1.24,f'M{i+1:02}\n{abs(F):.3f} {"T" if F>0 else "C"}',ha='right' if abs(end[0])<.1 else 'center',va='center',color=c,fontsize=9)
        ext=(ay if ji==0 else 0)-live[ji]-dw[ji];ey=np.sign(ext)*1.42;arrow(ax,0,0,0,ey,'#22734c');ax.text(.1,ey,f'Net external\n{abs(ext):.3f} kN',ha='left',va='center',fontsize=9,color='#22734c');ax.set_title(f'Joint {m.names[ji]} — forces in kN',loc='left',fontweight='bold')
    fig.tight_layout();save(fig,'joint-fbd')
    # force diagram + displacement
    fig,ax=plt.subplots(figsize=(12,4));colors=['#236aa3' if v>1e-8 else '#b54440' if v< -1e-8 else '#858585' for v in N];side(ax,m,colors,labels=True)
    for i,(a,b,g) in enumerate(m.mem):
        x,y=m.xy[[a,b]].mean(axis=0);ox,oy=([0,-.16] if g==0 else [0,.13] if g==1 else [.17,0] if g==2 else [0,.23]);ax.text(x+ox,y+oy,f'{N[i]/1000:+.2f}',ha='left' if g==2 else 'center',va='center',fontsize=9,color=colors[i])
    ax.set_title('Member forces (kN) | blue: tension (+), red: compression (−), grey: zero',loc='left',fontweight='bold');save(fig,'member-forces')
    fig,ax=plt.subplots(figsize=(8.5,4));x=m.xy[:n+1,0];ax.plot(x,d[:n+1]*1000,'o-',label='Bottom nodes');ax.plot(x,d[n+1:]*1000,'s--',label='Top nodes');ax.set(xlabel='Distance along span (m)',ylabel='Downward displacement (mm)',title='Calculated longitudinal truss deflection');ax.grid(alpha=.2);ax.legend();fig.tight_layout();save(fig,'deflection')
    # compare best by geometry, all cases in CSV
    fig,ax=plt.subplots(figsize=(10,4.4)); cc=sorted([c for c in cases if c[0]!='Baseline'],key=lambda c:c[2]['total']); keys=['Pratt','Howe','X']; bar=[min([c for c in cc if c[1].kind==k],key=lambda c:c[2]['total']) for k in keys]; vals=[c[2]['total'] for c in bar];labs=[f'{c[1].kind} | {c[1].n} panels | {c[1].h:g} m' for c in bar];ax.barh(labs,vals,color=['#236aa3','#aab3bc','#aab3bc']);ax.invert_yaxis();ax.set_xlim(0,max(vals)*1.19);ax.set_xlabel('Modeled bridge mass (kg)');ax.set_title('Lightest feasible candidate by topology',loc='left',fontweight='bold');ax.grid(axis='x',alpha=.2)
    for i,v in enumerate(vals):ax.text(v+18,i,f'{v:,.1f} kg',va='center');fig.tight_layout()
    save(fig,'design-iterations')
    # supplemental plan only, deck removed; keep simple. two identical plan bracing layouts except transverse member type.
    fig,ax=plt.subplots(figsize=(11,3.7));plan(ax,m,'SUPPLEMENT | Plan bracing layout — deck removed',True);ax.text(6,-.63,'Same X pattern at bottom level; floor beams above, ties below.',ha='center',fontsize=9);ax.set_ylim(-.85,W+.3);save(fig,'plan-layout')
    # section drawing nominal dimensions & wall; each actual profile to scale internally
    uniq=list(dict.fromkeys(sec));fig,axs=plt.subplots(1,len(uniq),figsize=(3.2*len(uniq),3.5));
    for ax,s in zip(np.atleast_1d(axs),uniq):
        b,hh,t=np.array(s)*25.4;ax.add_patch(Rectangle((0,0),b,hh,fc='#a5afb8',ec='#334155'));ax.add_patch(Rectangle((t,t),b-2*t,hh-2*t,fc='white',ec='#334155'));axis(ax);ax.set_xlim(-23,b+25);ax.set_ylim(-24,hh+26);dim(ax,0,hh+10,b,hh+10,f'{b:.2f} mm',1);ax.annotate('',(b+9,hh),(b+9,0),arrowprops=dict(arrowstyle='<->',lw=.8));ax.text(b+13,hh/2,f'{hh:.2f} mm',rotation=90,va='center');ax.annotate(f't = {t:.3f} mm',(t/2,hh*.5),(-17,-12),arrowprops=dict(arrowstyle='->',lw=.8),fontsize=9);ax.set_title(secstr(s)+' in',fontsize=10,fontweight='bold')
    fig.suptitle('Standard HSS nominal dimensions — schematic sharp corners',fontweight='bold');fig.tight_layout();save(fig,'section-details')
    # complete tables and reproducible source data
    def fsv(v):return f'{v:.3f}' if np.isfinite(v) else '— (zero force)'
    memrows=[];memcsv=[];vw=[]
    for i,(a,b,g) in enumerate(m.mem):
        Id=f'M{i+1:02}';L=m.L[i];s=sec[g];F=N[i]/1000;v=r['virtual'][mid,i];term=N[i]*v*L/(E*r['A'][i])*1000;sg=f'{F:+.3f}';memrows.append([Id,f'{m.names[a]}–{m.names[b]}',f'{L:.3f}',secstr(s),sg,f'{r["stress"][i]/1e6:+.2f}',fsv(fs[i]),f'{r["mass"][i]:.3f}']);memcsv.append([Id,m.names[a],m.names[b],GROUPS[g],L,secstr(s),*(np.array(s)*25.4),unitmass(s),r['A'][i]*1e6,min(r['Ix'][i],r['Iy'][i])*1e12,F,r['stress'][i]/1e6,r['cap'][i]/1000,fs[i],r['mass'][i],v,term]);vw.append([Id,sg,f'{v:+.6f}',f'{L:.3f}',f'{r["A"][i]*1e6:.1f}',f'{term:+.5f}'])
    writecsv('members.csv',['ID','joint1','joint2','group','length_m','HSS_designation','width_mm','depth_mm','nominal_wall_mm','kg_per_m','A_design_mm2','I_min_mm4','force_kN','stress_MPa','nominal_capacity_kN','FS','mass_kg','virtual_force_ratio_top_midspan','virtual_work_mm'],memcsv)
    writecsv('nodes.csv',['joint','x_m','z_m','pedestrian_kN','dead_kN','combined_down_kN','deflection_down_mm'],[[name,*xy,live[i],dw[i],live[i]+dw[i],d[i]*1000] for i,(name,xy) in enumerate(zip(m.names,m.xy))])
    writecsv('auxiliary-members.csv',['ID','joint1','joint2','group','length_m','HSS_designation','kg_per_m','mass_kg','scope'],[[f'A{i+1:02}',('L' if a[0]==0 else 'R')+m.names[a[1]],('L' if b[0]==0 else 'R')+m.names[b[1]],GROUPS[g],m.auxL[i],secstr(sec[g]),unitmass(sec[g]),r['auxmass'][i],'beam bending/shear checked' if g==4 else 'mass only; lateral force not evaluated'] for i,(a,b,g) in enumerate(m.aux)])
    writecsv('floor-beams.csv',['station','w_kN_m','M_kNm','V_kN','bending_MPa','shear_MPa','deflection_mm','FS'],[[k,r['beamw'][k]/1000,r['beamM'][k]/1000,r['beamV'][k]/1000,r['bs'][k]/1e6,r['bv'][k]/1e6,r['bd'][k]*1000,r['bfs'][k]] for k in range(n+1)])
    writecsv('iterations.csv',['case','topology','panels','height_m','deck_mm','mass_kg','minimum_checked_FS','deflection_bound_mm','sections_in_group_order'],[[l,mm.kind,mm.n,mm.h,rr['deck']*1000,rr['total'],rr['minfs'],rr['bound']*1000,'; '.join(secstr(s) for s in rr['sec'])] for l,mm,rr in cases])
    writecsv('hss-catalog.csv',['designation','width_in','depth_in','nominal_wall_in','nominal_lb_ft','design_A_in2','design_Ix_in4','design_Iy_in4','nominal_kg_m'],[[secstr(s),*s,*props,unitmass(s)] for s,props in DATA.items()])
    writecsv('bill-of-materials.csv',['group','HSS','width_depth_wall_mm','count_whole_bridge','length_each_m','nominal_kg_m','total_kg','A_design_mm2','I_min_mm4'],schedule)
    def eqnode(ji):
        rows=[];sx=sy=0.
        for i,(a,b,g) in enumerate(m.mem):
            if ji not in (a,b):continue
            fx,fy=N[i]*(m.xy[b if a==ji else a]-m.xy[ji])/m.L[i]/1000;rows.append([f'M{i+1:02}',f'{fx:+.4f}',f'{fy:+.4f}']);sx+=fx;sy+=fy
        R=(ay if ji==0 else by if ji==n else 0);rx=axr if ji==0 else 0;rows += [['Support reaction',f'{rx:+.4f}',f'{R:+.4f}'],['Pedestrian','0',f'{-live[ji]:+.4f}'],['Dead','0',f'{-dw[ji]:+.4f}'],['Sum',f'{sx+rx:+.7f}',f'{sy+R-live[ji]-dw[ji]:+.7f}']];return table(['Force','Fx (kN)','Fy (kN)'],rows)
    trussd=np.max(np.abs(d))*1000; bd=r['bd'].max()*1000; td=r['du']*1000; minfs=r['minfs']; bound=r['bound']*1000
    report=f'''---
layout: project
title: Lightweight Pedestrian Truss Bridge
description: ENGRD 2020 | Fall 2026 | Planar design and standard HSS selection
permalink: /projects/truss-bridge/
image: /assets/images/truss-bridge/final-elevation.png
---

{figref('final-elevation','Final design. Dimensioned side elevation of one of the two identical longitudinal trusses. HSS sizes are nominal inch designations; member lengths are in metres.')}

## 1. Executive summary and design objectives

The proposed bridge uses two identical {m.kind} trusses, spaced 2 m apart, with a timber walking surface above the top chords. Each truss has {n} panels, a 12 m span and a {h:.1f} m depth. The lowest-mass feasible candidate in the section search weighs **{total:,.2f} kg** (steel and timber), with a minimum checked strength-to-demand ratio of **{minfs:.3f}** and a conservative vertical deflection estimate of **{bound:.3f} mm**. The main structural analysis is planar and pin-jointed. All modeled steel members, including transverse bracing, contribute to the dead loads; their lateral response is not part of the planar strength verification.

The objective is to reduce mass using standard HSS sections while satisfying the prescribed geometry, static strength, and deflection constraints. This is a course-level gravity-load design, not a construction-ready or code-certified bridge.

{table(['Requirement','Specified','Design result'],[['Span','12 m','12 m'],['Depth','2–3 m',f'{h:.1f} m'],['Width','2 m','2 m nominal deck and truss spacing'],['Pedestrian load','30 kN total','30 kN; 15 kN per side'],['Minimum safety factor','2.0',f'{minfs:.3f} for checked components'],['Vertical deflection','25 mm',f'{trussd:.3f} mm truss; {bound:.3f} mm estimated deck bound'],['Supports','Pin and roller',f'B0 pin, B{n} roller'],['Configuration','Planar, pin-jointed','Two identical straight-member planar trusses'],['Rigidity','Rigid','In-plane matrix full rank'],['Self-weight','Included',f'{dead:.3f} kN modeled dead load'],['Symmetry','About bridge centerline','Identical trusses and symmetric loading']])}

## 2. Initial sketches and proposed truss geometry

{figref('initial-sketches','Initial planar alternatives: Pratt, Howe, and double-diagonal X-braced. Crossings are not extra joints.')}

Pratt is attractive because the diagonals are predominantly in tension for the prescribed gravity load. The Howe alternative reverses the diagonals, making buckling more important. X-bracing adds redundancy and stiffness, but its second diagonal adds material and can carry compression. With both diagonals active, X-bracing is statically indeterminate; equilibrium alone cannot determine the load split. All three alternatives were evaluated using the same candidate section library and deck model. The walking surface is above the trusses so that cross-frames do not obstruct pedestrians; sufficient clearance below the deck is assumed.

## 3. Dimensioned engineering drawing

The side elevation at the top of the page is the controlling drawing. Panel length is 12/{n} = {dx:.3f} m, vertical length is {h:.3f} m, and diagonal centerline length is sqrt({dx:.3f}² + {h:.3f}²) = {np.hypot(dx,h):.3f} m. Each side has {j} joints and {nm} members. The count m + r = {nm} + 3 = {2*j} = 2j and rank(Q) = {np.linalg.matrix_rank(m.Qmat)} establish static determinacy and in-plane rigidity for the selected truss. Actual cut lengths will depend on joint detailing.

The two trusses have identical side elevations. The 2 m width, transverse members, and bracing quantities are defined by the supplemental plan and bill of materials in Section 8; they are not additional planar load-carrying members.

## 4. Free-body diagrams and load transfer

The total pedestrian pressure is 30,000 / (12 × 2) = 1,250 N/m². A floor beam at an interior station collects {dx:.3f} m of deck length; an end beam collects {dx/2:.3f} m. Each beam transfers half its pedestrian load to each side. Thus the interior and end pedestrian forces per side are {Q*W*dx/2/1000:.3f} and {Q*W*dx/4/1000:.3f} kN, respectively. The sum is 15 kN on one side and 30 kN on the whole bridge.

{figref('global-fbd','Combined whole-bridge free body. P = pedestrian load; D = modeled dead load. Station loads and end reactions are the resultants of both trusses.')}

Steel member mass is computed from published nominal mass per length λ, not the reduced design cross-sectional area: mᵢ = λᵢ Lᵢ. Each member's weight mᵢg is split equally between its end joints. Auxiliary steel members are assigned to their actual endpoint joints in the two side planes. Timber weight is apportioned by tributary length. The beam's own weight is included once in the truss loads and is also used as part of the beam's separate bending check. This equivalent-joint-load approximation omits local bending of truss bars from their own weight.

{figref('planar-fbd','Combined service-load FBD of one truss with diagonal axial-force annotations. Upper nodes carry pedestrian and dead load; lower nodes carry dead load. External load and reaction arrows act at their respective joints. The blue diagonal labels are internal member forces (T = tension, C = compression), not additional external forces.')}

{table(['Joint','x (m)','Pedestrian (kN)','Dead (kN)','Combined down (kN)'],[[name,f'{xy[0]:.3f}',f'{live[i]:.4f}',f'{dw[i]:.4f}',f'{live[i]+dw[i]:.4f}'] for i,(name,xy) in enumerate(zip(m.names,m.xy))]+[['Sum','—',f'{live.sum():.4f}',f'{dw.sum():.4f}',f'{live.sum()+dw.sum():.4f}']])}

Taking moments about B0 gives Bᵧ × 12 = Σ Pⱼxⱼ, where Pⱼ is the total downward joint load. Force equilibrium gives Aₓ = {axr:.6f} kN, Aᵧ = {ay:.6f} kN and Bᵧ = {by:.6f} kN. The sum of the four vertical support reactions is {2*(ay+by):.6f} kN, equal to the whole bridge load of {30+dead:.6f} kN.

## 5. Complete member-force analysis

The method of joints is used for the selected determinate truss. At each joint, ΣFx = ΣFy = 0. For a bar from a to b, its contribution at a is N(b − a)/L; its contribution at b is the opposite. Tension is positive. The {2*j} equilibrium equations include {nm} member forces and three reactions; the linear system is Qf = −p. A separate stiffness solution verifies the forces and displacements. The X-braced alternatives are solved using planar elastic stiffness and compatibility rather than an underdetermined joint equilibrium system.

{figref('joint-fbd','Two representative joint free bodies. The net external force is shown for clarity; its components appear in the following tables.')}

**Joint B0**

{eqnode(0)}

**Joint T0**

{eqnode(n+1)}

{figref('member-forces','Signed axial forces in kN for the selected planar design, including all modeled dead load.')}

{table(['ID','End joints','L (m)','HSS (in)','N (kN)','Stress (MPa)','FS','Mass (kg)'],memrows)}

All {nm} members of one side are listed; the other side has identical results. Maximum tensile force = {N.max()/1000:.3f} kN, maximum compressive force magnitude = {-N.min()/1000:.3f} kN. Maximum absolute equilibrium residual is {r['resid']:.2e} N. Full numerical results: {link('members.csv','member table')} and {link('nodes.csv','node table')}.

## 6. Material and cross-section selection with stress analysis

ASTM A500 Grade C steel was selected for its strength and efficient closed-section geometry. Use E = 200 GPa and Fy = 345 MPa (approximately 50 ksi). Standard square HSS are used for axial members; a rectangular HSS with its long cross-section dimension vertical is used for floor beams. The published AISC design area and inertias account for the design-wall convention (0.93 times nominal wall for A500); they are not recalculated with a second thickness reduction. Nominal weight W in lb/ft is converted to λ in kg/m using 0.45359237/0.3048. The source is the publicly reproduced AISC v16 section tables, not a local mill inventory or the original workbook (see References). The candidate dataset contains {len(DATA)} entries.

{figref('section-details','Nominal tube sizes and wall thicknesses. Rectangular HSS dimensions are depth × width × wall in the designation; the sketch is an idealized sharp-corner representation, not the numerical section property model.')}

For each longitudinal member, σ = N/A. For tension, Pn = Fy A. For compression, with K = 1 and pin-to-pin length L, use Fe = π² E Imin/(A L²); the nominal column stress is Fcr = 0.658^(Fy/Fe) Fy when Fy/Fe ≤ 2.25 and 0.877 Fe otherwise (AISC E3 column curve). The safety factor is Pn/|N|, with Pn = Fcr A in compression. The gross-section axial checks exclude net-section loss and connection failure. The section screening uses a wall slenderness limit of 1.40 sqrt(E/Fy) and a compression-member KL/r limit of 200. Both are conservative educational screening conditions, not a complete AISC design procedure.

The controlling longitudinal member is M{limit+1:02} ({m.names[m.a[limit]]}–{m.names[m.b[limit]]}), {secstr(sec[m.g[limit]])}, L = {m.L[limit]:.3f} m. Its area is {r['A'][limit]*1e6:.2f} mm² and Imin = {min(r['Ix'][limit],r['Iy'][limit])*1e12:,.0f} mm⁴. Its compression force is {abs(N[limit])/1000:.3f} kN, stress magnitude {abs(r['stress'][limit])/1e6:.3f} MPa, Fe = {r['Fe'][limit]/1e6:.3f} MPa and Fcr = {r['Fcr'][limit]/1e6:.3f} MPa. Nominal capacity = {r['cap'][limit]/1000:.3f} kN, hence FS = {fs[limit]:.3f}.

The interior floor beam is modeled as a simply supported span of 2 m. Its uniform load w = {r['beamw'][n//2]/1000:.3f} kN/m includes pedestrian pressure, timber deck weight and the beam itself. Mmax = wL²/8 = {r['beamM'][n//2]/1000:.3f} kN·m, Vmax = wL/2 = {r['beamV'][n//2]/1000:.3f} kN. Elastic bending stress Mc/I = {r['bs'].max()/1e6:.3f} MPa; approximate web shear stress = {r['bv'].max()/1e6:.3f} MPa using two effective webs. The minimum beam strength ratio is {r['bfs'].min():.3f}. The timber is modeled as a 1 m wide, simply supported strip of {r['deck']*1000:.0f} mm thickness and {dx:.3f} m span. C24 reference properties are E = 11 GPa, bending strength 24 MPa and shear strength 4 MPa; density 500 kg/m³ is an assumed dead-load value. Its calculated bending and shear stresses are {r['sm']/1e6:.3f} and {r['sv']/1e6:.3f} MPa, with minimum nominal strength ratio {r['tfs']:.3f}. These are simplified checks, not a full timber/steel beam code evaluation.

## 7. Vertical deflection calculation

A vertical unit load is applied separately at each joint. The virtual member force ratio nᵢ is computed under that load with all real loads removed. The unit-load expression is δⱼ = Σ Nᵢ nᵢ Lᵢ/(E Aᵢ). All forces use N, lengths use m and E uses Pa. The following table shows every term for the top midspan node {m.names[mid]} (downward positive).

{table(['Member','Real N (kN)','Virtual n','L (m)','A (mm²)','Term (mm)'],vw+[['Sum','—','—','—','—',f'{d[mid]*1000:.5f}']])}

{figref('deflection','Vertical displacements of all top and bottom joints.')}

Maximum absolute nodal vertical displacement = {trussd:.3f} mm. Independent planar stiffness calculation agrees within {r['err']*1000:.2e} mm. For the simply supported floor beam and timber strip, δ = 5wL⁴/(384EI). Their maxima are {bd:.3f} mm and {td:.3f} mm, respectively. Adding the three maxima (a conservative estimate within the uncoupled planar/beam model) gives {bound:.3f} mm, below the 25 mm limit. It is not a bound on unmodeled connection or lateral flexibility.

## 8. Total structural mass calculation

The table uses the actual nominal mass per metre of each selected HSS, multiplied by its length and full-bridge count. A and I are the design properties used in the calculations. All member lengths are idealized pin-to-pin lengths. Cross-frame and plan bracing are included in the weight even though lateral-force analysis is excluded.

{table(['Member group','Standard HSS (in)','Width × depth × wall (mm)','Qty','Length (m)','λ (kg/m)','Mass (kg)','A (mm²)','Imin (mm⁴)'],schedule)}

Steel subtotal = {steel:,.3f} kg. Timber mass = 12 × 2 × {r['deck']:.3f} × 500 = {r['dm']:.3f} kg. Total modeled mass = **{total:,.3f} kg**; total dead load = {dead:.6f} kN using g = 9.81 m/s². For example, the top chord {secstr(sec[1])} has {unitmass(sec[1]):.4f} kg/m, each member is {dx:.3f} m long, and there are {2*n} members in both trusses. Their total mass is {group_mass[1]:.3f} kg.

{figref('plan-layout','Supplemental 2D plan, viewed from above with deck removed. The bottom level uses the same X-bracing arrangement. Each station also has two cross-frame diagonals between opposite upper and lower joints; each has length sqrt(2² + depth²).')}

Exact auxiliary endpoint IDs and individual masses are in the {link('auxiliary-members.csv','auxiliary-member schedule')}. The assumed bracing and tie section is {secstr(sec[5])} throughout. The plan X pairs and cross-frame X pairs have no central joint. Their lateral strength and actual restraint stiffness must be verified before construction; no claim of full bridge stability is made here.

## 9. Comparison of design iterations

The initial baseline uses a uniform heavy primary section, followed by a discrete grouped-section search. The variables are topology (Pratt, Howe, X), panel count (4, 6, 8), depth (2, 2.5, 3 m), timber thickness (40, 50, 60 mm), and standard square or rectangular HSS selections. Auxiliary bracing sections remain fixed. For a fair comparison both diagonals of every X panel share one section group; optimizing them independently is a possible extension. For each geometry and deck thickness, coordinate search starts from a feasible heavy section combination and attempts lighter group sections; after every change, mass, joint dead loads, forces, strength ratios, and deflections are recomputed. A screening FS ≥ 2.2 is used as a modest margin over the course requirement of 2.0. This is not an exhaustive/global optimization; candidates that fail the starting design are skipped.

{figref('design-iterations','Lightest feasible candidate found for each of the three truss topologies.')}

{table(['Candidate','Panels','Depth (m)','Deck (mm)','Mass (kg)','Min. checked FS','Deflection (mm)'],[[l,mm.n,f'{mm.h:g}',f'{rr["deck"]*1000:.0f}',f'{rr["total"]:.2f}',f'{rr["minfs"]:.3f}',f'{rr["bound"]*1000:.3f}'] for l,mm,rr in cases])}

The selected design reduces modeled mass by {(1-total/baseline)*100:.2f}% from the uniform baseline. In this library the four-panel Pratt layout saves the weight of extra steel bracing and verticals; its longer deck span requires thicker timber. X-bracing can reduce axial deflection but adds diagonal steel and, in this search, does not reduce total mass. The selected design is the lightest feasible candidate found, not a global optimum.

## 10. Final design drawing and engineering recommendations

{figref('final-elevation','Final side elevation with dimensions, individual member IDs, material section sizes and pin/roller supports.')}

Use the member schedule in Section 8 to select standard HSS rather than fabricated arbitrary tube dimensions. Preserve the symmetric layout and load the main trusses at panel joints. Verify actual supplier availability, material certificates, connection/net-section strength, welds and gusset geometry. The 2 m bridge width is nominal; finished clear width and guardrail layout must be detailed. Before construction, check lateral stability, restraint spacing, nonuniform live load, wind, vibration, fatigue, corrosion protection, bearings, guardrails, foundations, and all omitted connection masses. Those are outside the assigned planar gravity-load study and may change the final sections. The modest deflection margin of {25-bound:.3f} mm should be revisited when these additional effects are included.

### Reproducibility and references

- [AISC Shapes Database v16.0](https://www.aisc.org/aisc/publications/steel-construction-manual/shapes-database-v160/), official database landing page. The original spreadsheet could not be directly accessed in this session; the numerical rows were transcribed from public reproductions: [BuildRefs HSS table](https://buildrefs.com/sections/american/aisc/hss-tubes/) (nominal weights, areas, major-axis I) and [RodX HSS table](https://rodxcalc.com/section-builder/aisc-hss-rectangular/) (minor-axis I for rectangular sections). Verify against the official workbook before procurement.
- [Steel Tube Institute: ASTM A500](https://steeltubeinstitute.org/resources/astm-a500/) — material and design wall thickness convention.
- [AISC compression design example E.9](https://www.shitaoshi.web.illinois.edu/resources/aisc-de/E.09-rect-hss-compression.html) — compression equations and wall slenderness screen.
- [Structural Design Essentials: timber material characteristics](https://teachbooks.io/Structural_Design_Essentials/main/basics/timber/material_characteristics_timber.html) — reference C24 properties; density is a separate assumed input.
- ENGRD 2020 Fall 2026 Portfolio Problem — project requirements and submission instructions.

Files: {link('analysis.py','analysis script')}, {link('report.py','report generator')}, {link('hss-catalog.csv','section catalog with published nominal weights and design properties')}, {link('bill-of-materials.csv','bill of materials')}, {link('floor-beams.csv','floor beam checks')}, {link('iterations.csv','full comparison data')}, {link('ai-disclosure.md','AI disclosure and independent verification checklist')}.
'''
    (ROOT/'_projects/truss-bridge.md').write_text(report,encoding='utf-8')
    (OUT/'ai-disclosure.md').write_text('''# AI disclosure — complete before submission

ChatGPT was asked to help develop the ENGRD 2020 bridge design, produce Python code, engineering drawings, report text and CSV results. The user requested revisions to include all modeled steel/deck weights, retain a planar pin-jointed primary analysis, show combined-load FBDs and final side view first, evaluate X-bracing, and use standard HSS tabulated weights/properties. The elevation labels were moved away from member lines, and internal diagonal forces were added to the combined-load planar diagram without changing the analysis. AI generated the files and executed the calculations; equilibrium, stiffness comparison and mass balance were checked computationally. These are not independent student checks. Save the actual conversation prompts and outputs and the iterations as required by the assignment. Before submission, independently verify at least the section database entries, the load sums and support reactions, one representative joint, the governing compression member, the virtual-work sum and the report links. Record the actual checks, discrepancies and corrections here; do not claim verification not performed.\n''',encoding='utf-8')
    (ROOT/'INSTALL.txt').write_text('''Merge _projects/truss-bridge.md and the two truss-bridge asset directories into your existing Cornell Portfolio repository. Keep the original site files. To reproduce: python -m pip install numpy scipy matplotlib; python assets/files/truss-bridge/analysis.py. Preview with the existing Jekyll template. Confirm the front matter and relative_url links, then commit and push. The project permalink is /projects/truss-bridge/. Independent verification and AI documentation must be completed before submission.\n''',encoding='utf-8')
