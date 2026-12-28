"""Mavzu fayllarini o‘qiydi (gen/mavzular/t/N_M.py): MATN – «uz // ru // en» qatorlari, MASHQ/MASALA – topshiriqlar, LAB – laboratoriya, RASM – 3D rasmlar.
Topshiriqda sonlar bir marta yoziladi: shart, o‘xshash yangi vaziyat, ovoz matni, namuna yechim va sahna shu sonlardan hosil bo‘ladi."""
import functools
import importlib.util, math, re, sys
from pathlib import Path
from nomlar import QN, FOIZ
from sahnalar import tayyor
PAPKA = Path(__file__).resolve().parent / "mavzular/t"
PASTKI = str.maketrans("₀₁₂₃₄₅₆₇₈₉", "0123456789"); USTKI = str.maketrans("0123456789-", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻")
RU_B = [("ppm", "ppm"), ("kWh", "кВт·ч"), ("MWh", "МВт·ч"), ("GWh", "ГВт·ч"), ("TWh", "ТВт·ч"), ("Wh", "Вт·ч"), ("kW", "кВт"), ("MW", "МВт"), ("GW", "ГВт"), ("mW", "мВт"), ("W", "Вт"), ("kJ", "кДж"), ("MJ", "МДж"), ("GJ", "ГДж"), ("TJ", "ТДж"), ("J", "Дж"), ("kPa", "кПа"), ("MPa", "МПа"), ("Pa", "Па"), ("kHz", "кГц"), ("MHz", "МГц"), ("GHz", "ГГц"), ("THz", "ТГц"), ("Hz", "Гц"), ("kN", "кН"), ("mN", "мН"), ("MN", "МН"), ("N", "Н"), ("MeV", "МэВ"), ("eV", "эВ"), ("kg", "кг"), ("mg", "мг"), ("km", "км"), ("cm", "см"), ("dm", "дм"), ("mm", "мм"), ("nm", "нм"), ("pm", "пм"), ("μm", "мкм"), ("min", "мин"), ("ms", "мс"), ("μs", "мкс"), ("ns", "нс"), ("kV", "кВ"), ("mV", "мВ"), ("V", "В"), ("mA", "мА"), ("A", "А"), ("dptr", "дптр"), ("Gbit", "Гбит"), ("Mbit", "Мбит"), ("kbit", "кбит"), ("bit", "бит"), ("mSv", "мЗв"), ("μSv", "мкЗв"), ("Sv", "Зв"), ("TB", "ТБ"), ("GB", "ГБ"), ("fm", "фм"), ("μC", "мкКл"), ("nC", "нКл"), ("C", "Кл"), ("GBq", "ГБк"), ("kBq", "кБк"), ("MBq", "МБк"), ("Bq", "Бк"), ("kishi", "чел."), ("px", "пикс."), ("ml", "мл"), ("l", "л"), ("m", "м"), ("s", "с"), ("g", "г"), ("t", "т"), ("h", "ч"), ("d", "сут."), ("y", "год")]


def birlik(u, i):
    if i == 1:
        for a, b in RU_B: u = re.sub(rf"(?<![A-Za-zА-Яа-яμ°]){a}(?![A-Za-zА-Яа-я])", b, u)
        return u
    if i == 2: return {"kishi": "people", "d": "days", "y": "years", "dptr": "D"}.get(u, u.replace("/y", "/year"))
    return {"d": "kun", "y": "yil"}.get(u, re.sub(r"\bh\b", "soat", u.replace("kWh", "kW·soat").replace("MWh", "MW·soat").replace("GWh", "GW·soat").replace("TWh", "TW·soat").replace("/y", "/yil")))


def son(x, i=0, n=4):
    if isinstance(x, str): return x
    a = abs(x)
    if a and (a >= 1e7 or a < 1e-3):
        d = math.floor(math.log10(a) + 1e-9); m = son(x / 10 ** d, i, n); p = f"10{str(d).translate(USTKI)}"; return p if m == "1" else f"{m}·{p}"
    r = float(f"{x:.{n}g}") if isinstance(x, float) else x; t = f"{r:.10f}".rstrip("0").rstrip(".") if isinstance(r, float) else str(r)
    b, _, k = t.lstrip("-").partition("."); b = re.sub(r"(?<=\d)(?=(\d{3})+$)", " ", b) if len(b) > 4 else b
    return ("−" if x < 0 else "") + b + ((("." if i == 2 else ",") + k) if k else "")


def uch(s):
    """«uz // ru // en» → uchlik; bitta yozuv hamma tilda bir xil (kasr belgisi va birliklar moslanadi)."""
    q = [x.strip() for x in s.split(" // ")]
    if len(q) == 3: return tuple(q)
    assert len(q) == 1, s
    return tuple(neytral(q[0], i) for i in range(3))


BQ = "|".join(sorted((re.escape(a) for a, _ in RU_B), key=len, reverse=True))
def neytral(s, i):
    if i == 2: s = re.sub(r"(?<=\d),(?=\d)", ".", s)
    return re.sub(rf"(?<=\d )((?:{BQ}|°C|°|dptr)(?:[·/²³()A-Za-z°]*)?)(?![\w])", lambda m: birlik(m[1], i), s)


# ---------- Ifodalar ----------
TOK = re.compile(r"\d+(?:\.\d+)?(?:e-?\d+)?|[A-Za-zΔΓΦΩτγδψκλρηνθφαβμωπσεΣ][\wΔΓΦΩτγδψκλρηνθφαβμωπσεΣ]*|\S")
FN = dict(sin=lambda x: math.sin(math.radians(x)), cos=lambda x: math.cos(math.radians(x)), tan=lambda x: math.tan(math.radians(x)), asin=lambda x: math.degrees(math.asin(x)) if abs(x) <= 1 else math.nan, acos=lambda x: math.degrees(math.acos(x)) if abs(x) <= 1 else math.nan, sqrt=math.sqrt, abs=abs)
def hisob(e, m):
    k = re.sub(r"\|([^|]+)\|", r"abs(\1)", e).replace("√", "sqrt").replace("·", "*").replace("²", "**2").replace("³", "**3").replace("^", "**").replace("−", "-").replace("π", "pi"); return eval(k, {"__builtins__": {}, "pi": math.pi, **FN}, m)
def belgilar(e): return [t for t in TOK.findall(e) if re.match(r"[^\W\d]", t) and t not in FN and t not in ("pi", "π")]
def chiroy(e): return re.sub(r"\s+", " ", re.sub(r"(?<=[\w)²³])-", " − ", e.replace("sqrt", "√").replace("*", "·").replace("^2", "²").replace("^3", "³").replace("+", " + ").replace("=", " = ").replace("(-", "(−"))).strip()
def qoyma(e, m):
    def f(t):
        if t in m:
            s = son(float(m[t])); return f"({s})" if "·" in s or "10" == s[:2] and len(s) > 2 and s[2] in "⁻¹²³⁴⁵⁶⁷⁸⁹" or s[0] == "−" else s
        return {"*": "·", "sqrt": "√"}.get(t, t.replace(".", ",") if t[0].isdigit() else t)
    return chiroy("".join(f(t) if t not in FN or t == "sqrt" else t for t in TOK.findall(e)))


# ---------- Topshiriqlar ----------
import json as _j
KOEF = None
def koef(u, asos):
    """SI ga ko‘paytuvchi – src/math/birlik.ts dagi jadvalning o‘zi (yig‘ishda o‘qiladi)."""
    global KOEF
    if KOEF is None:
        t = (Path(__file__).resolve().parent.parent / "src/math/birlik.ts").read_text(encoding="utf-8"); q = t[t.index("= {") + 2:t.index("\n};")]; KOEF = {}
        for tur, ich in re.findall(r"(\w+): \['[^']*', \{([^}]*)\}\]", q):
            for a, b, v in re.findall(r"(?:'([^']+)'|([\w°]+)): ([\d.e/ *+-]+)", ich): KOEF[a or b] = (eval(v, {"__builtins__": {}}), tur)
    if not u: return 1
    k, tur = KOEF[u]; a = next((x for x in asos if KOEF[x][1] == tur), None); return k / (KOEF[a][0] if a else 1)


class Qonun:
    def __init__(s, formula, yordam, xato=(), mano=None): s.formula, s.yordam, s.xato, s.mano = formula, uch(yordam), [(a, uch(b)) for a, b in xato], mano and savol(mano)
def savol(x): return (uch(x[0]), [uch(q) for q in x[1:]], 0)


def shart_matn(u, kad, i):
    def f(m):
        b, _, k = m[1].partition(":"); v, un = kad[b][:2]; s = son(v, i); return s if k == "n" or not un else s + ("" if un in ("°", "%") else " ") + birlik(un, i)
    return re.sub(r"\{([^}]+)\}", f, u)


def gaplar(s): return re.split(r"(?<=[.!?])\s+(?=[A-ZА-ЯЁЎҚҒҲ«“‘0-9−])", s)


def topshiriq(id, daraja, tur, nom, shart, kad=None, nishon=(), yangi=None, sahna=None, bosh=None, asos=(), sifat=None, chegara=None, grafik=None, ora=(), nomlar=None, yangi_matn=None):
    """kad: {belgi: (qiymat, birlik)}; nishon: [(belgi, ifoda, birlik, Qonun[, mano])]; ora – oraliq bog‘lanishlar [(belgi, ifoda)]."""
    t = dict(id=id, daraja=daraja, tur=tur, nom=uch(nom), sahna=tayyor(sahna), asos=list(asos)); sh = uch(shart); N = {**QN, **{k: uch(v) for k, v in (nomlar or {}).items()}}; nomi = lambda b: N[b]
    kad = {b: (*v, nomi(b)) for b, v in (kad or {}).items()}; t["kad"] = {b: tuple(v) for b, v in kad.items()}
    t["shart"] = tuple(shart_matn(sh[i], kad, i) for i in range(3)); t["chegara"] = chegara and uch(chegara)
    if sifat: t["sifat"] = [(uch(a), [uch(x) for x in b], 0, uch(c)) for a, b, c in sifat]; t["yangi"] = (None, uch(yangi_matn)); t.update(nishon=[], bosh={}, bog=[])
    else:
        bog = [*ora, *((n[0], n[1]) for n in nishon)]; t["bog"] = [(b, e.replace("sqrt", "√")) for b, e in bog]; hammasi = [b for b, _ in bog]
        t["bosh"] = {b: nomi(b) for b in [*(bosh or []), *hammasi] if b not in kad}
        yk = {b: ((yangi or {}).get(b, v[0]), v[1]) for b, v in kad.items()}; t["yangi"] = ({b: v[0] for b, v in yk.items()}, tuple(shart_matn(sh[i], yk, i) for i in range(3)))
        def model(K):
            m = {b: v[0] * koef(v[1], asos) for b, v in K.items()}
            for b, e in bog: m[b] = hisob(e, m)
            return m
        A = model(kad); Y = model(yk); t["_A"], t["_Y"] = A, Y; t["nishon"] = []; bor = set(A)
        for q in nishon:
            b, e, u, Q = q[:4]; mano = savol(q[4]) if len(q) > 4 else Q.mano; assert mano, (id, b, "mano yo‘q"); f = Q.formula; v = A[b] / koef(u, asos)
            for x in TOK.findall(f): assert not re.match(r"[^\W\d]", x) or x in FN or x in bor or x == "π", (id, "formulada begona belgi", x, f)
            l, r = f.split("=")[:2]; assert abs(hisob(l, A) - hisob(r, A)) <= 2e-3 * max(abs(hisob(l, A)), 1e-30), (id, b, "formula bajarilmaydi", f, hisob(l, A), hisob(r, A))
            xs = []
            for xf, xi in Q.xato:
                if not all(z in bor for z in belgilar(xf)): continue
                a1, a2 = (hisob(z, A) for z in xf.split("=")); 
                if abs(a1 - a2) > .02 * max(abs(a1), abs(a2)): xs.append((xf, xi))
            t["nishon"].append(dict(b=b, u=u, yechim=(chiroy(f), chiroy(f"{b}={e}"), qoyma(e, A), son(A[b]), son(v)), xato=xs, yordam=[Q.yordam, ("F",) + tuple(chiroy(f) for _ in range(2))], mano=mano, _v=v, _vy=Y[b] / koef(u, asos)))
        for n in t["nishon"]: n["yordam"][1] = tuple(f"{a}: {n['yechim'][0]}" for a in ("Formula", "Формула", "Formula"))
    G = [gaplar(x) for x in t["shart"]]; n = min(map(len, G)) if len({*map(len, G)}) == 1 else 2
    if len({*map(len, G)}) > 1: G = [[" ".join(g[:-1]), g[-1]] if len(g) > 1 else [g[0], ""] for g in G]; assert all(g[1] for g in G), (id, "bitta gapli shart")
    q = max(1, n - 1); t["ovoz"] = [(tuple(g[i] for g in G), f"belgi:{i + 1} yur:{i / q:.2f}-{(i + 1) / q:.2f}" if i < n - 1 or n == 1 else f"belgi:{n + 1} savol") for i in range(n)]
    if n == 2 and len({*map(len, map(gaplar, t['shart']))}) > 1: t["ovoz"][0] = (t["ovoz"][0][0], "belgi:9 yur:0-1")
    if grafik: t["grafik"] = {**grafik, "alt": uch(grafik["alt"])} if isinstance(grafik.get("alt"), str) else grafik
    return t


# ---------- Matn bo‘limlari ----------
def bolimlar(matn):
    D, k = {}, None
    for q in matn.strip("\n").split("\n"):
        q = q.rstrip()
        if not q or q[0] == ";": continue
        if q[0] == "=": k = q[1:].split()[0]; D[k] = []; continue
        D[k].append(q)
    return D


class Mavzu:
    def __init__(s, fayl):
        sp = importlib.util.spec_from_file_location("t_" + fayl.stem, fayl); X = importlib.util.module_from_spec(sp); sp.loader.exec_module(X); s.X = X
        s.n = fayl.stem.replace("_", "."); s.k = s.n.replace(".", "-"); D = s.D = bolimlar(X.MATN); s.MASHQ, s.MASALA = X.MASHQ, X.MASALA
        for t in s.MASHQ + s.MASALA: t["chegara"] = t["chegara"] or uch(D["chegara"][0])
        assert [t["id"] for t in s.MASHQ] == [f"D{i}" for i in range(1, len(s.MASHQ) + 1)] and [t["id"] for t in s.MASALA] == [f"M{i}" for i in range(1, len(s.MASALA) + 1)], s.n
        s.LAB = X.LAB; s.RASM = {k: (tayyor(v[0]), *v[1:]) for k, v in getattr(X, "RASM", {}).items()}; s.LAB["sahna"] = tayyor(s.LAB["sahna"])
    def bir(s, k): return uch(s.D[k][0])
    def hamma(s, k): return [uch(q) for q in s.D[k]]


@functools.lru_cache(None)
def oqi(): return [Mavzu(f) for f in sorted(PAPKA.glob("[1-6]_*.py"), key=lambda f: tuple(map(int, f.stem.split("_"))))]
