"""1.1-laboratoriya jihozlari: robot-aravacha, ruletka, chizg‘ichlar burchagi, sekundomer, belgilar, gilam va xona.
O‘lchamlar metrda (1 birlik = 1 m). Aravacha: 170×130 mm, g‘ildirak diametri 65 mm – ikki motorli maktab robototexnika
to‘plamlarining odatdagi o‘lchamlariga yaqin (aniq bir mahsulot nusxasi emas). Ruletka tasmasi 19 mm, korpusi 70 mm."""
import bpy, math, os
from asos import *
from PIL import Image, ImageDraw, ImageFont

T = "/tmp/bl/tex"; os.makedirs(T, exist_ok=True)
SHR = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
sh = lambda k: ImageFont.truetype(SHR, k)


def teks_gilam(w=2.6, h=1.8, p=1000):
    """Vinil gilam: 10 sm katak, 50 sm qalin chiziq. Raqam yo‘q – sanoq boshini o‘quvchi tanlaydi."""
    im = Image.new("RGB", (int(w * p), int(h * p)), "#e9ebe6"); d = ImageDraw.Draw(im); m = int(.1 * p)
    for i in range(1, int(w * 10)):
        x = i * m; d.line([(x, m), (x, h * p - m)], fill="#aeb9bd", width=3)
    for i in range(1, int(h * 10)): y = i * m; d.line([(m, y), (w * p - m, y)], fill="#aeb9bd", width=3)
    for i in range(3, int(w * 10), 5): d.line([(i * m, m), (i * m, h * p - m)], fill="#6d7f88", width=6)
    for i in range(5, int(h * 10), 5): d.line([(m, i * m), (w * p - m, i * m)], fill="#6d7f88", width=6)
    d.rectangle([m // 2, m // 2, w * p - m // 2, h * p - m // 2], outline="#27465a", width=16); f = f"{T}/gilam.png"; im.save(f); return f


def teks_chizgich(L=1.0, en=.03, p=4000, past=False):
    """Metrlik chizg‘ich: 2 mm bo‘lim, 10 sm da raqam. past=True – shkala pastki qirrada."""
    im = Image.new("RGB", (int(L * p), int(en * p)), "#e3bd82"); d = ImageDraw.Draw(im); import random; random.seed(3)
    for _ in range(260): y = random.uniform(0, en * p); a = random.uniform(0, L * p); d.line([(a, y), (a + random.uniform(300, 1800), y + random.uniform(-2, 2))], fill=random.choice(["#d9b074", "#eac892", "#d3a96b"]), width=random.choice([1, 2, 3]))
    for mm in range(0, int(L * 1000) + 1, 2):
        x = mm * p / 1000; u = .011 if mm % 100 == 0 else .008 if mm % 50 == 0 else .006 if mm % 10 == 0 else .0035
        d.line([(x, en * p), (x, (en - u) * p)] if past else [(x, 0), (x, u * p)], fill="#23190d", width=5 if mm % 10 == 0 else 3)
    for k in range(1, 10): s = f"{k / 10:.1f}".replace(".", ","); d.text((k * p / 10, (en - .0115) * p if past else .0115 * p), s, font=sh(50), fill="#23190d", anchor="mb" if past else "mt")
    f = f"{T}/chizgich{int(past)}.png"; im.save(f); return f


def materiallar():
    g = {}
    g["qora"] = mat("qora_plastik", "#17191c", gadir=.38); g["rez"] = mat("rezina", "#141414", gadir=.86); shovqin(g["rez"], 220, relyef=.15, masofa=.0004)
    g["kok"] = mat("kok_plastik", "#0f5fd0", gadir=.28, qatlam=.35); g["sariq"] = mat("sariq_plastik", "#f2b705", gadir=.33, qatlam=.25); g["oq"] = mat("oq_plastik", "#eef0f0", gadir=.35)
    g["pol"] = mat("polat", "#c9ced3", metal=1, gadir=.24); g["jez"] = mat("jez", "#c79a3c", metal=1, gadir=.26); g["tq"] = mat("tq_sariq", "#f0a400", gadir=.45)
    g["yash"] = mat("yashil_plastik", "#11964f", gadir=.35, qatlam=.2); g["qiz"] = mat("qizil_plastik", "#d2231f", gadir=.35, qatlam=.2); g["plata"] = mat("plata", "#0b5a3c", gadir=.4)
    g["ekran"] = mat("ekran", "#071219", gadir=.12); g["shisha"] = mat("datchik_shisha", "#22262b", metal=.6, gadir=.15)
    return g


def aravacha(g, ekran=None):
    """Old tomoni +X. Boshlang‘ich nuqta – marker uchi (0,0,0)."""
    A = bpy.data.objects.new("aravacha", None); bpy.context.collection.objects.link(A); K = dict(ota=A)
    quti("ara_shassi", 0, 0, .040, .172, .098, .006, g["qora"], .003, **K); quti("ara_ust", -.004, 0, .070, .150, .094, .004, g["qora"], .002, **K)
    for x in (-.065, .06):
        for y in (-.038, .038): silindr("ara_ustun", x, y, .055, .003, .028, g["jez"], seg=6, **K); silindr("ara_vint", x, y, .0735, .0032, .003, g["pol"], seg=24, **K)
    # korpus: old va orqa bo‘laklar, batareya, plata
    quti("ara_korpus", -.048, 0, .0855, .058, .076, .027, g["kok"], .007, 4, **K); quti("ara_korpus2", .058, 0, .083, .040, .080, .022, g["kok"], .007, 4, **K)
    quti("ara_plata", .012, 0, .0745, .050, .066, .0022, g["plata"], .0004, **K)
    for i in range(5): quti("ara_mikro", .0 + .007 * i, -.021 + .01 * (i % 3), .0772, .005, .006, .003, g["qora"], .0003, **K)
    # ekran (qiya)
    quti("ara_ekran_rama", -.048, 0, .115, .046, .074, .010, g["qora"], .003, burch=(0, -.42, 0), **K)
    bpy.ops.mesh.primitive_plane_add(size=1, location=(-.05016, 0, .11984), rotation=(0, -.42, 0)); e = bpy.context.object; e.name = "ara_ekran"; e.scale = (.036, .064, 1); e.parent = A
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True); e.data.materials.append(ekran or g["ekran"])
    uv = e.data.uv_layers.active.data  # yozuv orqadan qaraganda to‘g‘ri o‘qiladi: chapdan o‘ngga −Y yo‘nalishda
    for li, loop in enumerate(e.data.loops):
        c = e.data.vertices[loop.vertex_index].co; uv[li].uv = (.5 - c.y / .064, .5 + c.x / .036)
    quti("ara_ekran_oyoq", -.052, 0, .102, .010, .030, .016, g["qora"], .002, **K)
    # masofa datchigi va faralar
    for y in (-.014, .014): silindr("ara_datchik", .083, y, .083, .0085, .012, g["pol"], "x", .0006, **K); silindr("ara_datchik_ich", .0895, y, .083, .0066, .0012, g["qora"], "x", **K)
    for y in (-.032, .032): silindr("ara_fara", .0785, y, .080, .0045, .003, g["oq"], "x", **K)
    # marker: uchi gilamga tegadi
    silindr("ara_marker", 0, 0, .055, .0062, .082, g["qiz"], seg=32, **K); bpy.ops.mesh.primitive_cone_add(radius1=.0010, radius2=.0055, depth=.014, vertices=24, location=(0, 0, .007)); _ = bpy.context.object; _.name = "ara_marker_uchi"; _.parent = A; _.data.materials.append(g["qora"]); silindr("ara_marker_qopqoq", 0, 0, .099, .0068, .010, g["qora"], seg=32, **K)
    # simlar va batareya
    for y, r, x0 in ((-.026, "qiz", .036), (-.020, "qora", .034), (.022, "tq", .036), (.027, "oq", .034)): naycha("ara_sim", [(x0 + (-.075) * i / 14, y + .006 * math.sin(i / 14 * math.pi), .078 + .016 * math.sin(i / 14 * math.pi)) for i in range(15)], .0011, g[r], A)
    quti("ara_batareya", .0, 0, .051, .070, .044, .016, g["qora"], .003, **K); quti("ara_yorliq", .0, -.0222, .051, .050, .0004, .010, g["sariq"], **K)
    # to‘rt g‘ildirak: protektor, disk, kegaylar
    for sx, n1 in ((.056, "old"), (-.056, "orqa")):
        for sy, n2 in ((.0605, "chap"), (-.0605, "ong")):
            W = bpy.data.objects.new(f"gildirak_{n1}_{n2}", None); bpy.context.collection.objects.link(W); W.location = (sx, sy, .0325); W.parent = A; q = dict(ota=W); b = 1 if sy > 0 else -1
            bpy.ops.mesh.primitive_torus_add(major_radius=.0245, minor_radius=.0078, major_segments=56, minor_segments=14, rotation=(math.pi / 2, 0, 0)); t = bpy.context.object; t.name = "shina"; t.scale = (1, 1.55, 1); t.parent = W; t.data.materials.append(g["rez"]); [setattr(p, "use_smooth", True) for p in t.data.polygons]
            for i in range(28):
                a = i * math.tau / 28; quti("tish", .0318 * math.cos(a), 0, .0318 * math.sin(a), .0022, .021, .0032, g["rez"], burch=(0, -a, 0), **q)
            silindr("shina_ich", 0, 0, 0, .0225, .0125, g["rez"], "y", .001, **q); silindr("disk", 0, 0, 0, .0185, .015, g["sariq"], "y", .001, **q); silindr("gupchak", 0, b * .0085, 0, .006, .004, g["oq"], "y", .0006, **q); silindr("oq_vint", 0, b * .0108, 0, .0024, .0015, g["pol"], "y", **q)
            for i in range(5):
                a = i * math.tau / 5; silindr("teshik", .0118 * math.cos(a), b * .0072, .0118 * math.sin(a), .0034, .0016, g["qora"], "y", seg=20, **q)
            quti("motor", sx, sy - b * .031, .0325, .030, .030, .019, g["sariq"], .003, **K)
    return A


def ruletka_korpus(g):
    """Tasma og‘zi −X tomonda, (0,0,0) da: korpus tasmaning davomida turadi."""
    R = bpy.data.objects.new("ruletka", None); bpy.context.collection.objects.link(R); K = dict(ota=R)
    quti("rul_korpus", .037, 0, .032, .070, .036, .060, g["sariq"], .013, 6, **K); quti("rul_belbog", .037, 0, .032, .074, .022, .064, g["qora"], .014, 6, **K)
    for b in (1, -1): silindr("rul_yorliq", .037, b * .0182, .033, .021, .0016, g["qora"], "y", **K); silindr("rul_yorliq2", .037, b * .0186, .033, .017, .0016, g["pol"], "y", **K)
    quti("rul_ogiz", .0015, 0, .0075, .006, .026, .011, g["qora"], .002, **K); quti("rul_tugma", .010, 0, .060, .020, .014, .008, g["qiz"], .003, **K); return R


def belgi(nom, g, m):
    B = bpy.data.objects.new(nom, None); bpy.context.collection.objects.link(B)
    silindr(nom + "_asos", 0, 0, .0009, .0125, .0018, g[m], faska=.0006, ota=B); silindr(nom + "_halqa", 0, 0, .0019, .0085, .0008, g["oq"], ota=B); silindr(nom + "_nuqta", 0, 0, .0023, .0016, .0012, g["qora"], ota=B); return B


def bayroq(nom, g, m):
    B = bpy.data.objects.new(nom, None); bpy.context.collection.objects.link(B); silindr(nom + "_tag", 0, .045, .004, .014, .008, g["qora"], faska=.002, ota=B); silindr(nom + "_dasta", 0, .045, .075, .0018, .140, g["pol"], seg=16, ota=B)
    quti(nom + "_mato", .025, .045, .128, .046, .0012, .030, g[m], .0005, ota=B); return B


def sekundomer(g, ekran=None):
    S = bpy.data.objects.new("sekundomer", None); bpy.context.collection.objects.link(S); K = dict(ota=S)
    o = silindr("sek_korpus", 0, 0, .010, .034, .020, g["qora"], faska=.005, **K); silindr("sek_halqa", 0, 0, .0203, .029, .0012, g["sariq"], **K); silindr("sek_yuz", 0, 0, .0210, .0265, .0008, g["qora"], **K)
    for a in (-.6, 0, .6): silindr("sek_tugma", .037 * math.sin(a), .037 * math.cos(a), .010, .0045, .008, g["qiz"] if a == 0 else g["sariq"], **K)
    e = tekis("sek_ekran", 0, 0, .02155, .042, .020, ekran or g["ekran"], ota=S); return S


def chizgichlar(g):
    """Bir uchi umumiy ikkita metrlik chizg‘ich – ko‘chma koordinata o‘qlari. Shkala qirrasi o‘q chizig‘ida yotadi."""
    O = bpy.data.objects.new("oqlar", None); bpy.context.collection.objects.link(O); yo = {b: mat(f"chizgich{int(b)}", "#e3bd82", gadir=.42, rasm=teks_chizgich(past=b), qatlam=.15) for b in (False, True)}; yon = mat("chizgich_yon", "#c99a58", gadir=.5)
    for nom, burch in (("oq_x", 0), ("oq_y", math.pi / 2)):
        E = bpy.data.objects.new(nom, None); bpy.context.collection.objects.link(E); E.parent = O; b = -1 if nom == "oq_x" else 1
        quti(nom + "_tana", .5, b * .015, .0022, 1.0, .030, .0042, yon, .0006, ota=E); p = tekis(nom + "_yuz", .5, b * .015, .00445, .999, .0292, yo[b == 1], ota=E)
        uv = p.data.uv_layers.active.data
        for li, l in enumerate(p.data.loops): c = p.data.vertices[l.vertex_index].co; uv[li].uv = (.5 + c.x, .5 + c.y / .0292)
        E.rotation_euler[2] = burch
    silindr("oq_markaz", 0, 0, .006, .009, .006, g["jez"], faska=.001, ota=O); return O


def ochiq(nomlar):
    return [o for o in bpy.data.objects if any(o.name.startswith(n) for n in nomlar)]
