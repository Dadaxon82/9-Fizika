"""Bir nechta mavzuda ishlatiladigan tayyor buyumlar (kit obyektlaridan yig‘ilgan)."""
from sahnalar import *
from math import sin, cos, radians

def yukmash(x, y=0, n=0, rang="#1d5fae"):
    "Ochiq kuzovli yuk mashinasi (uzunligi 7), n ta yashik bilan; x – o‘rtasi"
    return dict(tur="guruh", j=[x, y, 0], ob=[quti([6.8, 1.0, .25], 0, 0, .7, rang="#22303f"), quti([1.7, 2.2, 1.9], 2.55, 0, .75, rang=rang), quti([.06, 1.9, .75], 3.41, 0, 1.7, mat="shisha"), quti([1.0, 2.24, .6], 2.75, 0, 1.75, mat="shisha"), quti([.1, 2, .3], 3.44, 0, .85, rang="#dfe5ea"), quti([4.9, 2.2, .16], -.95, 0, .95, mat="yogoch"), *(quti([4.9, .06, .35], -.95, s * 1.09, 1.1, rang=rang) for s in (-1, 1)), *(dict(tur="guruh", j=[a, b, .5], e=0, ob=[sil(.5, .32, 0, 0, 0, yon="y", mat="rezina"), sil(.24, .34, 0, 0, 0, yon="y", mat="metall")]) for a in (2.4, -1.4, -2.6) for b in (-.95, .95)), *(quti([1.1, .95, .9], -2.7 + 1.18 * (i % 4), -.5 + (i // 4 % 2), 1.11, mat="yogoch", rang="#c9995a") for i in range(n))])

def traktor(x, y=0): return dict(tur="guruh", j=[x, y, 0], ob=[quti([1.9, .8, .7], .5, 0, .7, rang="#d7263d"), quti([1.1, 1.1, .5], -.75, 0, .7, rang="#d7263d"), quti([1.05, 1.05, .9], -.75, 0, 1.2, mat="shisha", op=.5), quti([1.25, 1.25, .08], -.75, 0, 2.1, rang="#d7263d"), *(sil(.72, .35, -.8, s, .72, yon="y", mat="rezina") for s in (-.8, .8)), *(sil(.42, .28, 1.05, s, .42, yon="y", mat="rezina") for s in (-.55, .55)), sil(.05, .7, .9, .25, 1.7, mat="metall")])

def tirkama(x, n, rang): return dict(tur="guruh", j=[x, 0, 0], ob=[quti([2.8, 1.7, .15], 0, 0, .75, mat="metall"), *(quti([2.8, .06, .5], 0, s * .84, .9, rang=rang) for s in (-1, 1)), *(quti([.06, 1.7, .5], s * 1.38, 0, .9, rang=rang) for s in (-1, 1)), *(sil(.42, .26, a, b, .42, yon="y", mat="rezina") for a in (-.85, .85) for b in (-.75, .75)), chiz([1.4, 0, .82], [2.2, 0, .82], rang="#22303f", r=.05), *(shar(.33, -1 + .5 * (i % 5), -.5 + .5 * (i // 5 % 3), 1.05 + .3 * (i // 15), mat="mato", rang="#d9a441") for i in range(n))])

def toz(x, y, z=0): return [quti([.5, .5, .9], x, y, z, rang="#ff7a00"), quti([.52, .52, .2], x, y, z + .35, rang="#f4f6f8")]

def konkichi(x, b=0, rang="#d7263d", y=0, **k): return dict(tur="guruh", j=[x, y, 0], ob=[odam(0, 0, .07, b=b, rang=rang, dubulga="#ffffff", **k), *(quti([.3, .02, .06], 0, s, 0, mat="metall") for s in (-.09, .09))])

def kosmonavt(x, y=0, z=0, b=0, e=0): return dict(tur="guruh", j=[x, y, z], e=e, b=b, ob=[odam(0, 0, -.9, rang="#f4f6f8", dubulga="#ffffff", qol="old"), quti([.28, .5, .7], -.25, 0, -.1, rang="#dfe5ea")])

def layner(x, z, e, y=0, k=1):
    "Yo‘lovchi samolyotining soddalashtirilgan modeli (uzunligi 16)"
    return dict(tur="guruh", j=[x, y, z], e=e, s=k, ob=[sil(1, 11, 0, 0, 0, yon="x", rang="#f4f6f8"), shar(1, 5.5, 0, 0, rang="#f4f6f8"), dict(tur="guruh", j=[-7.4, 0, .25], e=-90, ob=[dict(tur="sil", r=.98, r2=.25, h=4, j=[0, 0, 0], rang="#f4f6f8")]) , quti([10.6, 2.02, .14], .2, 0, .15, rang="#1d5fae"), quti([.8, 1.4, .35], 6.0, 0, .3, mat="shisha"), *yulduz(*([dict(tur="guruh", j=[.6, s * .7, -.35], b=s * 118, ob=[quti([7.4, 1.7, .14], 3.7, 0, 0, rang="#dfe5ea")]), sil(.42, 1.5, 1.0, s * 3.0, -.85, yon="x", rang="#4b5560"), dict(tur="guruh", j=[-8, 0, .5], b=s * 118, ob=[quti([2.8, .9, .1], 1.4, 0, 0, rang="#dfe5ea")])] for s in (-1, 1))), dict(tur="guruh", j=[-8.1, 0, .6], e=0, ob=[quti([1.6, .14, 2.8], 0, 0, 0, rang="#d7263d")])])

def ot(x):
    "Ot (sodda model), oldi +X"
    o = "#6b4427"; return dict(tur="guruh", j=[x, 0, 0], ob=[sil(.34, 1.3, 0, 0, 1.15, yon="x", rang=o), shar(.34, .65, 0, 1.15, rang=o), shar(.34, -.65, 0, 1.17, rang=o), chiz([.75, 0, 1.3], [1.15, 0, 1.85], rang=o, r=.17), chiz([1.12, 0, 1.85], [1.5, 0, 1.66], rang=o, r=.12), quti([.06, .05, .16], 1.05, 0, 1.96, rang=o), chiz([.7, 0, 1.55], [1.02, 0, 2.02], rang="#2b1a10", r=.06), chiz([-.95, 0, 1.3], [-1.12, 0, .75], rang="#2b1a10", r=.06), *(chiz([a, b, 1.0], [f"{a}+.22*sin(p*22+{f})", b, .06], rang=o, r=.085) for a, b, f in ((.6, .17, 0), (.6, -.17, 3.14), (-.6, .17, 3.14), (-.6, -.17, 0))), sil(.4, .12, .45, 0, 1.15, yon="x", rang="#22303f")])

def brevno(x, y, z, L=5): return [sil(.26, L, x, y, z, yon="x", mat="yogoch", rang="#9a6b3f"), sil(.22, L + .02, x, y, z, yon="x", rang="#e3bf8a")]

def vagon(x, rang="#1d5fae", y=0, L=10.5, yuk=1):
    "Yuk vagoni; x – o‘rtasi, relsdan 0.18 balandda turadi"
    return dict(tur="guruh", j=[x, y, .18], ob=[quti([L, 2.8, .4], 0, 0, .9, rang="#22303f"), *([quti([L - .2, 2.7, 1.9], 0, 0, 1.3, rang=rang)] if yuk else []), *(sil(.45, 2.2, d, 0, .45, yon="y", mat="metall") for d in (-L * .36, -L * .26, L * .26, L * .36)), *(quti([.5, .3, .3], s * (L / 2 + .2), 0, .95, mat="metall") for s in (-1, 1))])
def devor(x, y=0, h=2.4, w=3.4, n=6):
    "Sinov uchun beton to‘siq"
    return [quti([1.2, w, h], x, y, 0, mat="beton"), *(quti([.03, w / n * .5, h], x - .61, y - w / 2 + (i + .25) * w / n, 0, rang="#ffb400") for i in range(n))]
def raketa_k(z, r=1.5, H=14, op=1, olov=1, x=0, y=0, rang="#d7263d"):
    "Oddiy raketa; olov – alanga kattaligi (0 bo‘lsa yo‘q)"
    k = r / 1.5; q = [sil(r, H, 0, 0, 2 * k + H / 2, rang="#f4f6f8"), sil(r * 1.013, 1.2 * k, 0, 0, H * .8, rang=rang), dict(tur="sil", r=r, r2=.05, h=3.6 * k, j=[0, 0, 3.8 * k + H], rang=rang), *(dict(tur="guruh", j=[0, 0, 0], b=b, ob=[quti([1.6 * k, .16 * k, 3 * k], 1.9 * k, 0, 1.6 * k, rang="#1d5fae")]) for b in (0, 90, 180, 270)), dict(tur="sil", r=.6 * r, r2=.87 * r, h=1.4 * k, j=[0, 0, 1.4 * k], rang="#4b5560")]
    if olov: q += [dict(tur="sil", r=1.1 * k, r2=.1, h=6 * k * olov, j=[0, 0, .6 * k - 3 * k * olov], w=180, mat="nur", rang="#ffb347", op=.9), dict(tur="sil", r=.6 * k, r2=.1, h=4 * k * olov, j=[0, 0, .6 * k - 2 * k * olov], w=180, mat="nur", rang="#fff3c4")]
    return dict(tur="guruh", j=[x, y, z], ob=q)
def asteroid(x, y=0, z=0, R=2.4):
    "Toshlardan yig‘ilgan notekis asteroid"
    q = [dict(tur="shar", r=R * .9, j=[0, 0, 0], mat="beton", rang="#857b6e"), dict(tur="shar", r=R * .72, j=[R * .5, R * .1, R * .1], mat="beton", rang="#857b6e")]
    for i in range(46):
        t = 1 - 2 * (i + .5) / 46; f = i * 2.39996; c = (1 - t * t) ** .5; k = .95 + .08 * sin(i * 5.1); r = R * (.13 + .09 * abs(sin(i * 2.7)))
        q.append(dict(tur="guruh", j=[round(R * k * c * cos(f) * 1.12 + R * .15, 2), round(R * k * c * sin(f) * .9, 2), round(R * k * t * .88, 2)], e=i * 37 % 90, b=i * 53 % 180, ob=[quti([round(2 * r, 2), round(1.7 * r, 2), round(1.4 * r, 2)], 0, 0, round(-.7 * r, 2), mat="beton", rang=("#8d8478", "#776d61", "#9a9184")[i % 3]) if i % 2 else shar(round(r * 1.1, 2), 0, 0, 0, mat="beton", rang=("#8d8478", "#776d61", "#9a9184")[i % 3])]))
    return dict(tur="guruh", j=[x, y, z], ob=q)
def oqim(x, y, z, L, tush=0, s=160, r=.03, yon="x", rang="#8fd0f5", kor=None, tez=1.6, yoyil=.12, mat="suv"):
    "Zarralardan iborat oqim: (x,y,z) dan L masofaga (manfiy – teskari), tush – pasayish; yon=x yoki z"
    m = f"mod(a1+t*{tez},1)"; b, c = f"(a2-.5)*{yoyil}*(.25+{m})*2", f"(a3-.5)*{yoyil}*(.25+{m})*2"
    f = [f"{x}+({L})*{m}", f"{y}+{b}", f"{z}+{c}-{tush}*{m}^2"] if yon == "x" else [f"{x}+{b}", f"{y}+{c}", f"{z}+({L})*{m}"]
    return dict(tur="zarra", s=s, r=r, u=3, f=f, mat=mat, rang=rang, **({"kor": kor} if kor else {}))
def butilka(suv=.5, r=.045, L=.24):
    "Suv raketasi: og‘zi pastda, z=0 – og‘iz; suv – suv ulushi (0…1, ifoda ham bo‘ladi)"
    return [sil(r * .35, .03, 0, 0, .015, rang="#1d5fae"), dict(tur="sil", r=r * .35, r2=2.8, h=.05, j=[0, 0, .055], mat="shisha", op=.5), sil(r, L, 0, 0, .08 + L / 2, mat="shisha", op=.4, rang="#cfe8f5"), dict(tur="sil", r=r * .92, h=f"max(.001,({suv})*{L})", j=[0, 0, f".08+({suv})*{L / 2}"], mat="suv", rang="#4fa3e0"), dict(tur="sil", r=r, r2=.05, h=.1, j=[0, 0, .13 + L], rang="#d7263d"), *(dict(tur="guruh", j=[0, 0, 0], b=b, ob=[quti([.06, .006, .1], r + .028, 0, .03, rang="#ffb400")]) for b in (0, 120, 240))]
def uycha(x, y, b=0, rang="#e9dcc3", tom="#b03a2e", ch=1):
    "Kichik bir qavatli uy; ch – derazada chiroq"
    return dict(tur="guruh", j=[x, y, 0], b=b, ob=[quti([4, 3.4, 2.4], 0, 0, 0, rang=rang), *(dict(tur="guruh", j=[0, s * 1.02, 2.95], w=s * -32, ob=[quti([4.5, 2.5, .14], 0, 0, 0, rang=tom)]) for s in (-1, 1)), quti([3.9, 1.6, .5], 0, 0, 2.4, rang=rang), *(quti([.8, .06, .8], a, -1.71, .9, mat="nur" if ch else "shisha", rang="#ffe39a" if ch else "#9ec5dd") for a in (-1.2, 1.2)), quti([.7, .06, 1.6], 0, -1.71, 0, rang="#6b4427")])
def nov(R=.4, T0=2.75, en=.07, r=.008, n=26, rang="#d7263d", ust=1, x0=0):
    "Sikloida shaklidagi nov (vodiy): z = R(1-cosθ), x = R(θ+sinθ); harakati aniq hisoblanadi"
    from math import cos as c, sin as s
    N = [((R * (t + s(t))) + x0, R * (1 - c(t)), t) for t in (T0 * (2 * i / n - 1) for i in range(n + 1))]
    q = [chiz(*[[round(x, 3), y, round(z, 3)] for x, z, _ in N], rang=rang, r=r) for y in (-en, en)]
    q += [chiz([round(x, 3), -en, round(z, 3)], [round(x, 3), en, round(z, 3)], rang="#4b5560", r=r * .7) for x, z, _ in N[::2]]
    if ust: q += [chiz([round(x, 3), y, round(z, 3)], [round(x, 3), y * 1.6, 0], rang="#8fa3b5", r=r * .8) for x, z, _ in N[::4] if z > R * .12 for y in (-en, en)]
    return q
def nov_q(H, R, t="t", g=9.8):
    "Novda H balandlikdan qo‘yib yuborilgan jism: (x, z, e burchak) ifodalari"
    q = f"(sqrt(({H})/{2 * R})*cos({(g / (4 * R)) ** .5:.5f}*({t})))"
    return f"-{R}*(2*asin({q})+sin(2*asin({q})))", f"{2 * R}*{q}^2", f"-57.2958*asin({q})"
def vagoncha(j, e, s=1, rang="#1d5fae", odamlar=1):
    "Attraksion vagonchasi"
    return dict(tur="guruh", j=list(j), e=e, s=s, ob=[quti([1.9, 1, .12], 0, 0, .22, mat="metall"), quti([1.9, 1.1, .4], 0, 0, .34, rang=rang), dict(tur="sil", r=.52, r2=.4, h=.5, j=[1.15, 0, .5], yon="x", rang=rang), *(sil(.13, .1, a, b, .12, yon="y", mat="metall") for a in (-.65, .65) for b in (-.42, .42)), *([odam(a, 0, .1, otir=1, h=1.5, rang=r, qol="tepa") for a, r in ((-.5, "#ff7a00"), (.35, "#1d8f4f"))] if odamlar else [])])
def shtativ(x, h=.9, qol=.3, y=.12, z=0):
    "Laboratoriya shtativi: asos, tik va yotiq sterjen; ilgak (x+qol, 0, h) da"
    return [quti([.26, .2, .025], x, y, z, rang="#22303f"), sil(.009, h + .05, x, y, z + (h + .05) / 2, mat="metall"), sil(.007, qol + .05, x + qol / 2, y, z + h, yon="x", mat="metall"), sil(.006, y + .02, x + qol, y / 2, z + h, yon="y", mat="metall")]
def mayat(x, z, L, q, r=.02, rang="#c98a3a", y=0, mat="mis", ipr=.0022):
    "Mayatnik: osish nuqtasi (x,z), ip L, q – burchak ifodasi (radian)"
    a, c = f"{x}+({L})*sin({q})", f"{z}-({L})*cos({q})"
    return [chiz([x, y, z], [a, y, c], rang="#22303f", r=ipr), shar(r, a, y, c, rang=rang, mat=mat)]
def darvoza(x, z, k=1, y=0):
    "Fotodarvoza: jism oraliqdan o‘tadi"
    return dict(tur="guruh", j=[x, y, z], s=k, ob=[quti([.03, .02, .09], 0, .05, -.045, rang="#22303f"), quti([.03, .02, .09], 0, -.05, -.045, rang="#22303f"), quti([.03, .12, .02], 0, 0, -.065, rang="#22303f"), chiz([0, -.045, 0], [0, .045, 0], rang="#ff2d2d", r=.0016)])
