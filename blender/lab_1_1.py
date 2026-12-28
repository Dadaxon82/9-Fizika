"""1.1-laboratoriya sahnasi: sinfxona burchagi, gilam, jihozlar.
  python3 blender/lab_1_1.py foto [sampl]   – sinov tasviri
  python3 blender/lab_1_1.py eksport        – yorug‘likni pishiradi, blender/lab-1-1.blend va js/model/lab-1-1.glb ni yozadi"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from jihoz import *
import random


def parket():
    m = mat("parket", "#b88657", gadir=.34, qatlam=.25); n = m.node_tree; b = n.nodes["Principled BSDF"]
    c = n.nodes.new("ShaderNodeTexCoord"); br = n.nodes.new("ShaderNodeTexBrick"); br.offset = .37; br.inputs["Scale"].default_value = 1; br.inputs["Brick Width"].default_value = .9; br.inputs["Row Height"].default_value = .11
    br.inputs["Mortar Size"].default_value = .0012; br.inputs["Color1"].default_value = (*srgb("#bfa283"), 1); br.inputs["Color2"].default_value = (*srgb("#a48465"), 1); br.inputs["Mortar"].default_value = (*srgb("#4a3018"), 1); br.inputs["Bias"].default_value = -.1
    n.links.new(c.outputs["Object"], br.inputs["Vector"]); t = n.nodes.new("ShaderNodeTexNoise"); mp = n.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (2.2, 42, 1); t.inputs["Detail"].default_value = 9; t.inputs["Distortion"].default_value = .7
    n.links.new(c.outputs["Object"], mp.inputs[0]); n.links.new(mp.outputs[0], t.inputs[0]); mx = n.nodes.new("ShaderNodeMix"); mx.data_type = "RGBA"; mx.blend_type = "MULTIPLY"; mx.inputs["Factor"].default_value = .55
    r = n.nodes.new("ShaderNodeValToRGB"); r.color_ramp.elements[0].position = .3; r.color_ramp.elements[0].color = (.5, .46, .42, 1); r.color_ramp.elements[1].position = .62; n.links.new(t.outputs["Fac"], r.inputs[0])
    n.links.new(br.outputs["Color"], mx.inputs[6]); n.links.new(r.outputs[0], mx.inputs[7]); n.links.new(mx.outputs[2], b.inputs["Base Color"])
    bp = n.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = .25; bp.inputs["Distance"].default_value = .001; bp.invert = True; n.links.new(br.outputs["Fac"], bp.inputs["Height"]); n.links.new(bp.outputs[0], b.inputs["Normal"]); return m


def xona():
    """Markaz (1, .6). Shimoliy (y+) va g‘arbiy (x−) devorlar ko‘rinadi, deraza sharq tomonda."""
    dev = shovqin(mat("devor", "#dfe3df", gadir=.85), 90, relyef=.12, masofa=.002); pan = shovqin(mat("panel", "#86a7a3", gadir=.5), 70, relyef=.08, masofa=.002); oq = mat("oq_boyoq", "#f1f1ee", gadir=.4); yog = mat("parta_yogoch", "#c99b62", gadir=.35, qatlam=.2)
    shovqin(yog, 6, "#ab7a45", .5, choz=(1, 14, 1)); tem = mat("parta_temir", "#3c4a55", gadir=.42, metal=.3); dos = mat("doska", "#1f4a3b", gadir=.6); shovqin(dos, 3, "#2a5a49", .7)
    tekis("pol", 1, .6, 0, 7.4, 6.4, parket())
    quti("s_devor_n", 1, 3.85, 1.6, 7.4, .1, 3.2, dev); quti("s_devor_w", -2.75, .6, 1.6, .1, 6.4, 3.2, dev); quti("s_panel_n", 1, 3.79, .55, 7.4, .02, 1.1, pan); quti("s_panel_w", -2.69, .6, .55, .02, 6.4, 1.1, pan)
    quti("s_plintus_n", 1, 3.77, .045, 7.4, .03, .09, oq, .004); quti("s_plintus_w", -2.67, .6, .045, .03, 6.4, .09, oq, .004); quti("s_chiziq_n", 1, 3.775, 1.11, 7.4, .025, .03, oq); quti("s_chiziq_w", -2.675, .6, 1.11, .025, 6.4, .03, oq)
    quti("s_doska", 1.2, 3.77, 1.75, 2.8, .03, 1.1, dos); [quti("s_doska_r", 1.2, 3.765, z, 2.88, .045, .05, yog, .004) for z in (1.18, 2.32)]; [quti("s_doska_r", x, 3.765, 1.75, .05, .045, 1.19, yog, .004) for x in (-.22, 2.62)]; quti("s_tokcha", 1.2, 3.70, 1.17, 2.4, .11, .02, yog, .004)
    # radiator va shkaf
    for i in range(11): quti("s_radiator", -2.60, -.6 + i * .08, .42, .10, .066, .56, oq, .014, 3)
    quti("s_shkaf", 3.75, 3.5, .95, .9, .46, 1.9, yog, .006); quti("s_shkaf_o", 3.75, 3.262, .95, .012, .01, 1.8, tem); [silindr("s_dasta", 3.75 + d, 3.255, .95, .008, .16, tem, seg=16) for d in (-.05, .05)]
    def parta(x, y, bur=0):
        P = bpy.data.objects.new("s_parta", None); bpy.context.collection.objects.link(P); q = dict(ota=P); quti("s_usti", 0, 0, .745, 1.2, .5, .024, yog, .006, **q); quti("s_tokcha2", 0, .05, .60, 1.08, .34, .014, yog, .003, **q)
        for a in (-.52, .52):
            for b in (-.2, .2): quti("s_oyoq", a, b, .37, .032, .032, .73, tem, .005, **q)
            quti("s_yon", a, 0, .06, .032, .46, .03, tem, .005, **q)
        P.location = (x, y, 0); P.rotation_euler[2] = bur
        for sx in (-.3, .3):
            S = bpy.data.objects.new("s_stul", None); bpy.context.collection.objects.link(S); S.parent = P; S.location = (sx, -.42 - random.uniform(0, .1), 0); S.rotation_euler[2] = random.uniform(-.12, .12); q = dict(ota=S); quti("s_orindiq", 0, 0, .44, .38, .37, .018, yog, .008, **q); quti("s_suyanchiq", 0, -.19, .74, .37, .016, .18, yog, .007, burch=(.12, 0, 0), **q)
            for a in (-.16, .16): naycha("s_naycha", [(a, .15, .01), (a, .15, .43)], .010, tem, S); naycha("s_naycha", [(a, -.17, .01), (a, -.17, .43), (a, -.20, .80)], .010, tem, S)
    random.seed(5); parta(-.9, 3.0); parta(.9, 3.0); parta(2.5, 3.0); parta(-1.95, 1.75, math.pi / 2 + .02); parta(-1.95, -.9, math.pi / 2)
    osmon("lobby", .55, 30); yoruq(5.2, -.2, 2.2, (.8, .7, 0), 3.4, 2.2, 230, "#fff3e0"); yoruq(1, .4, 3.4, (1, .4, 0), 3.6, 2.6, 60, "#f3f7ff")


def hammasi():
    yangi(64); g = materiallar(); xona()
    gm = mat("gilam", "#ffffff", gadir=.55, rasm=teks_gilam()); quti("gilam_tana", 1, .6, .0012, 2.6, 1.8, .0024, mat("gilam_yon", "#24313a", gadir=.7), .0008); G = tekis("gilam", 1, .6, .0026, 2.598, 1.798, gm)
    A = aravacha(g); R = ruletka_korpus(g); S = sekundomer(g); O = chizgichlar(g); B1 = bayroq("bosh", g, "yash"); B2 = bayroq("oxir", g, "qiz"); return dict(A=A, R=R, S=S, O=O, B1=B1, B2=B2, g=g, G=G)


if __name__ == "__main__" and sys.argv[1] == "foto":
    H = hammasi(); z = .0027; bpy.context.scene.cycles.samples = int(sys.argv[2]) if len(sys.argv) > 2 else 48; bpy.context.scene.render.resolution_x, bpy.context.scene.render.resolution_y = 960, 540
    for k in "ASO": H[k].location.z = z
    H["A"].location = (.8, .6, z); H["A"].rotation_euler[2] = 1.57; H["R"].location = (.95, .7, z); H["R"].rotation_euler[2] = .64; H["S"].location = (.45, -.12, z); H["B1"].location = (0, 0, z); H["B2"].location = (.8, .6, z)
    naycha("iz", [(0, 0, z + .0003), (.8, 0, z + .0003), (.8, .6, z + .0003)], .0009, H["g"]["qiz"])
    k = kamera((2.35, -1.25, 1.15), (.72, .35, .02), 34); render("sinov1"); bpy.data.objects.remove(k)
    kamera((.36, .22, .24), (.80, .58, .05), 40); render("sinov2")


def yagona(ildiz, nom):
    """Bo‘sh tugun ostidagi detallarni (o‘zgartirgichlarni qo‘llab) bitta to‘rga birlashtiradi."""
    bolalar = [o for o in ildiz.children if o.type in ("MESH", "CURVE")]; bpy.ops.object.select_all(action="DESELECT")
    for o in bolalar: o.select_set(True)
    bpy.context.view_layer.objects.active = bolalar[0]; bpy.ops.object.convert(target="MESH"); bpy.ops.object.join(); o = bpy.context.object; o.name = nom; o.data.name = nom; return o


def pishir(o, fayl, w, h, uv_yangi=True):
    s = bpy.context.scene; bpy.ops.object.select_all(action="DESELECT"); o.select_set(True); bpy.context.view_layer.objects.active = o
    if uv_yangi:
        u = o.data.uv_layers.new(name="pish"); u.active = True; o.data.uv_layers.active = u
        bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT"); bpy.ops.uv.smart_project(angle_limit=1.15, island_margin=.004); bpy.ops.object.mode_set(mode="OBJECT")
    # rang to‘liq o‘lchamda, yorug‘lik esa to‘rt barobar kichik xaritada pishiriladi: tez va shovqinsiz
    import numpy as np
    def bir(im, tur, sampl):
        for sl in o.material_slots:
            n = sl.material.node_tree.nodes; t = n.get("pish") or n.new("ShaderNodeTexImage"); t.name = "pish"; t.image = im
            for x in n: x.select = False
            t.select = True; n.active = t
        s.cycles.samples = sampl; s.render.bake.margin = 6; bpy.ops.object.bake(type="DIFFUSE", pass_filter=tur); a = np.empty(im.size[0] * im.size[1] * 4, np.float32); im.pixels.foreach_get(a); return a.reshape(im.size[1], im.size[0], 4)
    r = bir(bpy.data.images.new(fayl + "_r", w, h, float_buffer=True), {"COLOR"}, 4); k = 2 if uv_yangi else 5
    y = bir(bpy.data.images.new(fayl + "_y", w // k, h // k, float_buffer=True), {"DIRECT", "INDIRECT"}, 96)
    from PIL import Image as I
    ka = [np.asarray(I.fromarray(y[..., c]).resize((w, h), I.BILINEAR if uv_yangi else I.BICUBIC)) for c in range(3)]
    q = np.ones((h, w, 4), np.float32); q[..., :3] = r[..., :3] * np.stack(ka, -1); im = bpy.data.images.new(fayl, w, h, float_buffer=True); im.pixels.foreach_set(q.ravel()); im.update()
    s.render.image_settings.file_format = "PNG"; f = f"/tmp/bl/{fayl}.png"; im.save_render(f, scene=s); print("pishirildi", fayl, flush=True)
    if uv_yangi:
        for u in [x for x in o.data.uv_layers if x.name != "pish"]: o.data.uv_layers.remove(u)
    m = bpy.data.materials.new("st_" + fayl); o.data.materials.clear(); o.data.materials.append(m)


if __name__ == "__main__" and sys.argv[1] == "eksport":
    H = hammasi(); s = bpy.context.scene; bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE, "lab-1-1.blend"), compress=True)
    harakatli = [H[k] for k in ("A", "R", "S", "O", "B1", "B2")]
    def ichi(o): return [o] + [y for x in o.children for y in ichi(x)]
    for r in harakatli:
        for o in ichi(r): o.hide_render = True
    # turg‘un qismlar
    st = [o for o in bpy.data.objects if o.name.startswith("s_") and o.type in ("MESH", "CURVE")]; bpy.ops.object.select_all(action="DESELECT")
    for o in st: o.select_set(True)
    bpy.context.view_layer.objects.active = st[0]; bpy.ops.object.make_single_user(object=True, obdata=True); bpy.ops.object.parent_clear(type="CLEAR_KEEP_TRANSFORM"); bpy.ops.object.convert(target="MESH"); bpy.ops.object.join(); X = bpy.context.object; X.name = "st_xona"
    Q = int(os.environ.get("Q", 1))
    pishir(X, "xona", 2048 // Q, 2048 // Q); P = bpy.data.objects["pol"]; P.name = "st_pol"; pishir(P, "pol", 2048 // Q, 1772 // Q, False); H["G"].name = "st_gilam"; pishir(H["G"], "gilam", 3072 // Q, 2126 // Q, False)
    for r, nom in ((H["R"], "ruletka_t"), (H["S"], "sekundomer_t"), (H["B1"], "bosh_t"), (H["B2"], "oxir_t")):
        E = [c for c in r.children if c.name == "sek_ekran"]
        for e in E: e.parent = None
        yagona(r, nom)
        for e in E: e.parent = r
    A = H["A"]; e = bpy.data.objects["ara_ekran"]; e.parent = None
    for w in [c for c in A.children if c.type == "EMPTY"]: yagona(w, w.name + "_t")
    yagona(A, "aravacha_t"); e.parent = A
    for q in [c for c in H["O"].children if c.type == "EMPTY"]:
        y = [c for c in q.children if c.name.endswith("_yuz")][0]
    for k in ("oq_x_yuz", "oq_y_yuz"): bpy.data.objects[k].data.materials.clear(); bpy.data.objects[k].data.materials.append(bpy.data.materials.new("chizgich_" + k[3]))
    bpy.ops.object.select_all(action="DESELECT")
    for o in [X, P, H["G"], bpy.data.objects["gilam_tana"]] + [y for r in harakatli for y in ichi(r)]: o.hide_render = False; o.select_set(True)
    os.makedirs(os.path.join(ILDIZ, "js", "model"), exist_ok=True)
    bpy.ops.export_scene.gltf(filepath="/tmp/bl/lab-1-1.glb", use_selection=True, export_apply=True, export_image_format="NONE", export_yup=True)
    print("glb", os.path.getsize("/tmp/bl/lab-1-1.glb"))
