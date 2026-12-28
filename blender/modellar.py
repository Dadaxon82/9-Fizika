"""Ochiq litsenziyali 3D modellarni darslik sahnalariga tayyorlaydi: old tomoni +X, haqiqiy o‘lcham (m), ostki nuqta z = 0, aylanadigan qismlar alohida.
python3 modellar.py <manba papkasi> <natija papkasi> [nom …]"""
import bpy, sys, math, os
from mathutils import Vector, Matrix
SRC, OUT = sys.argv[1:3]
# nom: (fayl, burish (daraja), o‘lchanadigan o‘q, haqiqiy uzunligi m)
MODEL = {"sedan": ("sedan", 180, "x", 4.8), "velo": ("velo", -90, "x", 1.85), "dron": ("dron", 90, "x", .35), "mars": ("mars2", 180, "x", 3.0), "loko": ("loko", 0, "x", 14.6), "robot": ("robot2", 0, "z", 1.25), "panel": ("panel", 0, "z", 15.8), "kvartal": ("kvartal", 0, "x", None), "metro": ("metro", 0, "z", None), "soat": ("soat", 0, "x", .31)}
TASHLA = {"kvartal": ("Plane.061",), "mars": ("Icosphere",)}
def quti(M):
    P = [o.matrix_world @ v.co for o in M for v in o.data.vertices]; return Vector([min(p[i] for p in P) for i in range(3)]), Vector([max(p[i] for p in P) for i in range(3)])
def birlash(M, nom):
    bpy.ops.object.select_all(action="DESELECT")
    for o in M: o.select_set(True)
    bpy.context.view_layer.objects.active = M[0]
    if len(M) > 1: bpy.ops.object.join()
    o = bpy.context.view_layer.objects.active; o.name = nom; return o
def markaz(o, c):
    o.data.transform(Matrix.Translation(-c)); o.location = c
for nom in sys.argv[3:] or MODEL:
    f, bur, oq, L = MODEL[nom]; bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=f"{SRC}/{f}.glb")
    M = [o for o in bpy.data.objects if o.type == "MESH"]
    for o in list(M):
        if o.name.startswith(TASHLA.get(nom, ("\0",)) or ("\0",)): M.remove(o); bpy.data.objects.remove(o)
    for o in M:
        if o.data.users > 1: o.data = o.data.copy()
        W = o.matrix_world.copy(); o.parent = None; o.animation_data_clear(); o.modifiers.clear(); o.data.transform(W); o.matrix_world = Matrix.Identity(4)
        if W.determinant() < 0: o.data.flip_normals()
    for o in [o for o in bpy.data.objects if o.type != "MESH"]: bpy.data.objects.remove(o)
    if nom == "panel": # to‘plamda yig‘ilgan uy yonida alohida panellar ham bor: ular olinmaydi
        for o in list(M):
            u, v = quti([o])
            if v.y < -30500 or u.x > 9000: M.remove(o); bpy.data.objects.remove(o)
        q = [o for o in M if quti([o])[0].y > -1e9]; print("PANEL", [(o.name[:16], [round(x) for x in quti([o])[0]], [round(x) for x in quti([o])[1]]) for o in q][::12])
    a, b = quti(M)
    if bur is None: bur = -90 if (b - a).y > (b - a).x else 0
    k = L / (b - a)["xyz".index(oq if bur in (0, 180) or oq == "z" else "y")] if L else {"kvartal": .0065, "metro": 1}[nom]
    T = Matrix.Rotation(math.radians(bur), 4, "Z") @ Matrix.Scale(k, 4)
    for o in M: o.data.transform(T)
    a, b = quti(M); c = Vector(((a.x + b.x) / 2, (a.y + b.y) / 2, a.z)) if nom != "kvartal" else Vector((0, 0, 0))
    for o in M: o.data.transform(Matrix.Translation(-c))
    qism = {}
    if nom == "sedan":
        for o in M:
            if o.name.startswith("Wheel_"): qism.setdefault("g_" + o.name[6:8].lower(), []).append(o)
    if nom == "velo":
        S = [(o, *quti([o])) for o in M]; dum = lambda a, b: abs((b - a).x - (b - a).z) < .03 * (b - a).x + .004
        kat = sorted((s for s in S if dum(s[1], s[2]) and .5 < (s[2] - s[1]).x < .8), key=lambda s: -(s[2] - s[1]).x); print("G‘ILDIRAK", [(s[0].name, [round(x, 3) for x in (s[1] + s[2]) / 2], round((s[2] - s[1]).x, 3)) for s in kat[:8]])
        for n, t in (("g_old", 1), ("g_orqa", -1)):
            h = next((s[1] + s[2]) / 2 for s in kat if (s[1] + s[2]).x * t > 0)
            qism[n] = [s[0] for s in S if ((s[1] + s[2]) / 2 - h).xz.length < .012 and (dum(s[1], s[2]) or (s[2] - s[1]).x < .1) ]
    if nom == "soat": # millar korpusdan ajratiladi
        o = birlash(M, "soat"); bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.separate(type="LOOSE"); bpy.ops.object.mode_set(mode="OBJECT"); M = [x for x in bpy.data.objects if x.type == "MESH"]
        for o in M:
            u, v = quti([o]); w = v - u
            if w.y < .0025 and .07 < w.x < .1 and .05 < w.z < .07: qism["daqiqa" if w.x > .087 else "soat_mil"] = [o]
    ol = {o for v in qism.values() for o in v}; asos = birlash([o for o in M if o not in ol], "asos")
    for n, v in qism.items(): o = birlash(v, n); a, b = quti([o]); markaz(o, (a + b) / 2 if nom != "soat" else Vector((0, (a.y + b.y) / 2, .155)))
    N = len(asos.data.polygons); lim = {"velo": 26000, "mars": 40000, "robot": 9000, "metro": 40000}.get(nom)
    if lim and N > lim:
        m = asos.modifiers.new("d", "DECIMATE"); m.ratio = lim / N; bpy.context.view_layer.objects.active = asos; bpy.ops.object.modifier_apply(modifier="d")
    a, b = quti([o for o in bpy.data.objects if o.type == "MESH"]); print("TAYYOR", nom, [round(x, 2) for x in a], [round(x, 2) for x in b], N, "->", len(asos.data.polygons), [(o.name, [round(x, 3) for x in o.location]) for o in bpy.data.objects])
    bpy.ops.export_scene.gltf(filepath=f"{OUT}/{nom}.glb", export_format="GLB", export_yup=True, export_animations=False)
