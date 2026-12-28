"""1.1-mavzu uchun hayotiy ko‘rinishdagi tasvirlar (Blender Cycles). Hammasi kompyuter grafikasi – fotosurat emas.
  python3 blender/rasmlar.py <nom> [sampl] [ulush]     nomlar: navigator yer_yaqin yer_uzoq iz shahar stadion mars sinfxona"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from asos import *
import random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
SAMPL = int(sys.argv[2]) if len(sys.argv) > 2 else 96; UL = float(sys.argv[3]) if len(sys.argv) > 3 else 1
W, H = int(1600 * UL), int(900 * UL); T = "/tmp/bl/tex"; os.makedirs(T, exist_ok=True)
YER = os.environ.get("YER", "/tmp/earth/x/package/example")  # three-globe paketidagi NASA Blue Marble
SHB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
sh = lambda k: ImageFont.truetype(SHB, k)


class Tez:
    """Minglab qutini material bo‘yicha bitta to‘rga yig‘adi (bpy.ops minglab obyektda juda sekin)."""
    def __init__(o): o.t = {}
    def quti(o, nom, x, y, z, w, d, h, m, *a, burch=None, M=None, **q):
        from mathutils import Matrix, Euler
        T_ = Matrix.Translation((x, y, z)) @ (Euler(burch).to_matrix().to_4x4() if burch else Matrix()); T_ = M @ T_ if M else T_; v, f = o.t.setdefault(m.name, ([], [])); n = len(v)
        v += [tuple(T_ @ Vector((sx * w / 2, sy * d / 2, sz * h / 2))) for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)]; f += [tuple(n + i for i in q_) for q_ in ((0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3))]
    def tugat(o):
        for k, (v, f) in o.t.items(): me = bpy.data.meshes.new(k); me.from_pydata(v, [], f); me.update(); ob = bpy.data.objects.new(k, me); bpy.context.collection.objects.link(ob); me.materials.append(bpy.data.materials[k])


def tugun(m): return m.node_tree.nodes, m.node_tree.links, m.node_tree.nodes["Principled BSDF"]


def xarita_ekrani():
    """Navigator ekrani: ko‘k chiziq – yo‘l (1,4 km), uzuq chiziq – to‘g‘ri masofa (1,0 km). Sonlar masshtabga mos: 100 px = 0,1 km."""
    w, h = 1080, 2220; im = Image.new("RGB", (w, h), "#e9ecef"); d = ImageDraw.Draw(im); random.seed(8)
    for i in range(-1, 9):
        for j in range(-1, 18): x, y = i * 160 + 20, j * 160 + 20; d.rounded_rectangle([x + 14, y + 14, x + 146, y + 146], 10, fill=random.choice(["#dfe3e8", "#d9dee4", "#e4e0d6", "#cfe5cb" if random.random() < .35 else "#dfe3e8"]))
    for i in range(0, 9): d.line([(i * 160 + 20, 0), (i * 160 + 20, h)], fill="#ffffff", width=26)
    for j in range(0, 16): d.line([(0, j * 160 + 20), (w, j * 160 + 20)], fill="#ffffff", width=26)
    d.line([(0, 1300), (w, 900)], fill="#ffe28a", width=0); A, C, B = (180, 1620), (180, 820), (780, 820)
    d.line([A, C, B], fill="#0b57d0", width=40, joint="curve"); d.line([A, C, B], fill="#3f8cff", width=26, joint="curve"); [d.ellipse([p[0] - 13, p[1] - 13, p[0] + 13, p[1] + 13], fill="#3f8cff") for p in (C,)]
    n = 22
    for i in range(n):
        a, b = i / n, (i + .55) / n; d.line([(A[0] + (B[0] - A[0]) * a, A[1] + (B[1] - A[1]) * a), (A[0] + (B[0] - A[0]) * b, A[1] + (B[1] - A[1]) * b)], fill="#0f8a4b", width=16)
    d.ellipse([A[0] - 46, A[1] - 46, A[0] + 46, A[1] + 46], fill="#ffffff"); d.ellipse([A[0] - 32, A[1] - 32, A[0] + 32, A[1] + 32], fill="#1a73e8")
    d.ellipse([B[0] - 50, B[1] - 130, B[0] + 50, B[1] - 30], fill="#d93025"); d.polygon([(B[0] - 42, B[1] - 56), (B[0] + 42, B[1] - 56), B], fill="#d93025"); d.ellipse([B[0] - 18, B[1] - 98, B[0] + 18, B[1] - 62], fill="#fff")
    d.rounded_rectangle([40, 110, w - 40, 400], 44, fill="#0c5c3a"); d.polygon([(150, 160), (90, 240), (130, 240), (130, 340), (170, 340), (170, 240), (210, 240)], fill="#fff"); d.text((270, 170), "800 m", font=sh(110), fill="#fff"); d.text((270, 305), "→ 600 m", font=sh(60), fill="#bfe8d2")
    d.rounded_rectangle([0, h - 360, w, h + 60], 60, fill="#ffffff"); d.text((70, h - 300), "1,4 km", font=sh(130), fill="#0b57d0"); d.text((610, h - 280), "3 min", font=sh(96), fill="#1f2937"); d.line([(70, h - 120), (170, h - 120)], fill="#0f8a4b", width=16); d.text((200, h - 158), "1,0 km", font=sh(64), fill="#0f8a4b")
    f = f"{T}/xarita.png"; im.save(f); return f


def navigator():
    yangi(SAMPL, W, H); osmon("city", 1.1, 200)
    pl = shovqin(mat("torpedo", "#1b1d20", gadir=.62), 900, relyef=.35, masofa=.0004); quti("torp", 0, .16, -.14, 1.6, .55, .10, pl, .03, 6); quti("torp2", 0, -.12, -.20, 1.6, .16, .09, pl, .03, 6)
    for x in (-.30, .30): quti("shamol", x, -.045, -.155, .16, .02, .07, mat("qora", "#0c0d0f", gadir=.3), .008); [quti("par", x, -.057, -.18 + i * .013, .148, .012, .004, mat("kumush", "#9aa0a6", metal=1, gadir=.3), .001, burch=(.5, 0, 0)) for i in range(5)]
    yz = "/tmp/bl/tex/xarita.png"; xarita_ekrani(); P = bpy.data.objects.new("P", None); bpy.context.collection.objects.link(P); q = dict(ota=P)
    quti("tel", 0, 0, 0, .0742, .0086, .152, mat("ramka", "#2b2f36", metal=.9, gadir=.28), .0042, 5, **q); quti("shisha", 0, -.0042, 0, .0712, .0012, .149, mat("oyna", "#050607", gadir=.05), .0005, **q)
    e = tekis("ekran", 0, -.00488, 0, .0676, .1390, mat("ekr", "#000000", gadir=.08, rasm=yz, nur=.95), ota=P, burch=(math.pi / 2, 0, 0)); P.location = (0, -.02, .02); P.rotation_euler = (-.20, 0, .16)
    k = mat("kron", "#101113", gadir=.35); quti("ushlagich", 0, .001, -.066, .05, .024, .014, k, .004); [quti("qisqich", s * .0415, -.018, .01, .008, .022, .04, k, .003, burch=(-.2, 0, .16)) for s in (-1, 1)]; naycha("oyoq", [(0, .004, -.06), (0, .03, -.075), (0, .06, -.10)], .009, k); silindr("asos", 0, .07, -.088, .034, .014, k, faska=.004)
    # oldingi oyna ortidagi ko‘cha: asfalt va yo‘l chizig‘i
    a = shovqin(mat("asf", "#4a4c50", gadir=.9), 30, "#3a3c40", .8); tekis("yol", 0, 40, -1.35, 9, 90, a); [quti("ch", 0, 6 + i * 6, -1.345, .14, 2.6, .004, mat("oqch", "#e9e9e4", gadir=.7)) for i in range(12)]; tekis("yer", 0, 60, -1.40, 300, 160, shovqin(mat("mays", "#55793a", gadir=.95), 3, "#7a9a4a", .9)); [quti("trot", s * 5.4, 40, -1.30, 1.8, 90, .12, mat("trotuar", "#a7a59d", gadir=.9)) for s in (-1, 1)]
    random.seed(4); [quti("uy", s * random.uniform(13, 16), 14 + i * 13, 3, 9, 10.5, random.uniform(7, 13), shovqin(mat(f"uy{i % 4}", ["#d9c7a7", "#c9b295", "#e6dcc8", "#b9a084"][i % 4], gadir=.9), 1.2, "#b59d7c", .9)) for i in range(7) for s in (-1, 1)]
    kamera((.075, -.50, .07), (.004, 0, .004), 58, 4); render("navigator")


def yer(uzoq):
    s = yangi(SAMPL, W, H); w = s.world; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[1].default_value = 0
    bpy.ops.mesh.primitive_uv_sphere_add(segments=256, ring_count=128, radius=1); E = bpy.context.object; [setattr(p, "use_smooth", True) for p in E.data.polygons]; m = mat("yer", "#ffffff", gadir=.55, rasm=f"{YER}/img/earth-blue-marble.jpg"); E.data.materials.append(m); n, l, b = tugun(m)
    t = n.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(f"{YER}/img/earth-topology.png"); t.image.colorspace_settings.name = "Non-Color"; u = n.new("ShaderNodeBump"); u.inputs["Strength"].default_value = .5; u.inputs["Distance"].default_value = .012; l.new(t.outputs[0], u.inputs["Height"]); l.new(u.outputs[0], b.inputs["Normal"])
    v = n.new("ShaderNodeTexImage"); v.image = bpy.data.images.load(f"{YER}/img/earth-water.png"); v.image.colorspace_settings.name = "Non-Color"; r = n.new("ShaderNodeMapRange"); r.inputs["To Min"].default_value = .75; r.inputs["To Max"].default_value = .32; l.new(v.outputs[0], r.inputs[0]); l.new(r.outputs[0], b.inputs["Roughness"])
    bpy.ops.mesh.primitive_uv_sphere_add(segments=192, ring_count=96, radius=1.006); C = bpy.context.object; [setattr(p, "use_smooth", True) for p in C.data.polygons]; m = mat("bulut", "#ffffff", gadir=1); C.data.materials.append(m); n, l, b = tugun(m); t = n.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(f"{YER}/clouds/clouds.png"); l.new(t.outputs["Alpha"], b.inputs["Alpha"])
    bpy.ops.mesh.primitive_uv_sphere_add(segments=128, ring_count=64, radius=1.022); A = bpy.context.object; [setattr(p, "use_smooth", True) for p in A.data.polygons]; m = bpy.data.materials.new("atm"); m.use_nodes = True; n = m.node_tree.nodes; n.clear(); o = n.new("ShaderNodeOutputMaterial"); mx = n.new("ShaderNodeMixShader"); tr = n.new("ShaderNodeBsdfTransparent"); df = n.new("ShaderNodeBsdfDiffuse"); df.inputs[0].default_value = (.12, .38, 1, 1); f = n.new("ShaderNodeLayerWeight"); f.inputs[0].default_value = .22; L = m.node_tree.links; L.new(f.outputs["Facing"], mx.inputs[0]); L.new(tr.outputs[0], mx.inputs[1]); L.new(df.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], o.inputs[0]); A.data.materials.append(m)
    for o_ in (E, C): o_.rotation_euler[2] = math.radians(-155)  # Markaziy Osiyo ko‘rinadi
    quyosh(4.2, 22, 62, .5, "#fffaf0"); kamera((0, -4.6, 2.75), (0, 0, 0), 54); render("yer_yaqin")


def yer_uzoq():
    """Yer orbitasi miqyosi: Quyosh diametri 1,39 mln km, orbita radiusi 150 mln km – orbita masshtabda, jismlar ko‘rinishi uchun kattalashtirilgan."""
    s = yangi(SAMPL, W, H); w = s.world; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[1].default_value = 0; random.seed(12)
    for i in range(900):
        a, b = random.uniform(0, math.tau), math.asin(random.uniform(-1, 1)); R = 400; bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=random.choice([.12, .16, .2, .3]), location=(R * math.cos(b) * math.cos(a), R * math.cos(b) * math.sin(a), R * math.sin(b))) if i < 1 else None
        if i == 0: YU = bpy.context.object; YU.data.materials.append(mat("yulduz", "#ffffff", nur=6))
        else: o = bpy.data.objects.new("y", YU.data); bpy.context.collection.objects.link(o); o.location = (R * math.cos(b) * math.cos(a), R * math.cos(b) * math.sin(a), R * math.sin(b)); k = random.uniform(.5, 2); o.scale = (k, k, k)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=96, ring_count=48, radius=1.0); Q = bpy.context.object; [setattr(p, "use_smooth", True) for p in Q.data.polygons]; m = mat("quyosh", "#ffb53d", nur=2.2); shovqin(m, 5, "#ff7a1a", .8); n, l, b = tugun(m); l.new(b.inputs["Base Color"].links[0].from_socket, b.inputs["Emission Color"]); Q.data.materials.append(m)
    naycha("orbita", [(9 * math.cos(i * math.tau / 256), 9 * math.sin(i * math.tau / 256), 0) for i in range(256)], .014, mat("orb", "#7fb0ff", nur=.8), yopiq=True)
    f = math.radians(28); bpy.ops.mesh.primitive_uv_sphere_add(segments=64, ring_count=32, radius=.30, location=(9 * math.cos(f), 9 * math.sin(f), 0)); E = bpy.context.object; [setattr(p, "use_smooth", True) for p in E.data.polygons]; E.data.materials.append(mat("yer2", "#ffffff", gadir=.6, rasm=f"{YER}/img/earth-blue-marble.jpg")); l = bpy.data.lights.new("p", "POINT"); l.energy = 26000; l.shadow_soft_size = 1; o = bpy.data.objects.new("p", l); bpy.context.collection.objects.link(o); o.visible_camera = False; Q.visible_shadow = False
    kamera((0, -21, 9.5), (0, -.6, 0), 38); s.use_nodes = False; render("yer_uzoq")


def relyef(nom, a, b, n, f, m, z=0):
    """f(x, y) balandlikli sirt."""
    import numpy as np
    xs, ys = np.linspace(-a / 2, a / 2, n), np.linspace(-b / 2, b / 2, int(n * b / a)); X, Y = np.meshgrid(xs, ys); Z = f(X, Y) + z; v = np.stack([X, Y, Z], -1).reshape(-1, 3); r, c = Y.shape
    i = np.arange((r - 1) * c).reshape(r - 1, c)[:, :-1].ravel(); q = np.stack([i, i + 1, i + c + 1, i + c], 1); me = bpy.data.meshes.new(nom); me.from_pydata(v.tolist(), [], q.tolist()); me.polygons.foreach_set("use_smooth", np.ones(len(q), bool)); o = bpy.data.objects.new(nom, me); bpy.context.collection.objects.link(o); me.materials.append(m); return o


def nois(seed, ks, amp):
    """Silliq tasodifiy relyef (yo‘nalishi har xil sinuslar yig‘indisi)."""
    import numpy as np
    g = np.random.default_rng(seed); S = [(g.uniform(0, 6.28), g.uniform(0, 6.28), k * g.uniform(.7, 1.4), a) for k, a in zip(ks, amp) for _ in range(5)]
    return lambda X, Y: sum(a / 5 ** .5 * np.sin(k * (X * np.cos(f) + Y * np.sin(f)) + p) for f, p, k, a in S)


def iz():
    """Qumda dumalagan to‘p izi – trayektoriya."""
    import numpy as np
    yangi(SAMPL, W, H); osmon("sky", .5, 100); base = nois(3, [3, 7, 26, 60, 130], [.020, .010, .0030, .0016, .0009]); P = np.array([[-1.45, -.75 + 0 * 0], [0, 0]]); t = np.linspace(0, 1, 500); px = -1.5 + 2.35 * t; py = -.55 + 1.05 * t + .34 * np.sin(5.6 * t)
    def f(X, Y):
        Z = base(X, Y); d = np.full(X.shape, 9.0)
        for a, b in zip(px[::3], py[::3]): d = np.minimum(d, (X - a) ** 2 + (Y - b) ** 2)
        d = np.sqrt(d); return Z * (1 - .8 * np.exp(-(d / .06) ** 2)) - .036 * np.exp(-(d / .05) ** 2) + .011 * np.exp(-((d - .085) / .022) ** 2)
    m = shovqin(mat("qum", "#d2ad78", gadir=.95), 420, "#b98f5c", .7, relyef=.55, masofa=.0022); relyef("qum", 6.5, 5.4, 1100, f, m); r = .11
    import mathutils
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=1); B = bpy.context.object  # futbol to‘pi: kesik ikosaedrga yaqin naqsh
    bpy.data.objects.remove(B); bpy.ops.mesh.primitive_uv_sphere_add(segments=96, ring_count=64, radius=r, location=(float(px[-1]), float(py[-1]), r - .018)); B = bpy.context.object; [setattr(p, "use_smooth", True) for p in B.data.polygons]
    g = (1 + 5 ** .5) / 2; ik = [mathutils.Vector(v).normalized() for a in (-1, 1) for b in (-g, g) for v in ((0, a, b), (a, b, 0), (b, 0, a))]; ub = 0.36; oq, qo, cho = mat("top_oq", "#f1f1ec", gadir=.38, qatlam=.3), mat("top_qora", "#15171a", gadir=.38, qatlam=.3), mat("top_chok", "#5a5a58", gadir=.8); [B.data.materials.append(x) for x in (oq, qo, cho)]
    def besh(v):
        c = max(ik, key=lambda q: q.dot(v)); u = c.orthogonal().normalized() if False else (min(ik, key=lambda q: abs(q.dot(c) - .447)) - c * .447).normalized(); w = c.cross(u); a = math.atan2(v.dot(w), v.dot(u)); k = (a + math.pi / 5) % (math.tau / 5) - math.pi / 5; return math.acos(min(1, c.dot(v))) * math.cos(k)
    for p in B.data.polygons: d = besh(p.center.normalized()); p.material_index = 1 if d < .285 else 2 if d < .305 else 0
    B.rotation_euler = (.5, .3, .8); quyosh(4.2, 21, 25, .6, "#ffe0b5"); kamera((.55, -1.85, 1.42), (.0, -.02, 0), 32, 11); render("iz")


def shahar():
    """Mavzedagi misol: 400 m + 300 m yo‘l, 500 m ko‘chish. 1 birlik = 10 m; kvartal 100 m, ko‘cha 16 m."""
    yangi(SAMPL, W, H); osmon("park", .75, 40); random.seed(21); TZ = Tez(); quti = TZ.quti; from mathutils import Matrix
    tekis("asf", 20, 15, 0, 160, 160, shovqin(mat("asf", "#54565a", gadir=.92), 2.5, "#484a4e", .9)); tro = shovqin(mat("tro", "#b3afa4", gadir=.9), 6, "#a09c90", .9); may = shovqin(mat("may", "#5c8a3a", gadir=.95), 5, "#84a84f", .9, relyef=.4, masofa=.05); tom = [shovqin(mat(f"tom{i}", c, gadir=.75), 3, c2, .9, relyef=.2, masofa=.03) for i, (c, c2) in enumerate((("#a9745c", "#946150"), ("#8b8f95", "#777b82"), ("#c9c4b8", "#b3aea2"), ("#6f7d8c", "#5f6c7a")))]
    def der(nom, asos, k=(1.0, .62)):
        m = mat(nom, asos, gadir=.8); n, l, b = tugun(m); c = n.new("ShaderNodeTexCoord"); br = n.new("ShaderNodeTexBrick"); br.offset = 0; br.inputs["Scale"].default_value = 1; br.inputs["Brick Width"].default_value = .36; br.inputs["Row Height"].default_value = .32; br.inputs["Mortar Size"].default_value = .085; br.inputs["Color1"].default_value = (.03, .05, .08, 1); br.inputs["Color2"].default_value = (.10, .15, .21, 1); br.inputs["Mortar"].default_value = (*srgb(asos), 1)
        x = n.new("ShaderNodeSeparateXYZ"); y = n.new("ShaderNodeCombineXYZ"); ad = n.new("ShaderNodeMath"); l.new(c.outputs["Object"], x.inputs[0]); l.new(x.outputs[0], ad.inputs[0]); l.new(x.outputs[1], ad.inputs[1]); l.new(ad.outputs[0], y.inputs[0]); l.new(x.outputs[2], y.inputs[1]); l.new(y.outputs[0], br.inputs["Vector"]); l.new(br.outputs["Color"], b.inputs["Base Color"]); r = n.new("ShaderNodeMapRange"); r.inputs["To Min"].default_value = .12; r.inputs["To Max"].default_value = .85; l.new(br.outputs["Fac"], r.inputs[0]); l.new(r.outputs[0], b.inputs["Roughness"]); return m
    dev = [der(f"dev{i}", c) for i, c in enumerate(("#e2d2b4", "#d8c3a5", "#efe8da", "#c9b7a0", "#d6d8da"))]; barg = [shovqin(mat(f"barg{i}", c, gadir=.9), 9, c2, .9) for i, (c, c2) in enumerate((("#3f6b2a", "#5c8c3a"), ("#4d7a30", "#77a045")))]; tan = mat("tana", "#5b4330", gadir=.9)
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4, radius=.42); D0 = bpy.context.object; dm = D0.modifiers.new("d", "DISPLACE"); tx = bpy.data.textures.new("t", "CLOUDS"); tx.noise_scale = .28; dm.texture = tx; dm.strength = .35; bpy.ops.object.convert(target="MESH"); D0.location = (-300, 0, 0); D1 = D0.data.copy(); D0.data.materials.append(barg[0]); D1.materials.append(barg[1])
    def daraxt(x, y, k=1):
        o = bpy.data.objects.new("d", random.choice([D0.data, D1])); bpy.context.collection.objects.link(o); k *= random.uniform(.75, 1.25); o.location = (x, y, .62 * k); o.scale = (k, k, k * 1.1); o.rotation_euler[2] = random.uniform(0, 6)
    S = 10; kocha = 1.6
    for i in range(-3, 8):
        for j in range(-3, 8):
            x0, y0 = i * S + kocha / 2, j * S + kocha / 2; a = S - kocha; quti("kv", x0 + a / 2, y0 + a / 2, .02, a, a, .04, tro, .02); quti("ov", x0 + a / 2, y0 + a / 2, .035, a - .7, a - .7, .04, may)
            if (i, j) in ((1, 1), (5, 4)): [daraxt(x0 + random.uniform(.6, a - .6), y0 + random.uniform(.6, a - .6), 1.2) for _ in range(34)]; continue
            n = random.choice([2, 2, 3]); c = (a - 1.0) / n
            for u in range(n):
                for v in range(n):
                    if random.random() < .14: [daraxt(x0 + .5 + c * (u + random.random()), y0 + .5 + c * (v + random.random())) for _ in range(5)]; continue
                    w, d, h = c * random.uniform(.62, .84), c * random.uniform(.55, .8), random.choice([.96, .96, 1.28, 1.6, 1.6, 2.88]) if n == 2 else random.choice([.64, .64, .96]); X, Y = x0 + .5 + c * (u + .5), y0 + .5 + c * (v + .5); quti("b", X, Y, h / 2 + .04, w, d, h, random.choice(dev)); quti("t", X, Y, h + .07, w + .08, d + .08, .08, random.choice(tom), .01); quti("t2", X + w * .2, Y, h + .19, .3, .3, .18, tom[1], .01)
            for q in range(7): daraxt(x0 + .25 + q * (a - .5) / 6, y0 + .22, .55); daraxt(x0 + .22, y0 + .25 + q * (a - .5) / 6, .55)
    ch = mat("ch", "#e8e6de", gadir=.7)
    for i in range(-3, 8):
        for t in range(-30, 80): quti("c", i * S, t + .3, .004, .035, .42, .006, ch); quti("c", t + .3, i * S, .004, .42, .035, .006, ch)
        for j in range(-3, 8): [quti("z", i * S + (-.55 + .22 * k), j * S + 1.0, .005, .11, .42, .006, ch) for k in range(6)]
    rang = [mat(f"m{i}", c, gadir=.2, qatlam=1, metal=.2) for i, c in enumerate(("#f4f4f2", "#1f2328", "#a9b0b7", "#8f1d1d", "#1d3f7a", "#f2f2f0"))]; oy = mat("moy", "#0b0f14", gadir=.06)
    def mosh(x, y, b, m, k=1): q = dict(M=Matrix.Translation((x, y, 0)) @ Matrix.Rotation(b, 4, "Z")); quti("m1", 0, 0, .062 * k, .45 * k, .18 * k, .07 * k, m, **q); quti("m2", -.02 * k, 0, .115 * k, .25 * k, .155 * k, .055 * k, oy, **q); quti("m3", -.02 * k, 0, .1435 * k, .19 * k, .14 * k, .008 * k, m, **q)
    for _ in range(150): i, t = random.randint(-3, 7), random.uniform(-28, 75); s_ = random.choice([-1, 1]); (mosh(t, i * S - .38 * s_, 0 if s_ > 0 else math.pi, random.choice(rang)) if random.random() < .5 else mosh(i * S + .38 * s_, t, math.pi / 2 * s_, random.choice(rang)))
    mosh(.0, .0, 0, mat("sariqm", "#f5b301", gadir=.2, qatlam=1), 1.7)
    TZ.tugat(); quyosh(3.6, 48, 40, .8, "#fff3df"); kamera((22, -34, 50), (20.5, 13.5, 0), 38); s = bpy.context.scene; from bpy_extras.object_utils import world_to_camera_view as wc; bpy.context.view_layer.update()
    for nom, p in dict(A=(0, 0, .1), C=(40, 0, .1), B=(40, 30, .1)).items(): q = wc(s, s.camera, Vector(p)); print("NUQTA", nom, round(q.x * 1600), round((1 - q.y) * 900))
    render("shahar")


def stadion():
    """400 m li yugurish yo‘lagi: to‘g‘ri qismlar 84,39 m, ichki radius 36,5 m, 8 yo‘lak × 1,22 m. 1 birlik = 1 m."""
    yangi(SAMPL, W, H); TZ = Tez(); quti = TZ.quti; osmon("park", .8, 70); L, R, E = 84.39, 36.5, 1.22
    def oval(r, z=0, n=64): return [(L / 2 + r * math.cos(a), r * math.sin(a), z) for a in (-math.pi / 2 + math.pi * i / n for i in range(n + 1))] + [(-L / 2 + r * math.cos(a), r * math.sin(a), z) for a in (math.pi / 2 + math.pi * i / n for i in range(n + 1))]
    def halqa(nom, r0, r1, z, m):
        a, b = oval(r0, z), oval(r1, z); n = len(a); me = bpy.data.meshes.new(nom); me.from_pydata(a + b, [], [(i, (i + 1) % n, n + (i + 1) % n, n + i)[::-1] for i in range(n)]); o = bpy.data.objects.new(nom, me); bpy.context.collection.objects.link(o); me.materials.append(m); me.validate(); return o
    tekis("yer", 0, 0, -.05, 900, 900, shovqin(mat("mays2", "#5e7f3b", gadir=.95), .25, "#7f9a4c", .9)); halqa("bet", R + 8 * E, R + 8 * E + 7, -.02, shovqin(mat("beton", "#a9a69c", gadir=.9), 1.5, "#98958a", .9)); halqa("tartan", R - .3, R + 8 * E + .3, 0, shovqin(mat("tartan", "#b23a2a", gadir=.85), 6, "#a13324", .9, relyef=.25, masofa=.02)); oq = mat("oqch", "#f3f2ec", gadir=.7)
    for i in range(9): halqa("ch", R + i * E - .035, R + i * E + .035, .012, oq)
    ov = oval(R - .4, .005); me = bpy.data.meshes.new("m"); me.from_pydata(ov, [], [tuple(range(len(ov)))]); o = bpy.data.objects.new("m", me); bpy.context.collection.objects.link(o); m = mat("maydon", "#3f7a2f", gadir=.95); n, l, b = tugun(m); c = n.new("ShaderNodeTexCoord"); wv = n.new("ShaderNodeTexWave"); wv.wave_profile = "SIN"; wv.inputs["Scale"].default_value = .063; rm = n.new("ShaderNodeValToRGB"); rm.color_ramp.elements[0].position = .47; rm.color_ramp.elements[0].color = (*srgb("#3d7530"), 1); rm.color_ramp.elements[1].position = .53; rm.color_ramp.elements[1].color = (*srgb("#558f3d"), 1); l.new(c.outputs["Object"], wv.inputs[0]); l.new(wv.outputs["Fac"], rm.inputs[0]); l.new(rm.outputs[0], b.inputs["Base Color"]); me.materials.append(m)
    def ch(x0, y0, x1, y1, w=.14): quti("c", (x0 + x1) / 2, (y0 + y1) / 2, .02, abs(x1 - x0) + w, abs(y1 - y0) + w, .01, oq)
    a, b = 50, 32; [ch(-a, s * b, a, s * b) for s in (-1, 1)]; [ch(s * a, -b, s * a, b) for s in (-1, 1)]; ch(0, -b, 0, b)
    for s in (-1, 1): ch(s * a, -20, s * (a - 16.5), -20); ch(s * a, 20, s * (a - 16.5), 20); ch(s * (a - 16.5), -20, s * (a - 16.5), 20); [quti("darv", s * a, y, 1.22, .12, .12, 2.44, oq) for y in (-3.66, 3.66)]; quti("darv", s * a, 0, 2.44, .12, 7.4, .12, oq)
    naycha("doira", [(9.15 * math.cos(i * math.tau / 96), 9.15 * math.sin(i * math.tau / 96), .02) for i in range(96)], .07, oq, yopiq=True); fx = L / 2; [quti("fin", fx, -(R + (i + .5) * E), .015, .30, E, .008, oq) for i in range(8)]
    kr = [mat(f"kr{i}", c, gadir=.6) for i, c in enumerate(("#1f5fae", "#e8e8e6", "#1f5fae"))]
    for q in range(12): quti("trib", 0, R + 8 * E + 10 + q * .85, .3 + q * .42, 96, .8, .5, mat("tb", "#b9b7b0", gadir=.9)); [quti("k", -46 + k * 1.02, R + 8 * E + 10 + q * .85, .75 + q * .42, .5, .45, .42, kr[(k // 14 + q // 6) % 3], .05) for k in range(91)]
    quti("tom", 0, R + 8 * E + 16, 11.5, 100, 14, .35, mat("tomm", "#e6e8ea", gadir=.4, metal=.3)); [silindr("ust", x, R + 8 * E + 21, 5.6, .28, 11.5, mat("ustun", "#d8dadc", gadir=.4, metal=.5)) for x in range(-45, 50, 15)]; random.seed(3)
    for sx in (-1, 1):
        for sy in (-1, 1): silindr("chiroq", sx * 78, sy * 56, 14, .35, 28, mat("temir", "#c4c8cc", metal=.8, gadir=.4)); quti("panel", sx * 78, sy * 56, 28.5, 5, .5, 3.2, mat("lampa", "#f7f7f2", gadir=.2), burch=(0, 0, .6 * sx * sy))
    bm = shovqin(mat("barg", "#3f6b2a", gadir=.9), 1.2, "#5f8f3c", .9); bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=5, radius=4); D0 = bpy.context.object; dm = D0.modifiers.new("d", "DISPLACE"); tx = bpy.data.textures.new("t", "CLOUDS"); tx.noise_scale = 1.5; dm.texture = tx; dm.strength = 3.0; bpy.ops.object.convert(target="MESH"); D0.data.materials.append(bm); D0.location = (0, -900, 0)
    for i in range(420):
        a = random.uniform(0, math.tau); q = random.uniform(78, 210); x, y = (q + 45) * math.cos(a), q * math.sin(a) + 8
        if abs(x) < 95 and -58 < y < 80: continue
        o = bpy.data.objects.new("d", D0.data); bpy.context.collection.objects.link(o); k = random.uniform(.7, 1.4); o.location = (x, y, 4.4 * k); o.scale = (k, k, 1.2 * k); o.rotation_euler[2] = a * 7
    # yuguruvchi (sodda, uzoqdan ko‘rinadi)
    te, ki, sr = mat("teri", "#8d5b3e", gadir=.6), mat("koylak", "#ffd400", gadir=.7), mat("shorti", "#12355b", gadir=.7); x, y = fx - 1, -(R + .6 * 1); quti("tana", x, y, 1.18, .28, .42, .58, ki, .1); quti("sht", x, y, .86, .26, .36, .22, sr, .07); bpy.ops.mesh.primitive_uv_sphere_add(radius=.13, location=(x + .05, y, 1.64)); bpy.context.object.data.materials.append(te); naycha("o1", [(x, y - .1, .8), (x + .32, y - .1, .5), (x + .12, y - .1, .1)], .07, te); naycha("o2", [(x, y + .1, .8), (x - .1, y + .1, .45), (x - .5, y + .1, .5)], .07, te); naycha("q1", [(x, y - .24, 1.4), (x - .22, y - .28, 1.15), (x + .02, y - .27, 1.0)], .045, te); naycha("q2", [(x, y + .24, 1.4), (x + .12, y + .28, 1.12), (x + .34, y + .25, 1.3)], .045, te)
    TZ.tugat(); quyosh(3.8, 42, 35, .6, "#fff4e2"); kamera((38, -134, 78), (3, -2, 0), 30.5); s = bpy.context.scene; from bpy_extras.object_utils import world_to_camera_view as wc; bpy.context.view_layer.update()
    for nom, p in dict(start=(fx, -(R + .6), .1), chap=(-L / 2, -(R + .6), 0), yuqori=(0, R + .6, 0), ong=(L / 2 + R, 0, 0), chapuch=(-L / 2 - R, 0, 0)).items(): q = wc(s, s.camera, Vector(p)); print("NUQTA", nom, round(q.x * 1600), round((1 - q.y) * 900))
    render("stadion")


def mars():
    import numpy as np
    yangi(SAMPL, W, H); w = bpy.context.scene.world; w.use_nodes = True; n = w.node_tree.nodes; l = w.node_tree.links; bg = n["Background"]; c = n.new("ShaderNodeTexCoord"); x = n.new("ShaderNodeSeparateXYZ"); r = n.new("ShaderNodeValToRGB"); r.color_ramp.elements[0].position = .0; r.color_ramp.elements[0].color = (*srgb("#d9b48f"), 1); r.color_ramp.elements[1].position = .45; r.color_ramp.elements[1].color = (*srgb("#a9866a"), 1); l.new(c.outputs["Generated"], x.inputs[0]); l.new(x.outputs[2], r.inputs[0]); l.new(r.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = .75
    kat, may = nois(5, [.05, .11, .3], [.55, .28, .09]), nois(6, [1.1, 3, 9, 24], [.05, .022, .007, .003]); tt = np.linspace(0, 1, 260); cx = lambda t: 1.2 - 9 * t + 6.5 * np.sin(3.3 * t); cy = lambda t: -7 + 43 * t; Px, Py = cx(tt), cy(tt)
    def f(X, Y):
        Z = kat(X, Y) + may(X, Y); d = np.full(X.shape, 99.0); s = np.zeros(X.shape); yon = np.zeros(X.shape); dx, dy = np.gradient(Px), np.gradient(Py); q = np.hypot(dx, dy)
        for a, b, u, v in zip(Px, Py, dx / q, dy / q): e = (X - a) ** 2 + (Y - b) ** 2; k = e < d; d = np.where(k, e, d); yon = np.where(k, (X - a) * v - (Y - b) * u, yon); s = np.where(k, (X - a) * u + (Y - b) * v + b, s)
        for o in (-1.05, 1.05): g = np.exp(-((yon - o) / .20) ** 4); Z = Z - .055 * g * (1 + .25 * np.sin(s * 26)) + .022 * np.exp(-((np.abs(yon - o) - .30) / .07) ** 2)
        return Z
    m = shovqin(mat("marsq", "#a97c5e", gadir=.95), 1.6, "#8f6247", .8, relyef=.4, masofa=.03); relyef("yer", 60, 56, 1100, lambda X, Y: f(X, Y + 20), m).location = (0, 20, 0); uz = nois(9, [.006, .013, .03], [9, 5, 2]); relyef("uzoq", 900, 700, 260, lambda X, Y: np.maximum(-3, uz(X, Y) + np.clip((Y + 230) / 60, 0, 1) * 16 - 11), mat("uzq", "#b48a6b", gadir=1)).location = (0, 390, 0)
    random.seed(2); tosh = []
    for i in range(5): bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3, radius=1, location=(0, -500, 0)); o = bpy.context.object; dm = o.modifiers.new("d", "DISPLACE"); tx = bpy.data.textures.new(f"t{i}", "VORONOI"); tx.noise_scale = random.uniform(.6, 1.1); dm.texture = tx; dm.strength = random.uniform(.5, .9); bpy.ops.object.convert(target="MESH"); o.data.materials.append(shovqin(mat(f"tosh{i % 3}", ["#7d5a45", "#8f6b53", "#6a4e3e"][i % 3], gadir=.9), 5, "#a5805f", .8, relyef=.5, masofa=.03)); tosh.append(o.data)
    for i in range(1500):
        x_, y_ = random.uniform(-24, 24), random.uniform(-7, 42); j = int(np.argmin((Px - x_) ** 2 + (Py - y_) ** 2)); d = math.hypot(Px[j] - x_, Py[j] - y_)
        if d < 1.7: continue
        k = min(.6, .035 / max(.03, random.random()) ** .75); z = float(f(np.array([[x_]]), np.array([[y_]]))[0, 0]); o = bpy.data.objects.new("t", random.choice(tosh)); bpy.context.collection.objects.link(o); o.location = (x_, y_, z + k * .15); o.scale = (k, k * random.uniform(.7, 1.2), k * random.uniform(.5, .8)); o.rotation_euler = (random.uniform(-.3, .3), random.uniform(-.3, .3), random.uniform(0, 6))
    # olti g‘ildirakli rover (Perseverance o‘lchamlariga yaqin: 3 × 2,7 × 2,2 m; soddalashtirilgan model)
    t0 = .40; x0, y0 = float(cx(t0)), float(cy(t0)); fi = math.atan2(float(cy(t0 + .01) - cy(t0)), float(cx(t0 + .01) - cx(t0))); z0 = float(f(np.array([[x0]]), np.array([[y0]]))[0, 0]); Rv = bpy.data.objects.new("rover", None); bpy.context.collection.objects.link(Rv); q = dict(ota=Rv); oq, qo, al, jez, km = mat("roq", "#e6e4de", gadir=.45), mat("rqo", "#1c1d20", gadir=.6), mat("ral", "#b9bcc0", metal=1, gadir=.35), mat("rjz", "#b98b3e", metal=1, gadir=.35), mat("rkm", "#3a3c40", gadir=.5)
    quti("rk", 0, 0, 1.05, 1.75, 1.15, .42, oq, .05, **q); quti("rd", 0, 0, 1.29, 1.95, 1.30, .05, oq, .02, **q); quti("rtg", -1.25, 0, 1.18, .62, .55, .5, qo, .04, burch=(0, .5, 0), **q); [quti("rq", -1.25 + .04 * k, 0, 1.2, .012, .8, .58, al, burch=(0, .5, 0), **q) for k in (-6, -3, 0, 3, 6)]; naycha("mct", [(.75, .45, 1.3), (.75, .45, 2.05)], .055, oq, Rv); quti("bosh", .78, .45, 2.12, .22, .42, .24, oq, .03, **q); silindr("koz", .90, .45, 2.15, .085, .04, qo, "x", **q); [silindr("koz2", .90, .45 + s_, 2.05, .03, .03, qo, "x", **q) for s_ in (-.14, .14)]; silindr("ant", -.45, -.40, 1.55, .15, .03, oq, **q); naycha("ant2", [(-.45, -.40, 1.3), (-.45, -.40, 1.54)], .02, al, Rv); silindr("uhf", -.75, .45, 1.45, .06, .30, oq, **q); naycha("qol", [(.95, -.35, 1.0), (1.35, -.35, 1.35), (1.75, -.25, .95)], .05, oq, Rv); quti("tur", 1.8, -.25, .82, .28, .32, .34, al, .04, **q)
    for sy in (-1, 1):
        naycha("ko", [(1.05, sy * 1.0, .42), (.55, sy * .92, .92), (-.15, sy * .92, .80), (-1.05, sy * 1.0, .42)], .04, al, Rv); naycha("ko2", [(-.15, sy * .92, .80), (0, sy * 1.0, .42)], .04, al, Rv)
        for wx in (1.05, 0, -1.05):
            silindr("gl", wx, sy * 1.05, .262, .262, .33, km, "y", .015, **q); silindr("gd", wx, sy * 1.05, .262, .10, .345, al, "y", **q)
            for k in range(24): a = k * math.tau / 24; quti("tsh", wx + .264 * math.cos(a), sy * 1.05, .262 + .264 * math.sin(a), .012, .32, .012, al, burch=(0, -a, 0), **q)
    Rv.location = (x0, y0, z0 - .03); Rv.rotation_euler[2] = fi; quyosh(4.4, 26, 65, .35, "#ffe6cc"); kamera((4.6, -5.6, 2.9), (-.4, 9, .15), 30); s = bpy.context.scene; render("mars")


def sinfxona():
    import lab_1_1 as La
    H = La.hammasi(); s = bpy.context.scene; s.cycles.samples = SAMPL; s.render.resolution_x, s.render.resolution_y = globals()["W"], globals()["H"]; z = .0027
    from jihoz import teks_gilam
    def ekr(nom, w, h, a, b, rang):
        im = Image.new("RGB", (w, h), "#04141c"); d = ImageDraw.Draw(im)
        if a: d.text((w / 2, h * .2), a, font=sh(int(h * .15)), fill="#9fd8ec", anchor="mm")
        d.text((w / 2, h * (.62 if a else .5)), b, font=sh(int(h * (.36 if a else .5))), fill=rang, anchor="mm"); f = f"{T}/{nom}.png"; im.save(f); return mat(nom, "#000000", rasm=f, nur=1.6, gadir=.2)
    for o, m in (("ara_ekran", ekr("e1", 640, 360, "HODOMETR  s", "1,40 m", "#63f0a2")), ("sek_ekran", ekr("e2", 420, 200, "", "7,0 s", "#ffd75a"))): d = bpy.data.objects[o].data; d.materials.clear(); d.materials.append(m)
    for k in "ASO": H[k].location.z = z
    H["A"].location = (.8, .6, z); H["A"].rotation_euler[2] = 1.57; H["S"].location = (.36, -.15, z); H["S"].scale = (1.5,) * 3; H["B1"].location = (0, 0, z); H["R"].location = (3, -3, -1); H["B2"].location = (.8, .6, z); H["B2"].location.x += .0; naycha("iz", [(0, 0, z + .0004), (.8, 0, z + .0004), (.8, .6, z + .0004)], .0016, H["g"]["qiz"]); kamera((1.12, -.98, .82), (.52, .30, .02), 33, 9); from bpy_extras.object_utils import world_to_camera_view as wc; bpy.context.view_layer.update()
    for nom, p in dict(O=(0, 0, 0), X=(1, 0, 0), Y=(0, 1, 0), B=(.8, .6, .05), soat=(.36, -.15, .03)).items(): q = wc(s, s.camera, Vector(p)); print("NUQTA", nom, round(q.x * 1600), round((1 - q.y) * 900))
    render("sinfxona")


dict(navigator=navigator, yer_yaqin=lambda: yer(0), yer_uzoq=yer_uzoq, iz=iz, shahar=shahar, stadion=stadion, mars=mars, sinfxona=sinfxona)[sys.argv[1]]()
