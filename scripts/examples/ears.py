# Creates ONLY the ears (faceted), without touching the rest. Running again deletes the previous ones.
import bpy, bmesh, math
from mathutils import Vector
from mathutils.bvhtree import BVHTree
o = bpy.data.objects["Artisan_Low"]; me = o.data
slot = lambda s: next(i for i, m in enumerate(me.materials) if m.name.split(".")[0] == "Artisan_" + s)
YC, ZC = -0.34, 4.53   # ear center
bm = bmesh.new(); bm.from_mesh(me)
group = bm.verts.layers.int.get("ear") or bm.verts.layers.int.new("ear")
bmesh.ops.delete(bm, geom=[v for v in bm.verts if v[group] == 1], context="VERTS")
bm.verts.index_update()
bvh = BVHTree.FromPolygons([v.co.copy() for v in bm.verts], [[v.index for v in f.verts] for f in bm.faces])

# ear shape (dy, dz): wide round top, narrow lobe; negative dy = front of the face
SHAPE = [(-0.052, 0.060), (-0.036, 0.108), (0.000, 0.134), (0.040, 0.132), (0.070, 0.105), (0.080, 0.062),
         (0.070, 0.012), (0.048, -0.034), (0.034, -0.078), (0.014, -0.116), (-0.014, -0.128), (-0.036, -0.108),
         (-0.038, -0.064), (-0.046, -0.010)]
G = math.radians(17)   # tilt: the top leans back
SHAPE = [(0.008 + (dy - 0.008) * 1.42, dz * 0.93) for dy, dz in SHAPE]
TILTED = [(dy * math.cos(G) + dz * math.sin(G), -dy * math.sin(G) + dz * math.cos(G)) for dy, dz in SHAPE]
def inside(y, z, scale):
    cy, cz = YC, ZC
    pts = [(cy + dy * scale, cz + dz * scale) for dy, dz in TILTED]
    r = False
    for (y1, z1), (y2, z2) in zip(pts, pts[1:] + pts[:1]):
        if (z1 > z) != (z2 > z) and y < y1 + (z - z1) / (z2 - z1) * (y2 - y1):
            r = not r
    return r


for s in (-1, 1):
    moved = 0
    for v in bm.verts:
        if v.co.x * s > 0.36 and inside(v.co.y, v.co.z, 1.22):
            ceiling = 0.497 + 0.50 * (v.co.z - ZC) + 0.16 * (v.co.y - YC) - 0.035
            if v.co.x * s > ceiling:
                v.co.x = s * ceiling; moved += 1
    print("side", s, "points pushed out", moved)

    def ring(scale, saida, dy0=0.0, dz0=0.0):
        out = []
        for dy, dz in TILTED:
            y, z = YC + dy0 + dy * scale, ZC + dz0 + dz * scale
            # follows the face, which narrows toward the chin; the back edge opens slightly
            x = 0.497 + 0.50 * (z - ZC) + saida + 0.16 * (y - YC)
            v = bm.verts.new((s * x, y, z)); v[group] = 1
            out.append(v)
        return out

    rings = [ring(0.85, -0.13), ring(1.0, 0.014), ring(0.82, 0.042), ring(0.60, 0.020, -0.006, -0.004), ring(0.34, 0.004, -0.014, -0.012)]
    skin, shade = slot("Skin"), slot("Eyelid")
    new_faces = []
    for k, (A, B) in enumerate(zip(rings, rings[1:])):
        for i in range(len(TILTED)):
            j = (i + 1) % len(TILTED)
            f = bm.faces.new((A[i], A[j], B[j], B[i])); f.material_index = shade if k == 3 else skin
            new_faces.append(f)
    f = bm.faces.new(rings[-1]); f.material_index = shade; new_faces.append(f)
    f = bm.faces.new(rings[0][::-1]); f.material_index = skin; new_faces.append(f)
    def point(dy, dz, saida):
        y, z = YC + dy, ZC + dz
        v = bm.verts.new((s * (0.497 + 0.50 * dz + saida + 0.16 * dy), y, z)); v[group] = 1
        return v

    base_pts = [point(-0.058, 0.004, 0.012), point(-0.052, -0.052, 0.012), point(-0.020, -0.032, 0.020)]
    tip = point(-0.040, -0.028, 0.046)
    for i in range(3):
        f = bm.faces.new((base_pts[i], base_pts[(i + 1) % 3], tip)); f.material_index = skin; new_faces.append(f)
    bmesh.ops.recalc_face_normals(bm, faces=new_faces)
    for f in new_faces:
        f.smooth = False
    bmesh.ops.triangulate(bm, faces=new_faces)
bm.to_mesh(me); bm.free(); me.update()

D = r"PATH\models\artisan"
sc = bpy.context.scene
cam = bpy.data.objects.new("MedCam", bpy.data.cameras.new("MedCam")); sc.collection.objects.link(cam)
cam.data.type = "ORTHO"; sc.camera = cam
sc.render.resolution_x = sc.render.resolution_y = 800
for nm, d, s_ in (("front", (0, -1, 0), 1.9), ("sideR", (-1, 0, 0), 1.9), ("sideL", (1, 0, 0), 1.9),
                  ("threeR", (-0.65, -0.75, 0.05), 1.9), ("threeL", (0.65, -0.75, 0.05), 1.9), ("back", (0, 1, 0.1), 1.9)):
    d = Vector(d).normalized(); cam.data.ortho_scale = s_
    c = Vector((0, -0.1, 4.75)); cam.location = c + d * 12
    cam.rotation_euler = (-d).to_track_quat("-Z", "Y").to_euler()
    sc.render.filepath = D + "\\renders\\ear_" + nm + ".png"; bpy.ops.render.render(write_still=True)
sc.camera = None; bpy.data.objects.remove(cam); bpy.data.orphans_purge(do_recursive=True)
