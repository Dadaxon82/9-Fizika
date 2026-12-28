"""Sahna tavsiflarini qisqa yozish uchun yordamchilar. Joy [x, y, z]: x – o‘ngga, y – uzoqqa, z – yuqoriga, metrda. Ifodalar src/kit/hisob.ts da hisoblanadi."""
def J(x=0, y=0, z=0): return [x, y, z]
def mod(m, x=0, y=0, z=0, **k): return dict(tur="model", m=m, j=[x, y, z], **k)
def odam(x=0, y=0, z=0, b=0, **k): return dict(tur="odam", j=[x, y, z], b=b, **k)
def yoz(x, y, z, m, n=0, **k): return dict(tur="yoz", j=[x, y, z], m=m, n=n, **k)
def ok(a, v, m="", n=0, **k): return dict(tur="strelka", a=list(a), v=list(v), m=m, n=n, **k)
def quti(o, x=0, y=0, z=0, **k): return dict(tur="quti", o=list(o), j=[x, y, z], **k)
def shar(r, x=0, y=0, z=0, **k): return dict(tur="shar", r=r, j=[x, y, z], **k)
def sil(r, h, x=0, y=0, z=0, **k): return dict(tur="sil", r=r, h=h, j=[x, y, z], **k)
def chiz(*q, **k): return dict(tur="chiz", q=[list(p) for p in q], **k)
def ip(a, b, **k): return dict(tur="ip", a=list(a), b=list(b), **k)
def pruj(a, b, **k): return dict(tur="prujina", a=list(a), b=list(b), **k)
def ekran(x, y, z, m, nom="", en=.2, **k): return dict(tur="ekran", j=[x, y, z], m=m, nom=nom, en=en, **k)
def shkala(L, x=0, y=0, z=0, a=0, b2=1, qad=.1, **k): return dict(tur="chizgich", L=L, j=[x, y, z], a=a, b2=b2, qad=qad, **k)
def S(joy, kam, nish, ob, sek=6, T=None, par=None, **k):
    s = dict(joy=joy, sek=sek, par=par or {}, ob=[x for x in ob if x], kam=[list(kam), list(nish)], **k)
    if T is not None: s["T"] = T
    return s
VAQT = "VAQT¦ВРЕМЯ¦TIME"; TEZ = "TEZLIK¦СКОРОСТЬ¦SPEED"


def ustun(x, m, n=0, y=5.2, h=2.2):
    """Yo‘l chetidagi belgi ustuni."""
    return [sil(.05, h, x, y, h / 2, mat="metall", n=n), quti([.9, .06, .5], x, y, h - .4, rang="#1d5fae", n=n), yoz(x, y, h + .5, m, n) if m else None]


BOYI = dict(sedan=(1.45, .33), bus=(2.9, .48), yuk=(2.9, .4), moto=(1.3, .3), velo=(1.5, .33), loko=(4.2, .5), metro=(3.9, .4), tez=(3.9, .4), dron=(.5, 1))
def yurish(m, x="v0*t+a*t^2/2", v="v0+a*t", T="t", yor=(), joy="yol", ul=17, sek=7, y=-2, ob=(), vk=.35, tez=True, par=None, b=0, spid="", **k):
    """Yo‘lda yurayotgan jism: kamera u bilan birga siljiydi. yor – [(x, matn, n)] belgi ustunlari; tezlik strelkasi va raqamli spidometr holatdan hisoblanadi."""
    H, r = BOYI[m]; tz = 0.18 if joy == "temir" else 0; q = [mod(m, "X", y if joy != "temir" else 0, tz, b=b, g=f"X/{r}") if m not in ("metro", "tez") else dict(tur="poyezd", j=["X+6", 0, tz], tez=int(m == "tez"), vag=3), ok(["X", y if joy != "temir" else 0, H + .45], [f"({v})*{vk}", 0, 0], "v" if tez is True else (tez or ""), 0) if vk else None]
    if spid: q.append(yoz("X", y if joy != "temir" else 0, H + 1.3, spid, 0))
    for a, mt, n in yor: q += ustun(a, mt, n, y=5.2 if joy != "temir" else 4.5)
    if m in ("moto", "velo"): q.append(odam("X-.1" if m == "velo" else "X-.15", y, .28 if m == "velo" else .1, otir=1, dubulga="#d33", h=1.7))
    return S(joy, [ul * .42, -ul * .92, ul * .36], [ul * .12, 0, .8], q + list(ob), sek, T, par, defs=None, kuzat=["X", 0, .8], hamroh=1, X=x, **k)


def tayyor(s):
    """X yordamchisini def ro‘yxatiga o‘tkazadi."""
    if not s: return s
    s = dict(s); x = s.pop("X", None); s.pop("defs", None); d = list(s.pop("d", [])); 
    if x is not None: d.append(["X", x])
    if d: s["def"] = d
    return s


def stol(nish, ul, ob, **k): return S("stol", [nish[0], nish[1] - ul * .9, nish[2] + ul * .42], nish, ob, **k)
def xona(nish, ul, ob, **k): return S("xona", [nish[0] + ul * .08, nish[1] - ul * .95, nish[2] + ul * .22], nish, ob, **k)
def dala(nish, ul, ob, joy="dala", **k): return S(joy, [nish[0] + ul * .15, nish[1] - ul * .92, nish[2] + ul * .3], nish, ob, **k)


def doska(ch, xm, ym, dx, dy, ox="t, s", oy="v, m/s", W=5, H=2.7, x=0, y=0, z=1, y0=0, n=0, nuqta=None, soha=None):
    """Devordagi grafik doskasi. ch – [(nuqtalar, rang, yorliq, n)]; y0 – pastki chegara (manfiy bo‘lishi mumkin); nuqta – yuruvchi nuqtaning (x, y) ifodasi."""
    X = lambda v: f"{x - W / 2 + .35}+({v})*{(W - .7) / xm:.6f}" if isinstance(v, str) else round(x - W / 2 + .35 + v * (W - .7) / xm, 4); Z = lambda v: f"{z + .3}+({v}-({y0}))*{(H - .6) / (ym - y0):.6f}" if isinstance(v, str) else round(z + .3 + (v - y0) * (H - .6) / (ym - y0), 4); Y = y - .06
    q = [quti([W + .5, .07, H + .3], x, y, z - .15, rang="#f7f9fb"), quti([W + .62, .05, H + .42], x, y + .03, z - .21, mat="yogoch")]
    k = 0
    while k <= xm + 1e-9: q += [chiz([X(k), Y, Z(y0)], [X(k), Y, Z(ym)], rang="#c3ccd6", r=.006), yoz(X(k), Y, z + .02, f"{k:g}".replace(".", ","), 0, cls="oq", ust=1)]; k += dx
    k = y0
    while k <= ym + 1e-9: q += [chiz([X(0), Y, Z(k)], [X(xm), Y, Z(k)], rang="#c3ccd6", r=.006), yoz(x - W / 2 + .12, Y, Z(k), f"{k:g}".replace(".", ",").replace("-", "−"), 0, cls="oq", ust=1)]; k += dy
    q += [ok([X(0), Y, Z(0)], [W - .5, 0, 0], ox, 0, rang="#22303f", r=.014), ok([X(0), Y, Z(y0)], [0, 0, H - .35], oy, 0, rang="#22303f", r=.014)]
    for sq, rg, yo, m in soha or []:
        q.append(dict(tur='prizma', q=[[X(a), Z(b)] for a, b in sq], d=.01, j=[0, Y - .01, 0], mat='nur', rang=rg, op=.4, n=m))
        if yo: q.append(yoz(round(sum(X(a) for a, _ in sq) / len(sq), 3), Y, round(sum(Z(b) for _, b in sq) / len(sq), 3), yo, m))
    for nq, rg, yo, m in ch:
        q.append(chiz(*([X(a), Y - .03, Z(b)] for a, b in nq), rang=rg, r=.026, n=m))
        if yo: q.append(yoz(X(nq[-1][0] * .86 + nq[-2][0] * .14), Y, Z(nq[-1][1] * .86 + nq[-2][1] * .14), yo, m))
    if nuqta: q.append(shar(.07, X(nuqta[0]), Y - .05, Z(nuqta[1]), rang="#111827"))
    return q


def doska_sahna(ob, W=5, H=2.7, joy="xona", z=1, **k): return S(joy, [.3, -W * 1.32, z + H * .62], [0, 0, z + H * .47], ob, joyO=dict(devor=.12), **k)


def yulduz(*ls): return [z for l in ls for z in (l if isinstance(l, list) else [l])]


def dg(ch, xm, ym, dx, dy, nq=None, **k):
    """Doska: faqat grafik bo‘lgan sahna."""
    d = {a: k.pop(a) for a in ("ox", "oy", "y0", "soha", "W", "H") if a in k}; return doska_sahna(doska(ch, xm, ym, dx, dy, nuqta=nq, **d), **k)


def bekat(x, L=22, y=3.1, nom="", rang="#1f6fd0"):
    """Metro bekati: perron, tom va nom taxtasi. x – perron o‘rtasi."""
    q = [quti([L, 3, .95], x, y + .2, 0, mat="beton"), quti([L, .18, .02], x, y - 1.15, .95, rang="#ffd400"), quti([L, 3.4, .16], x, y + .5, 4.1, rang=rang)]
    q += [sil(.09, 3.2, x - L / 2 + 2 + i * (L - 4) / 3 if not isinstance(x, str) else f"{x}+{-L / 2 + 2 + i * (L - 4) / 3:.2f}", y + 1.2, 2.5, mat="metall") for i in range(4)]
    return q + ([yoz(x, y, 4.9, nom, 0)] if nom else [])


def daryo(W, u="u", tt="t", L=200, x0=0, kop=26):
    """Daryo: x bo‘ylab oqadi, qirg‘oqlar y = 0 va y = W. joy="suv" bilan ishlatiladi. Oqim ustidagi ko‘piklar u tezlik bilan suzadi."""
    q = [quti([L * 2, 60, .5], x0, y, 0, rang="#6f8a45") for y in (-30.6, W + 30.6)] + [quti([L * 2, 1.2, .3], x0, y, 0, rang="#c8b184") for y in (-.1, W + .1)]
    return q + [quti([W * .035, W * .008, .03], f"{x0 - L / 2}+mod({(i * 0.618 % 1) * L:.2f}+({u})*{tt},{L})", round(W * (.06 + .88 * ((i * .382) % 1)), 2), .01, rang="#e8f6ff", op=.75) for i in range(kop)] + [dict(tur="daraxt", j=[x0 + (i - 5) * W * .28, W + 4 + (i % 3) * 3, .5], h=W * .11 + 2, u=i) for i in range(11)]
