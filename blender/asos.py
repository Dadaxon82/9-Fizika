"""Blender sahnalari uchun umumiy yordamchilar: PBR materiallar, burchagi yumaloqlangan jismlar, yorug‘lik va render."""
import bpy, math, os, random
from mathutils import Vector

HERE = os.path.dirname(os.path.abspath(__file__))
ILDIZ = os.path.dirname(HERE)
HDRI = os.environ.get("HDRI", "/tmp/bl")   # @pmndrs/assets (Poly Haven, CC0) dan olingan .exr fayllar


def yangi(sampl=96, w=1600, h=900, qarash="AgX - Medium High Contrast"):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene
    s.render.engine = "CYCLES"; s.cycles.device = "CPU"; s.cycles.samples = sampl; s.cycles.use_denoising = True
    s.cycles.adaptive_threshold = .03; s.cycles.max_bounces = 6; s.cycles.caustics_reflective = s.cycles.caustics_refractive = False
    s.render.resolution_x, s.render.resolution_y = w, h
    s.view_settings.view_transform = "AgX"
    for q in (qarash, "Medium High Contrast", "None"):
        try: s.view_settings.look = q; break
        except TypeError: pass
    s.world = bpy.data.worlds.new("W")
    return s


def osmon(fayl=None, kuch=1.0, burchak=0, fon=None):
    """Atrof-muhit yorug‘ligi (HDRI). fon – kamera ko‘radigan rang (HDRI o‘rniga)."""
    w = bpy.context.scene.world; w.use_nodes = True; n = w.node_tree; n.nodes.clear()
    o = n.nodes.new("ShaderNodeOutputWorld"); b = n.nodes.new("ShaderNodeBackground"); b.inputs[1].default_value = kuch
    e = n.nodes.new("ShaderNodeTexEnvironment"); e.image = bpy.data.images.load(os.path.join(HDRI, fayl + ".exr"))
    c = n.nodes.new("ShaderNodeTexCoord"); m = n.nodes.new("ShaderNodeMapping"); m.inputs["Rotation"].default_value[2] = math.radians(burchak)
    n.links.new(c.outputs["Generated"], m.inputs[0]); n.links.new(m.outputs[0], e.inputs[0]); n.links.new(e.outputs[0], b.inputs[0])
    if fon:
        b2 = n.nodes.new("ShaderNodeBackground"); b2.inputs[0].default_value = (*fon, 1); lp = n.nodes.new("ShaderNodeLightPath"); mx = n.nodes.new("ShaderNodeMixShader")
        n.links.new(lp.outputs["Is Camera Ray"], mx.inputs[0]); n.links.new(b.outputs[0], mx.inputs[1]); n.links.new(b2.outputs[0], mx.inputs[2]); n.links.new(mx.outputs[0], o.inputs[0])
    else: n.links.new(b.outputs[0], o.inputs[0])


def srgb(h):
    h = h.lstrip("#"); f = lambda c: c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4
    return tuple(f(int(h[i:i + 2], 16) / 255) for i in (0, 2, 4))


def mat(nom, rang="#808080", metal=0, gadir=.5, rasm=None, shisha=0, nur=0, qatlam=0, uv=True):
    m = bpy.data.materials.get(nom)
    if m: return m
    m = bpy.data.materials.new(nom); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*srgb(rang), 1); b.inputs["Metallic"].default_value = metal; b.inputs["Roughness"].default_value = gadir
    if shisha: b.inputs["Transmission Weight"].default_value = shisha; b.inputs["IOR"].default_value = 1.45
    if qatlam: b.inputs["Coat Weight"].default_value = qatlam; b.inputs["Coat Roughness"].default_value = .08
    if rasm:
        t = m.node_tree.nodes.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(rasm) if isinstance(rasm, str) else rasm
        m.node_tree.links.new(t.outputs[0], b.inputs["Base Color"])
        if nur: m.node_tree.links.new(t.outputs[0], b.inputs["Emission Color"])
    elif nur: b.inputs["Emission Color"].default_value = (*srgb(rang), 1)
    if nur: b.inputs["Emission Strength"].default_value = nur
    return m


def shovqin(m, olcham=40, rang2=None, ulush=.5, relyef=0, tafsil=6, masofa=.002, choz=None):
    """Materialga shovqinli rang o‘zgarishi va relyef qo‘shadi (yog‘och, qum, o‘t, asfalt kabi)."""
    n = m.node_tree; b = n.nodes["Principled BSDF"]; c = n.nodes.new("ShaderNodeTexCoord"); t = n.nodes.new("ShaderNodeTexNoise")
    t.inputs["Scale"].default_value = olcham; t.inputs["Detail"].default_value = tafsil; mp = n.nodes.new("ShaderNodeMapping")
    if choz: mp.inputs["Scale"].default_value = choz
    n.links.new(c.outputs["Object"], mp.inputs[0]); n.links.new(mp.outputs[0], t.inputs["Vector"])
    if rang2:
        r = n.nodes.new("ShaderNodeValToRGB"); r.color_ramp.elements[0].position = .5 - ulush / 2; r.color_ramp.elements[1].position = .5 + ulush / 2
        r.color_ramp.elements[0].color = b.inputs["Base Color"].default_value; r.color_ramp.elements[1].color = (*srgb(rang2), 1)
        n.links.new(t.outputs["Fac"], r.inputs[0]); n.links.new(r.outputs[0], b.inputs["Base Color"])
    if relyef:
        u = n.nodes.new("ShaderNodeBump"); u.inputs["Strength"].default_value = relyef; u.inputs["Distance"].default_value = masofa
        n.links.new(t.outputs["Fac"], u.inputs["Height"]); n.links.new(u.outputs[0], b.inputs["Normal"])
    return m


def _oxir(nom, m, silliq, ota=None):
    o = bpy.context.object; o.name = nom
    if m: o.data.materials.append(m)
    if silliq:
        for p in o.data.polygons: p.use_smooth = True
    if ota: o.parent = ota
    return o


def quti(nom, x, y, z, a, b, c, m=None, faska=.0, seg=3, ota=None, burch=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(x, y, z), rotation=burch); o = _oxir(nom, m, bool(faska), ota); o.scale = (a, b, c)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if faska:
        f = o.modifiers.new("f", "BEVEL"); f.width = faska; f.segments = seg; f.limit_method = "ANGLE"; f.harden_normals = True
    return o


def silindr(nom, x, y, z, r, h, m=None, oq="z", faska=0, seg=48, ota=None):
    rot = dict(z=(0, 0, 0), x=(0, math.pi / 2, 0), y=(math.pi / 2, 0, 0))[oq]
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=h, vertices=seg, location=(x, y, z), rotation=rot); o = _oxir(nom, m, True, ota)
    f = o.modifiers.new("f", "BEVEL"); f.width = faska or r * .02; f.segments = 2; f.limit_method = "ANGLE"; f.harden_normals = True
    return o


def tekis(nom, x, y, z, a, b, m=None, ota=None, burch=(0, 0, 0)):
    bpy.ops.mesh.primitive_plane_add(size=1, location=(x, y, z), rotation=burch); o = _oxir(nom, m, False, ota); o.scale = (a, b, 1)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True); return o


def naycha(nom, nuqtalar, r, m=None, ota=None, yopiq=False, seg=8):
    c = bpy.data.curves.new(nom, "CURVE"); c.dimensions = "3D"; c.bevel_depth = r; c.bevel_resolution = seg // 2; c.use_fill_caps = True
    s = c.splines.new("POLY"); s.points.add(len(nuqtalar) - 1); s.use_cyclic_u = yopiq
    for p, q in zip(s.points, nuqtalar): p.co = (*q, 1)
    o = bpy.data.objects.new(nom, c); bpy.context.collection.objects.link(o)
    if m: c.materials.append(m)
    if ota: o.parent = ota
    return o


def kamera(joy, nishon, fokus=35, diafragma=None):
    c = bpy.data.cameras.new("K"); o = bpy.data.objects.new("K", c); bpy.context.collection.objects.link(o); o.location = joy
    o.rotation_euler = (Vector(nishon) - Vector(joy)).to_track_quat("-Z", "Y").to_euler(); c.lens = fokus
    if diafragma: c.dof.use_dof = True; c.dof.aperture_fstop = diafragma; c.dof.focus_distance = (Vector(nishon) - Vector(joy)).length
    c.clip_end = 100000; bpy.context.scene.camera = o; return o


def quyosh(kuch=3, balandlik=40, azimut=120, yumshoq=.6, rang="#fff1df"):
    l = bpy.data.lights.new("S", "SUN"); l.energy = kuch; l.angle = math.radians(yumshoq); l.color = srgb(rang); o = bpy.data.objects.new("S", l)
    bpy.context.collection.objects.link(o); o.rotation_euler = (math.radians(90 - balandlik), 0, math.radians(azimut)); return o


def yoruq(x, y, z, nishon, a, b, kuch, rang="#ffffff"):
    l = bpy.data.lights.new("A", "AREA"); l.shape = "RECTANGLE"; l.size = a; l.size_y = b; l.energy = kuch; l.color = srgb(rang); o = bpy.data.objects.new("A", l)
    bpy.context.collection.objects.link(o); o.location = (x, y, z); o.rotation_euler = (Vector(nishon) - Vector((x, y, z))).to_track_quat("-Z", "Y").to_euler(); return o


def render(nom, sifat=88):
    s = bpy.context.scene; s.render.image_settings.file_format = "PNG"; f = f"/tmp/bl/out/{nom}.png"; os.makedirs("/tmp/bl/out", exist_ok=True)
    s.render.filepath = f; bpy.ops.render.render(write_still=True)
    from PIL import Image
    im = Image.open(f).convert("RGB"); d = os.path.join(ILDIZ, "img", "m1-1"); os.makedirs(d, exist_ok=True); im.save(os.path.join(d, nom + ".webp"), quality=sifat, method=6); print("render", nom, im.size)
