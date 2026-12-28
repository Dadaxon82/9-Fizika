"""6-bob: atom va yadro fizikasi formulalari va jismlari."""
from qonun5 import *
def nuklon(Z, N, r=.09, x=0, y=0, z=0, kor=None, siq=1, s=0):
    "Proton (qizil) va neytron (ko‘k) to‘plami; radiusi taxminan r·A^(1/3)"
    A = Z + N; q = []; P = [(0, 0, 0)]; k = 1
    while len(P) < A and A <= 13:
        for i in range(12):
            f = 2.39996 * (i + s); h = 1 - 2 * (i + .5) / 12; g = sqrt(1 - h * h); P.append((1.9 * g * cos(f), 1.9 * g * sin(f), 1.9 * h))
            if len(P) == A: break
    if A > 13:  # hajmni bir tekis to‘ldirish
        P = []
        for i in range(A):
            f = 2.39996 * i; h = 1 - 2 * ((i * .61803398875) % 1); g = sqrt(1 - h * h); R = ((i + .5) / .62) ** (1 / 3); P.append((R * g * cos(f * 1.7), R * g * sin(f * 1.7), R * h))
    p = [Z == 1]
    if A > 1:
        t = sorted(range(A), key=lambda i: (i * .7548776662) % 1); p = [False] * A
        for i in t[:Z]: p[i] = True
    return [shar(r, round(x + a * r * siq, 4), round(y + b * r * siq, 4), round(z + c * r * siq, 4), rang="#d7263d" if t else "#2f6fc4", **({"kor": kor} if kor else {})) for (a, b, c), t in zip(P, p)]
def orbita(R, n, x=0, y=0, z=0, a=0, b=0, tez=.6, re=.045, rang="#1d8f4f", tek=1):
    "Elektronlar qobig‘i: halqa va yuruvchi elektronlar"
    return dict(tur="guruh", j=[x, y, z], a=a, b=b, ob=[dict(tur="halqa", R=R, r=.006, j=[0, 0, 0], rang="#8fa3b5", op=.7), *(shar(re, f"{R}*cos(t*{tez}+{6.2832 * i / n:.3f})", f"{R}*sin(t*{tez}+{6.2832 * i / n:.3f})", 0, mat="nur", rang=rang) for i in range(n))])
def atom6(Z, N, q, x=0, y=0, z=0, r=.06, R0=.45, dR=.32, a=60, tez=.7):
    "Atom modeli: yadro va q – qobiqlardagi elektronlar soni"
    return nuklon(Z, N, r, x, y, z) + [orbita(R0 + dR * i, n, x, y, z, a=a + 8 * i, tez=tez / (1 + .5 * i) * (1 if i % 2 else -1)) for i, n in enumerate(q)]
def alfa(x, y, z, r=.05): return dict(tur="guruh", j=[x, y, z], ob=[shar(r, -r * .8, 0, r * .5, rang="#d7263d"), shar(r, r * .8, 0, r * .5, rang="#2f6fc4"), shar(r, 0, r * .8, -r * .5, rang="#d7263d"), shar(r, 0, -r * .8, -r * .5, rang="#2f6fc4")])
def geiger(x, y, z, k=1, m="", nom="", b=0, o=1): return dict(tur="guruh", j=[x, y, z], s=k, b=b, ob=[quti([.5, .22, .3], 0, 0, 0, rang="#e0a92e"), ekran(0, -.12, .1, m, nom, .34) if m else quti([.3, .02, .14], 0, -.115, .1, rang="#0c1a14"), chiz([.25 * o, 0, .2], [.45 * o, -.1, .1], [.6 * o, 0, .15], rang="#22303f", r=.012), sil(.05, .5, .85 * o, 0, .15, yon="x", mat="metall")])
def belgi6(x, y, z, k=1, b=0): "Radiatsiya belgisi"; return dict(tur="guruh", j=[x, y, z], s=k, b=b, ob=[quti([.6, .03, .6], 0, 0, -.3, rang="#ffd34d"), sil(.045, .03, 0, -.02, 0, yon="y", rang="#101820"), *(dict(tur="guruh", j=[0, -.02, 0], e=e, ob=[*(quti([.03 + .034 * i, .012, .035], 0, 0, .08 + .035 * i, rang="#101820") for i in range(5))]) for e in (0, 120, 240))])
def idish6(x, y, z, r=.3, h=.6, rang="#8593a0"): "Qo‘rg‘oshin idish"; return [dict(tur="aylanma", q=[[r, 0], [r, h], [r * .7, h], [r * .7, .06], [.01, .06]], j=[x, y, z], rang=rang)]
def YAR(l="N", a="N0", n="n", mano=None): return Qonun(f"{l} = {a}/2^{n}", "Har yarim yemirilish davrida yarmi qoladi. // За каждый период полураспада остаётся половина. // Half is left after every half-life.", [(f"{l} = {a}/(2*{n})", "Bo‘lish n marta takrorlanadi: 2 ning n-darajasi. // Деление повторяется n раз: степень 2^n. // The halving is repeated n times: 2 to the power n."), (f"{l} = {a}*2^{n}", "Yadrolar kamayadi, bo‘lish kerak. // Ядер становится меньше: нужно делить. // The number of nuclei falls: divide.")], mano)
def DAV(l="n", t="t", T="T", mano=None): return Qonun(f"{l} = {t}/{T}", "Vaqt ichida nechta davr o‘tdi? // Сколько периодов прошло за это время? // How many half-lives fit in the time?", [(f"{l} = {T}/{t}", TES), (f"{l} = {t}*{T}", BOL)], mano or ("n = 3 bo‘lsa, qancha qism qoladi? // Если n = 3, какая часть останется? // If n = 3 what part is left?", "1/8", "1/3", "1/6"))
def EMC(l="E", m="m", mano=None): return Qonun(f"{l} = {m}*c^2", "Massa va energiya: E = m·c². // Масса и энергия: E = m·c². // Mass and energy: E = m·c².", [(f"{l} = {m}*c", "Tezlik kvadrati kerak. // Нужен квадрат скорости. // The speed must be squared."), (f"{l} = {m}/c^2", KOP)], mano)
ON |= {"Z": "protonlar soni // число протонов // number of protons", "A": "massa soni // массовое число // mass number", "N": "neytronlar soni // число нейтронов // number of neutrons", "T": "yarim yemirilish davri // период полураспада // half-life", "E": "energiya // энергия // energy", "c": "yorug‘lik tezligi // скорость света // speed of light", "m": "massa // масса // mass", "N0": "boshlang‘ich yadrolar // начальное число ядер // nuclei at the start", "n": "davrlar soni // число периодов // number of half-lives", "t": "vaqt // время // time", "e": "elementar zaryad // элементарный заряд // elementary charge"}
