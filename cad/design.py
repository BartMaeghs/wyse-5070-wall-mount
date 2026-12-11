"""Wyse 5070 Slim wall mount. Millimetres. Run with CadQuery 2.7.
Axes: X front-to-rear chassis length, Y out from wall, Z up.
Before installation, measure chassis, vent margins, screws and adapter before printing.
"""
import cadquery as cq
from pathlib import Path
import json
CAD = Path(__file__).resolve().parent
PRINT = CAD.parent / "print"
DOCS = CAD.parent / "docs"
for directory in (PRINT, DOCS):
 directory.mkdir(exist_ok=True)
PC_L,PC_T,PC_H=184.,35.6,184.
ADAPTER_L,ADAPTER_T,ADAPTER_H=120.,35.,55. # UNVERIFIED, rotated envelope

def box(x0,x1,y0,y1,z0,z1):
 return cq.Workplane('XY').box(x1-x0,y1-y0,z1-z0).translate(((x0+x1)/2,(y0+y1)/2,(z0+z1)/2)).val()
def fuse(parts):
 s=parts[0]
 for p in parts[1:]: s=s.fuse(p)
 return s.clean()
# Main: wall frame, two shoes, low end stops, adapter suspension bar.
p=[]
for x in [-50,50]:
 p += [box(x-9,x+9,0,8,-52,142)]
 p += [box(x-9,x+9,0,18,-52,-38)]
 # Rear contact pads keep broad panel 18 mm from plywood.
 for z in [25,125]: p += [box(x-9,x+9,8,18,z-9,z+9)]
for z in [25,125]: p += [box(-59,59,0,8,z-8,z+8)]
p += [box(-98,98,8,20,-8,0),box(-59,59,10,18,-52,-38)]
for x in [-66,66]:
 p += [box(x-10,x+10,8,60.8,-8,0),box(x-10,x+10,54.8,60.8,-8,24)]
 # Triangular gusset beneath each cantilever, outside PC volume.
 wire=cq.Wire.makePolygon([cq.Vector(x-10,8,-20),cq.Vector(x-10,8,-6),cq.Vector(x-10,48,-6),cq.Vector(x-10,8,-20)])
 p += [cq.Solid.extrudeLinear(wire,[],cq.Vector(20,0,0))]
for side in [-1,1]:
 a,b=(92.8,98) if side==1 else (-98,-92.8)
 p += [box(a,b,8,30,-8,8)]
main=fuse(p)
# Plain through holes: no countersinking; screw heads and washers face Dell.
for x in [-50,50]:
 for z in [25,125]:
  main=main.cut(cq.Solid.makeCylinder(2.5,20,cq.Vector(x,-1,z),cq.Vector(0,1,0)))
  # Clear recessed contact pad for head/washer, leaving 8 mm frame thickness.
  main=main.cut(cq.Solid.makeCylinder(6,11,cq.Vector(x,8,z),cq.Vector(0,1,0)))
main=main.clean()
# Adapter basket: two gravity hooks; no sliding dovetail, pin or extra fastener.
# 0.6 mm clearance each side of the 8 mm suspension bar.
a=ADAPTER_L/2+1; rear=26.; front=rear+ADAPTER_T+1
base=-30-ADAPTER_H-6; floor=base+6
p=[]
for x in [-30,30]:
 p += [box(x-8,x+8,18.6,26,base,-32),
       box(x-8,x+8,3.4,26,-38,-32),
       box(x-8,x+8,3.4,9.4,-52,-32),
       box(x-8,x+8,18.6,front+6,base,floor),
       box(x-8,x+8,front,front+6,base,floor+20)]
for ya,yb in [(18.6,26),(front,front+6)]: p += [box(-a-6,a+6,ya,yb,base,floor)]
for xa,xb in [(-a-6,-a),(a,a+6)]: p += [box(xa,xb,18.6,front+6,base,floor+10)]
tray=fuse(p)
pc=box(-PC_L/2,PC_L/2,18,18+PC_T,0,PC_H)
adapter=box(-ADAPTER_L/2,ADAPTER_L/2,rear,rear+ADAPTER_T,floor,floor+ADAPTER_H)
parts={'main_cradle':main,'adapter_basket':tray}
report={}
for name,s in parts.items():
 cq.exporters.export(s,str(PRINT/(name+'.stl')),tolerance=0.08,angularTolerance=0.1)
 cq.exporters.export(s,str(CAD/(name+'.step')))
 b=s.BoundingBox()
 report[name]={'valid_BRep':s.isValid(),'solid_count':len(s.Solids()),'volume_cm3':round(s.Volume()/1000,2),'bounds_mm':[round(b.xlen,2),round(b.ylen,2),round(b.zlen,2)]}
for label,a1,b1 in [('main_PC',main,pc),('tray_PC',tray,pc),('tray_adapter',tray,adapter),('main_tray',main,tray)]:
 report[label+'_intersection_mm3']=round(a1.intersect(b1).Volume(),7)
report['basket_lift_collision_mm3']=[round(tray.translate((0,0,d)).intersect(main).Volume(),7) for d in [1,7,14.6]]
report['basket_forward_removal_collision_mm3']=[round(tray.translate((0,d,14.6)).intersect(main).Volume(),7) for d in [1,10,20,40]]
report['wall_hole_centres_xz_mm']=[[-50,25],[50,25],[-50,125],[50,125]]
# Verify upward PC withdrawal path, and adapter insertion from above with PC removed.
report['PC_withdrawal_collision_mm3']=[round(pc.translate((0,0,d)).intersect(main).Volume(),7) for d in [1,10,25,50,100]]
report['adapter_insertion_collision_mm3']=[round(adapter.translate((0,0,d)).intersect(tray).Volume(),7) for d in [1,10,30,60]]
(DOCS/'geometry_checks.json').write_text(json.dumps(report,indent=2))
assembly=cq.Assembly()
for name,shape,color in [('cradle',main,(0.08,0.4,0.55)),('basket',tray,(0.95,0.52,0.12)),('PC_ENVELOPE_ONLY',pc,(0.3,0.3,0.3)),('ADAPTER_UNVERIFIED',adapter,(0.12,0.12,0.12))]: assembly.add(shape,name=name,color=cq.Color(*color))
assembly.save(str(CAD/'assembly.step'))
print(json.dumps(report,indent=2))
# Exact tessellated CAD preview, no invented ports/vents.
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
fig=plt.figure(figsize=(14,8),facecolor='#f4f6f8')
for n,show_device in enumerate([True,False],1):
 ax=fig.add_subplot(1,2,n,projection='3d')
 for shape,color,alpha in [(main,'#237b98',1),(tray,'#ed9b35',1)]+([(pc,'#68737d',0.16),(adapter,'#4d5660',0.35)] if show_device else []):
  verts,faces=shape.tessellate(0.35)
  vs=[v.toTuple() for v in verts]
  poly=Poly3DCollection([[vs[i] for i in f] for f in faces],facecolors=color,edgecolors=color,linewidths=0.05,alpha=alpha,shade=True)
  ax.add_collection3d(poly)
 ax.set_xlim(-110,110);ax.set_ylim(-5,80);ax.set_zlim(-100,195)
 ax.set_box_aspect((220,85,295));ax.view_init(elev=19,azim=57)
 ax.set_xlabel('X (mm)');ax.set_ylabel('Out from wall');ax.set_zlabel('Height (mm)')
 ax.set_title('Device envelopes' if show_device else 'Two printed parts • assembled',fontsize=15)
 ax.set_facecolor('#f4f6f8')
fig.suptitle('WYSE 5070 SLIM • WALL MOUNT',fontsize=20,weight='bold')
fig.text(.5,.02,'Blue: cradle   Orange: removable basket   Grey: dimensional envelopes, not detailed device models',ha='center',fontsize=11)
plt.tight_layout(rect=[0,.04,1,.94]);fig.savefig(DOCS/'preview.png',dpi=160)
