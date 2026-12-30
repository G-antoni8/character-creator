import bpy, bmesh, math, numpy as np
from mathutils import Vector
body=bpy.data.objects["PurpleMan"]; col=body.users_collection[0]
TARGET_TRIS=globals().get("TARGET_TRIS",6000); HEAD_WEIGHT=globals().get("HEAD_WEIGHT",0.6); ANG=globals().get("ANG",6)
for n in list(bpy.data.objects.keys()):
    if n in ("PurpleMan_Low",) or n.startswith("PMPL_") or n in ("PMP_Beard","PMP_Hair"):
        bpy.data.objects.remove(bpy.data.objects[n],do_unlink=True)
orig=bpy.data.meshes["PM_orig"]
lo=bpy.data.objects.new("PurpleMan_Low", orig.copy()); lo.data.name="PurpleMan_Low"; col.objects.link(lo)
me=lo.data; me.materials.clear()
for m in body.data.materials: me.materials.append(m)
for p in me.polygons: p.material_index=0
# 1) delete the telescope tube (made by the AI together with the hand) and fill the holes
nF=len(me.polygons)
C=np.empty(nF*3); me.polygons.foreach_get("center",C); C=C.reshape(-1,3)
N=np.empty(nF*3); me.polygons.foreach_get("normal",N); N=N.reshape(-1,3)
E=np.array([-1.10,-0.55,0.90]); F=np.array([-1.50,-0.36,1.56]); dd=F-E; L=np.linalg.norm(dd); dd/=L
t=(C-E)@dd; Q=E+np.outer(np.clip(t,-0.2,L),dd); rad=C-Q; dist=np.linalg.norm(rad,axis=1); rn=rad/np.maximum(dist[:,None],1e-6)
x=C[:,0]
tube=((dist<0.30)&(t>-0.2)&(t<L-0.02)&(x<-0.98)&(((N*rn).sum(1)>0.25)|(t<0.05))) | ((dist<0.31)&(t>0.0)&(t<0.9)&(x<-0.95))
bm=bmesh.new(); bm.from_mesh(me); bm.faces.ensure_lookup_table()
bmesh.ops.delete(bm,geom=[bm.faces[i] for i in np.nonzero(tube)[0]],context="FACES")
bmesh.ops.delete(bm,geom=[v for v in bm.verts if not v.link_faces],context="VERTS")
be=[e for e in bm.edges if len(e.link_faces)==1]
try: bmesh.ops.holes_fill(bm,edges=be,sides=400)
except Exception as ex: print("holes_fill",ex)
bm.to_mesh(me); bm.free(); me.update()
# 2) geometry-only decimation (denser head)
vg=lo.vertex_groups.new(name="cab"); vg.add([v.index for v in me.vertices if v.co.z>3.85],HEAD_WEIGHT,'REPLACE')
for o in bpy.context.view_layer.objects: o.select_set(False)
lo.hide_set(False); bpy.context.view_layer.objects.active=lo; lo.select_set(True)
n=sum(len(p.vertices)-2 for p in me.polygons)
d=lo.modifiers.new("dec","DECIMATE"); d.ratio=TARGET_TRIS/n; d.use_collapse_triangulate=True
d.vertex_group="cab"; d.invert_vertex_group=True; d.vertex_group_factor=10.0
bpy.ops.object.modifier_apply(modifier=d.name); lo.vertex_groups.clear()
print("after decimation:", sum(len(p.vertices)-2 for p in lo.data.polygons))
# 3) plane cuts + classification (clean color borders)
TARGET_OB=lo
exec(open(r"PATH/scripts/color_pipeline/cut_planes.py").read())
exec(open(r"PATH/scripts/color_pipeline/classify.py").read())
# 4) clean seams of the same material
me=lo.data
bm=bmesh.new(); bm.from_mesh(me)
bmesh.ops.dissolve_limit(bm, angle_limit=math.radians(ANG), use_dissolve_boundaries=False, verts=bm.verts, edges=bm.edges, delimit={"MATERIAL"})
bm.to_mesh(me); bm.free()
for p in me.polygons: p.use_smooth=False
body.hide_set(True); body.hide_render=True
print("LOW tris:", sum(len(p.vertices)-2 for p in me.polygons))
