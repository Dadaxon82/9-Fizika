"""9-sinf Fizika elektron darsligi sahifalarini generatsiya qilish:  python3 gen/build.py .
Dizayn va tuzilma: «Umumiy fizika» interaktiv darsligi asosida; 70 darslik reja — yangi milliy 9-sinf fizika darsligi bo'yicha."""
import os, sys, re, json, random, glob, importlib
sys.path.insert(0, os.path.dirname(__file__))
from common import *
from alifbo import html_to_new
from modellar import SIM3D, LAB3D, TOURS
from testlar import POOL, CHORAK
from kartochka import K as CARDS

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
D = []
for f in sorted(glob.glob(os.path.join(os.path.dirname(__file__), "bob*.py"))):
    D += importlib.import_module(os.path.basename(f)[:-3]).D
D.sort(key=lambda x: x["n"])
BY = {d["n"]: d for d in D}
assert [d["n"] for d in D] == list(range(1, len(D) + 1)), "dars raqamlari ketma-ket bo'lishi kerak"
ND = len(D)

# (raqam, nomi, birinchi dars, oxirgi dars, xalqaro moslik)
BOBS = [
    (1, "Molekulyar-kinetik nazariya asoslari", 1, 15, "IGCSE 2.1"),
    (2, "Termodinamika asoslari", 16, 29, "IGCSE 1.7, 2.2"),
    (3, "Issiqlik dvigatellari", 30, 35, "IGCSE 1.7.3"),
    (4, "Suyuqlik va qattiq jismlarning xossalari. Agregat holatlarning o‘zgarishi", 36, 50, "IGCSE 2.1.1, 2.2.3"),
    (5, "Optika", 51, 66, "IGCSE 3.2"),
    (6, "Fizika va zamonaviy dunyo", 67, 70, "IGCSE 1.7.3, 6"),
]
ROMAN = ["", "I", "II", "III", "IV", "V", "VI"]
CHORAKLAR = [(1, 1, 17), (2, 18, 32), (3, 33, 53), (4, 54, 70)]
TYPE = {"dars": "Yangi mavzu", "masala": "Masalalar yechish", "lab": "Laboratoriya ishi", "amaliy": "Amaliy mashg‘ulot", "nazorat": "Nazorat"}
SIMNAME = {"gas": "Ideal gaz izojarayonlari (p–V diagramma)", "maxwell": "Molekulalar tezliklarining Maksvell taqsimoti", "calorimeter": "Kalorimetr: issiqlik balansi",
           "capillary": "Sirt taranglik va kapillyarlik", "snell": "Yorug‘likning sinishi va to‘la ichki qaytish", "lens": "Yupqa linzada tasvir", "spring": "Guk qonuni va Yung moduli", "beam": "Sterjenning egilishi"}


def bob_of(n):
    for b in BOBS:
        if b[2] <= n <= b[3]:
            return b


def bob_title(n):
    b = bob_of(n)
    return f"{ROMAN[b[0]]} bob. {b[1]}"


# ---------------- Yozish (formulalar, indekslar, yangi alifbo) ----------------
def fix_math(html):
    f = lambda m: m.group(0).replace("<", "\\lt ")
    html = re.sub(r"\\\(.*?\\\)", f, html, flags=re.S)
    return re.sub(r"\$\$.*?\$\$", f, html, flags=re.S)


PROTECT = re.compile(r"<script\b.*?</script>|<style\b.*?</style>|<pre\b.*?</pre>|<code\b.*?</code>|<textarea\b.*?</textarea>|<[^>]+>|\$\$.*?\$\$|\\\(.*?\\\)", re.S)
PLAIN_SUB = re.compile(r"(?<![\\A-Za-z])([A-Za-zΑ-Ωα-ω])_(?:\{([^{}<>]+)\}|([A-Za-z0-9À-ž‘’ʻ]+))")


def plain_subs(html):
    rep = lambda m: f"{m.group(1)}<sub>{m.group(2) or m.group(3)}</sub>"
    out, pos = [], 0
    for m in PROTECT.finditer(html):
        out.append(PLAIN_SUB.sub(rep, html[pos:m.start()]))
        out.append(m.group(0))
        pos = m.end()
    out.append(PLAIN_SUB.sub(rep, html[pos:]))
    return "".join(out)


SCRIPT_RE = re.compile(r"(<script\b.*?</script>|<style\b.*?</style>)", re.S)


def esc_bare_lt(html):
    parts = SCRIPT_RE.split(html)
    return "".join(p if i % 2 else re.sub(r"<(?=[\s\d=])", "&lt;", p) for i, p in enumerate(parts))


def write(name, html):
    html = html_to_new(plain_subs(esc_bare_lt(fix_math(html))))
    with open(os.path.join(OUT, name), "w", encoding="utf-8", newline="\n") as f:
        f.write(html)


def strip_tags(s):
    return re.sub(r"<[^>]+>|\\\(|\\\)|\\[a-zA-Z]+|[{}$]", "", s)


def pager(prev, nxt):
    p = card_link(prev[0], "← Oldingi", prev[1], "") if prev else "<span></span>"
    n = card_link(nxt[0], "Keyingi →", nxt[1], "").replace('class="card"', 'class="card next"') if nxt else "<span></span>"
    return f'<nav class="pager" aria-label="Sahifalar">{p}{n}</nav>'


def shuffled(items, seed):
    rnd = random.Random(seed); out = []
    for q, opts, a, ex in items:
        idx = list(range(len(opts))); rnd.shuffle(idx)
        out.append((q, [opts[i] for i in idx], idx.index(a), ex))
    return out


# ---------------- Interaktiv bloklar ----------------
def sim_block(sim, uid):
    steps = TOURS.get(sim, [])
    lis = "".join(f"<li data-set='{json.dumps(p)}'>{t}</li>" for p, t in steps)
    tour = (f'<div class="tour-bar"><button class="voice-btn" type="button" data-tour="tour-{uid}">{SPEAKER}<span>Ovozli namoyish</span></button>'
            f'<span class="muted" style="font-size:.82rem">Model o‘zi parametrlarni o‘zgartirib, natijani tushuntiradi; so‘ng boshqaruv sizga o‘tadi.</span></div>'
            f'<div class="tour-cap" aria-live="polite"></div><ol class="vh tour-steps" id="tour-{uid}">{lis}</ol>') if steps else ""
    return f'<div class="sim-wrap"><div class="sim-box" data-sim="{sim}"></div>{tour}</div>'


NOTE3D = ('Sahnalarni chap yuqoridagi ro‘yxat yoki ◀ ▶ tugmalari (klaviaturada ← →) bilan almashtiring. Yaqinlashtirish uchun avval sahnani bosing, so‘ng sichqoncha g‘ildiragidan foydalaning; '
          '⛶ tugmasi modelni to‘liq ekranda ochadi. Model Three.js (WebGL) kutubxonasi bilan ishlaydi va internetsiz ham ochiladi.')


def sim3d_one(c, uid):
    tb = ""
    if c.get("steps"):
        lis = "".join(f"<li data-cmd='{json.dumps(p)}'>{t}</li>" for p, t in c["steps"])
        tb = (f'<div class="tour-bar"><button class="voice-btn" type="button" data-tour3d="{uid}">{SPEAKER}<span>Ovozli namoyish</span></button>'
              f'<span class="muted" style="font-size:.82rem">{c.get("hint", "Model o‘zi sahnalarni almashtirib tushuntiradi; so‘ng boshqaruv sizga o‘tadi.")}</span></div>'
              f'<div class="tour-cap" aria-live="polite"></div><ol class="vh tour-steps" id="{uid}">{lis}</ol>')
    title = c.get("title") or "Interaktiv 3D model"
    return (f'<div class="sim3d sim3d-solo"><h3>{title}</h3><p>{c["text"]}</p>'
            f'<div class="sim3d-stage"><iframe src="{c["app"]}?embed=1&amp;tour={c["tour"]}" loading="lazy" title="{esc(strip_tags(title))} — interaktiv 3D model" allow="fullscreen" allowfullscreen></iframe></div>'
            f'{tb}<p class="muted" style="font-size:.85rem">{c.get("note") or NOTE3D}</p></div>')


def sim3d_block(key, n):
    c = SIM3D[key]
    return "".join(sim3d_one(x, f"tour3d-d{n}-{k}") for k, x in enumerate(c if isinstance(c, list) else [c]))


def lab3d_block(key, n):
    m = LAB3D[key]
    uid = f"tour3d-l{n}"
    lis = "".join(f"<li data-cmd='{json.dumps(p)}'>{t}</li>" for p, t in m["steps"])
    return (f'<div class="sim3d sim3d-solo"><p>{m["text"]}</p>'
            f'<div class="sim3d-stage"><iframe src="{m["app"]}?embed=1&amp;tour=l{key}" loading="lazy" title="Laboratoriya qurilmasining interaktiv 3D modeli" allow="fullscreen" allowfullscreen></iframe></div>'
            f'<div class="tour-bar"><button class="voice-btn" type="button" data-tour3d="{uid}">{SPEAKER}<span>Ovozli namoyish</span></button>'
            f'<span class="muted" style="font-size:.82rem">{m["hint"]}</span></div>'
            f'<div class="tour-cap" aria-live="polite"></div><ol class="vh tour-steps" id="{uid}">{lis}</ol>'
            f'<p class="muted" style="font-size:.85rem">{m["note"]}</p></div>'
            '<p class="muted" style="font-size:.85rem">Model oliy o‘quv yurti laboratoriyasi asosida yaratilgan: undagi ayrim hisoblar (Styudent koeffitsiyenti, xatoliklar nazariyasi) 9-sinf dasturidan kengroq — ularni qo‘shimcha ma’lumot sifatida qabul qiling.</p>')


def phet_list(items):
    return ul([f'<a href="https://phet.colorado.edu/en/simulations/{slug}" target="_blank" rel="noopener"><span lang="en">{name}</span></a>' for name, slug in items])


def cards_html(n):
    c = CARDS.get(n)
    if not c:
        return ""
    return ('<div class="grid grid-2">' + "".join(f'<details class="card"><summary>{clue}</summary><p><b>{w.capitalize()}</b></p></details>' for w, clue in c) + "</div>"
            '<p class="muted" style="font-size:.85rem">Izohni o‘qing, javobni o‘ylang, so‘ng kartochkani bosib tekshiring.</p>')


def igcse_note(d):
    g = d.get("igcse")
    return f'Cambridge IGCSE Physics (0625): <b>{g}</b>' if g else "milliy dastur mavzusi (IGCSE dan kengroq, A-level/IB ga tayyorlov)"


TEACHER = {
    "dars": [["0–5", "Motivatsiya", "Muammoli savol yoki qisqa namoyish; oldingi dars bilan bog‘lash"], ["5–20", "Yangi mavzu", "Nazariy qism: asosiy tushuncha va qonunlar, birliklar"], ["20–30", "Model", "O‘quvchilar avval natijani bashorat qiladi, so‘ng modelda tekshiradi"], ["30–40", "Mustahkamlash", "Ishlangan misol va juftlikda masala yechish"], ["40–45", "Refleksiya", "Testdan 2–3 savol, uyga vazifa"]],
    "masala": [["0–5", "Takrorlash", "Formulalar va birliklar, kartochkalar"], ["5–25", "Namuna", "Ishlangan masalalarni doskada tahlil qilish: Berilgan — Formula — Yechish — Javob"], ["25–40", "Mustaqil ish", "Mustaqil yechish uchun masalalar (juftlikda, so‘ng javoblarni tekshirish)"], ["40–45", "Yakun", "Tipik xatolar muhokamasi, uyga vazifa"]],
    "lab": [["0–5", "Kirish", "Maqsad, jihozlar va xavfsizlik qoidalari"], ["5–30", "Tajriba", "Bajarish tartibi bo‘yicha o‘lchashlar, jadvalni to‘ldirish"], ["30–40", "Hisoblash", "Natija va xatolikni baholash, xulosa"], ["40–45", "Hisobot", "Nazorat savollari, hisobotni topshirish"]],
}
TEACHER["amaliy"] = TEACHER["lab"]


def teacher(kind):
    return f'<section class="doc-sec teacher-note" id="oqituvchi"><h2>O‘qituvchi uchun: 45 daqiqalik dars rejasi</h2>{table(["Vaqt", "Bosqich", "Faoliyat"], TEACHER[kind])}</section>'


# ---------------- Dars sahifalari ----------------
def dars_body(d):
    n = d["n"]
    toc = [("maqsad", "Maqsad va natijalar"), ("tushunchalar", "Tayanch tushunchalar"), ("nazariya", "Nazariy qism"), ("misol", "Ishlangan misollar")]
    has_model = d.get("sim") or d.get("s3") or d.get("phet") or d.get("lab3d")
    if has_model: toc.append(("model", "Interaktiv model"))
    toc += [("xatolar", "Tipik xato tushunchalar"), ("test", "O‘z-o‘zini tekshirish"), ("savollar", "Savol va topshiriqlar")]
    if n in CARDS: toc.append(("kartochka", "Atamalar kartochkalari"))
    toc.append(("oqituvchi", "O‘qituvchi uchun"))
    S = [sec("maqsad", 1, "Dars maqsadi va kutilayotgan natijalar", f'<p>{d["goal"]}</p><h3>Darsdan so‘ng o‘quvchi:</h3>{ul(d["out"])}<p class="muted">Xalqaro moslik: {igcse_note(d)}.</p>'),
         sec("tushunchalar", 2, "Tayanch tushunchalar", '<div class="chips">' + "".join(f'<span class="chip c">{t}</span>' for t in d["terms"]) + "</div>"),
         sec("nazariya", 3, "Nazariy qism", "".join(f"<h3>{n}.{k+1}. {h}</h3>{b}" for k, (h, b) in enumerate(d["th"]))),
         sec("misol", 4, "Ishlangan misollar", "".join(f'<div class="example"><div class="ex-h">{k+1}-misol. {t}</div><div class="ex-b"><p><b>Shart.</b> {c}</p><details><summary>Yechimni ko‘rsatish</summary><p>{s}</p></details></div></div>' for k, (t, c, s) in enumerate(d["ex"])) + '<div class="callout info"><b>Mustaqil tekshiring</b>Avval yechimni ochmasdan o‘zingiz yeching, so‘ng javobni solishtiring. Birliklar SI da ekanini tekshiring.</div>')]
    k = 5
    if has_model:
        m = "".join(f'<h3>{SIMNAME[s]}</h3>{sim_block(s, f"d{n}{i}")}' for i, s in enumerate(d.get("sim", [])))
        if d.get("s3"): m += sim3d_block(d["s3"], n)
        if d.get("lab3d"): m += lab3d_block(d["lab3d"], n)
        if d.get("phet"): m += "<h3>Virtual laboratoriya (PhET, Kolorado universiteti)</h3>" + phet_list(d["phet"])
        S.append(sec("model", k, "Interaktiv model", m + '<p class="muted" style="font-size:.85rem">Modellar soddalashtirilgan: ulardagi natijalarni nazariya va tajriba bilan solishtiring.</p>')); k += 1
    S.append(sec("xatolar", k, "Tipik xato tushunchalar", table(["Noto‘g‘ri tasavvur", "To‘g‘ri tushuncha"], d["err"])))
    S.append(sec("test", k + 1, f"O‘z-o‘zini tekshirish testi ({len(d['q'])} savol)", quiz(shuffled(d["q"], 100 + n), f"t{n}")))
    S.append(sec("savollar", k + 2, "Savol va topshiriqlar", ul(d["sav"], True) + related_labs(n)))
    if n in CARDS: S.append(sec("kartochka", k + 3, "Atamalar kartochkalari", cards_html(n)))
    S.append(teacher("dars"))
    return toc, S, ("maqsad,nazariya,misol")


def related_labs(n):
    labs = [x for x in D if x["type"] in ("lab", "amaliy") and n in x.get("rel", ())]
    return ("<h3>Bog‘liq laboratoriya ishlari</h3>" + ul([f'<a href="mavzu{x["n"]}.html">{x["n"]}-dars. {x["t"]}</a>' for x in labs])) if labs else ""


def masala_body(d):
    n = d["n"]
    toc = [("maqsad", "Maqsad"), ("namuna", "Ishlangan masalalar"), ("mustaqil", "Mustaqil yechish uchun")]
    if d.get("sim"): toc.append(("model", "Model bilan tekshirish"))
    if n in CARDS: toc.append(("kartochka", "Atamalar kartochkalari"))
    toc.append(("oqituvchi", "O‘qituvchi uchun"))
    S = [sec("maqsad", 1, "Darsning maqsadi", f'<p>{d["goal"]}</p><h3>Darsdan so‘ng o‘quvchi:</h3>{ul(d["out"])}<div class="callout info"><b>Masala yechish algoritmi</b>1) Shartni o‘qib, «Berilgan»ni yozing va birliklarni SI ga o‘tkazing. 2) Jarayon va qonunni aniqlang. 3) Formulani noma’lumga nisbatan yeching. 4) Son qo‘yib hisoblang. 5) Javobning birligi va kattalik tartibini tekshiring.</div>'),
         sec("namuna", 2, "Ishlangan masalalar", "".join(f'<div class="example"><div class="ex-h">{k+1}-masala</div><div class="ex-b"><p>{c}</p><details><summary>Yechimni ko‘rsatish</summary><p>{s}</p></details></div></div>' for k, (c, s) in enumerate(d["pr"]))),
         sec("mustaqil", 3, "Mustaqil yechish uchun masalalar", '<ol>' + "".join(f'<li>{c} <details><summary>Javob</summary>{a}</details></li>' for c, a in d["mash"]) + "</ol>")]
    k = 4
    if d.get("sim"):
        S.append(sec("model", k, "Javobni model bilan tekshiring", "".join(f'<h3>{SIMNAME[s]}</h3>{sim_block(s, f"m{n}{i}")}' for i, s in enumerate(d["sim"])))); k += 1
    if n in CARDS: S.append(sec("kartochka", k, "Atamalar kartochkalari", cards_html(n)))
    S.append(teacher("masala"))
    return toc, S, "maqsad,namuna"


SAFETY = {
    "issiq": ["Qaynoq suv va isitilgan jismlarni faqat qisqich yoki issiqbardosh qo‘lqop bilan ushlang.", "Elektr isitgich va choynakni suvsiz yoqmang; shnur butunligini tekshiring.", "Termometrni ehtiyot qiling; simobli termometr singanda darhol o‘qituvchiga xabar bering."],
    "optika": ["Lazer nurini ko‘zga va boshqa o‘quvchiga yo‘naltirmang.", "Linza va shisha plastinkani faqat chetidan ushlang; singan shishani qo‘l bilan yig‘mang.", "Yorug‘lik manbalari qiziydi: ularni sovigandan keyin siljiting."],
    "mol": ["Kimyoviy eritmalarni tatib ko‘rmang va hidlamang; ishdan so‘ng qo‘lingizni yuving.", "Shisha idishlar bilan ehtiyot bo‘ling.", "To‘kilgan suyuqlikni darhol arting."],
}
REPORT = ["Ish nomi, maqsadi, asbob va jihozlar ro‘yxati", "Qurilma chizmasi va hisoblash formulasi", "O‘lchash natijalari jadvali (birliklari bilan)", "Hisoblash va xatolikni baholash", "Xulosa: natija jadvaldagi qiymat bilan mos keldimi, xatolik manbalari qaysilar"]
RUBRIC = table(["Mezon", "Ball"], [["Tajribani xavfsiz va to‘g‘ri bajarish", "2"], ["O‘lchash va jadvalni to‘ldirish", "2"], ["Hisoblash va xatolikni baholash", "3"], ["Xulosa", "2"], ["Hisobotning rasmiylashtirilishi", "1"], ["Jami", "10"]])


def lab_body(d):
    n = d["n"]
    toc = [("maqsad", "Ishning maqsadi"), ("jihoz", "Asbob va jihozlar"), ("nazariy", "Nazariy asos"), ("tartib", "Bajarish tartibi"), ("jadval", "O‘lchash jadvali"), ("hisob", "Hisoblash va xulosa")]
    if d.get("lab3d") or d.get("sim"): toc.append(("model", "Virtual laboratoriya"))
    toc += [("savollar", "Nazorat savollari"), ("xavfsizlik", "Xavfsizlik"), ("baho", "Hisobot va baholash"), ("oqituvchi", "O‘qituvchi uchun")]
    rel = ", ".join(f'<a href="mavzu{r}.html">{r}-dars</a>' for r in d.get("rel", ()))
    S = [sec("maqsad", 1, "Ishning maqsadi", f'<p>{d["goal"]}</p><h3>Rivojlanadigan ko‘nikmalar</h3>{ul(d["skill"])}<p class="muted">Nazariy asos: {rel or "—"}. Xalqaro moslik: {igcse_note(d)}; IGCSE «Experimental skills». Hajmi: 1 dars soati.</p><div class="callout info"><b>Tayyorgarlik</b>Darsdan oldin nazariy asos va bajarish tartibini o‘qing, jadvalni daftarga chizib keling. O‘lchash qoidalari: <a href="laboratoriya.html#xatolik">laboratoriya ishlariga kirish</a>.</div>'),
         sec("jihoz", 2, "Asbob va jihozlar", ul(d["equip"])),
         sec("nazariy", 3, "Nazariy asos", d["theory"]),
         sec("tartib", 4, "Ishni bajarish tartibi", ul(d["steps"], True)),
         sec("jadval", 5, "O‘lchash natijalari jadvali", '<p class="muted">Quyida namunaviy natijalar berilgan; hisobotda o‘zingiz o‘lchagan qiymatlarni yozing.</p>' + table(*d["table"])),
         sec("hisob", 6, "Hisoblash va xulosa", d["calc"])]
    k = 7
    if d.get("lab3d") or d.get("sim"):
        m = lab3d_block(d["lab3d"], n) if d.get("lab3d") else ""
        m += "".join(f'<h3>2D model: {SIMNAME[s]}</h3>{sim_block(s, f"l{n}{i}")}' for i, s in enumerate(d.get("sim", [])))
        S.append(sec("model", k, "Virtual laboratoriya (tayyorgarlik va tekshiruv uchun)", m + '<p class="muted" style="font-size:.85rem">Virtual model haqiqiy tajribaning o‘rnini bosmaydi: undan bashorat qilish va natijangizni tekshirish uchun foydalaning.</p>')); k += 1
    S.append(sec("savollar", k, "Nazorat savollari", ul(d["sav"], True)))
    S.append(sec("xavfsizlik", k + 1, "Xavfsizlik texnikasi", ul(SAFETY[d.get("area", "issiq")] + ["Laboratoriyada ovqatlanish va asboblarni ruxsatsiz yoqish taqiqlanadi."])))
    S.append(sec("baho", k + 2, "Hisobot va baholash", "<h3>Hisobot tarkibi</h3>" + ul(REPORT, True) + "<h3>Baholash mezonlari (10 ball)</h3>" + RUBRIC))
    S.append(teacher("lab"))
    return toc, S, "maqsad,nazariy,tartib"


def nazorat_items(d):
    a, b = d["rng"]
    own = [x for L in D if a <= L["n"] <= b and L["type"] == "dars" for x in L["q"]]
    pool = [(q, o, k, e) for (n, q, o, k, e) in POOL if a <= n <= b]
    rnd = random.Random(d["n"])
    items = rnd.sample(own, min(len(own), 12)) + rnd.sample(pool, min(len(pool), 8))
    return shuffled(items, 500 + d["n"])


def nazorat_body(d):
    n = d["n"]
    a, b = d["rng"]
    items = nazorat_items(d)
    topics = ul([f'<a href="mavzu{L["n"]}.html">{L["n"]}. {L["t"]}</a>' for L in D if a <= L["n"] <= b and L["type"] != "nazorat"])
    toc = [("tavsif", "Nazorat haqida"), ("mavzular", "Qamrab olingan darslar"), ("test", "Test"), ("baho", "Baholash")]
    S = [sec("tavsif", 1, "Nazorat haqida", f'<p>{"Chorak" if "ChSB" in d["t"] else "Bo‘lim"} bo‘yicha summativ baholash: {a}–{b}-darslar mazmuni bo‘yicha {len(items)} ta test savoli. Rasmiy nazorat ishi o‘qituvchi tomonidan o‘tkaziladi va {d.get("ball", 30)} ballik shkalada baholanadi; bu sahifa unga tayyorlanish va o‘z-o‘zini tekshirish uchun.</p><div class="callout info"><b>Maslahat</b>Avval barcha savollarga javob bering, so‘ng «Tekshirish»ni bosing. Xato javoblar ostidagi izohni o‘qing va tegishli darsga qayting.</div>'),
         sec("mavzular", 2, "Qamrab olingan darslar", topics),
         sec("test", 3, f"Test ({len(items)} savol)", quiz(items, f"n{n}")),
         sec("baho", 4, "Baholash mezoni", table(["To‘g‘ri javoblar ulushi", "Daraja"], [["86–100 %", "A’lo (5)"], ["71–85 %", "Yaxshi (4)"], ["56–70 %", "Qoniqarli (3)"], ["0–55 %", "Takrorlash zarur"]]))]
    return toc, S, None


BODY = {"dars": dars_body, "masala": masala_body, "lab": lab_body, "amaliy": lab_body, "nazorat": nazorat_body}


def lesson_page(d):
    n = d["n"]
    toc, S, read = BODY[d["type"]](d)
    prev = (f"mavzu{n-1}.html", f"{n-1}-dars") if n > 1 else ("annotatsiya.html", "Darslik haqida")
    nxt = (f"mavzu{n+1}.html", f"{n+1}-dars") if n < ND else ("index.html#mavzular", "Mundarija")
    b = bob_of(n)
    chips = [("c", f"{n}-dars"), ("v", bob_title(n)), ("", TYPE[d["type"]])] + ([("a", "IGCSE " + d["igcse"])] if d.get("igcse") else [])
    sims = bool(d.get("sim"))
    desc = strip_tags(d.get("goal", d["t"]))[:160]
    body = (head(f"{n}-dars: {strip_tags(d['t'])}", desc) + header("index.html#mavzular") + '<main id="main">'
            + hero([("index.html", "Bosh sahifa"), (f"index.html#bob{b[0]}", f"{ROMAN[b[0]]} bob"), ("", f"{n}-dars")], f"{n}-dars · {TYPE[d['type']]}", d["t"], "", chips, read=read)
            + doc(toc, S, pager(prev, nxt)) + "</main>" + footer(sims=sims))
    write(f"mavzu{n}.html", body)


# ---------------- Chorak kirish testlari ----------------
def chorak_page(i):
    c = CHORAK[i]
    items = shuffled([(q, o, a, e) for _, q, o, a, e in c["q"]], 900 + i)
    _, a, b = CHORAKLAR[i - 1]
    what = "8-sinfda o‘rganilgan bilimlarni (elektr va magnetizm)" if i == 1 else f"oldingi chorakda o‘rganilgan bilimlarni"
    toc = [("tavsif", "Test haqida"), ("bolimlar", "Bo‘limlar"), ("test", "Test")]
    S = [sec("tavsif", 1, "Test haqida", f'<p>Diagnostik test {what} tekshiradi va {i}-chorak darslarini ({a}–{b}-darslar) boshlashdan oldin bajariladi. Natija baho uchun emas: u qaysi mavzularni takrorlash kerakligini ko‘rsatadi.</p>'),
         sec("bolimlar", 2, "Test bo‘limlari", ul(c["bob"], True)),
         sec("test", 3, f"Test ({len(items)} savol)", quiz(items, f"c{i}"))]
    body = (head(f"{i}-chorak kirish testi", f"9-sinf fizika: {i}-chorak boshidagi diagnostik test") + header("index.html#diagnostika") + '<main id="main">'
            + hero([("index.html", "Bosh sahifa"), ("index.html#diagnostika", "Testlar"), ("", f"{i}-chorak")], "Diagnostika", f"{i}-chorak kirish testi", "", [("c", f"{len(items)} savol"), ("g", "izohli javoblar")])
            + doc(toc, S, pager((f"chorak{i-1}.html", f"{i-1}-chorak testi") if i > 1 else None, (f"chorak{i+1}.html", f"{i+1}-chorak testi") if i < 4 else None)) + "</main>" + footer())
    write(f"chorak{i}.html", body)


# ---------------- Laboratoriyaga kirish ----------------
def lab_intro_page():
    labs = [x for x in D if x["type"] in ("lab", "amaliy")]
    toc = [("kirish", "Nima uchun kerak"), ("xatolik", "O‘lchash va xatoliklar"), ("grafik", "Jadval va grafik"), ("xavfsizlik", "Xavfsizlik"), ("hisobot", "Hisobot"), ("royxat", "Ishlar ro‘yxati")]
    S = [sec("kirish", 1, "Laboratoriya ishlari nima uchun kerak", '<p>Laboratoriya ishlarida o‘quvchi fizik qonunni o‘zi o‘lchab tekshiradi: gipoteza tuzadi, o‘zgaruvchilarni tanlaydi, o‘lchaydi, natijani jadval va grafikda tahlil qiladi, xulosa chiqaradi. Bu Cambridge IGCSE dasturidagi «Experimental skills and investigations» talablariga mos.</p>' + ul(["<b>Mustaqil o‘zgaruvchi</b> — tajribada biz o‘zgartiradigan kattalik.", "<b>Bog‘liq o‘zgaruvchi</b> — natijada o‘lchanadigan kattalik.", "<b>Nazorat o‘zgaruvchilari</b> — o‘zgarmas saqlanadigan kattaliklar (adolatli sinov)."])),
         sec("xatolik", 2, "O‘lchash va xatoliklar", r'<p>Har qanday o‘lchash noaniqlikka ega. <b>Asbob xatoligi</b> odatda shkala bo‘linma qiymatining yarmiga teng (masalan, termometr bo‘linmasi 1 °C bo‘lsa, ±0,5 °C). Tasodifiy xatolikni kamaytirish uchun o‘lchash bir necha marta takrorlanadi va o‘rtacha olinadi:</p>$$\bar x = \frac{x_1 + x_2 + \dots + x_N}{N},\qquad \Delta x \approx \frac{x_{max} - x_{min}}{2}$$<p>Nisbiy xatolik \(\varepsilon = \Delta x/\bar x\cdot100\%\). Natija \(x = \bar x \pm \Delta x\) ko‘rinishida yoziladi. <b>Tizimli xatolik</b> (masalan, issiqlik yo‘qotilishi) barcha o‘lchashlarni bir tomonga siljitadi; uni takrorlash bilan yo‘qotib bo‘lmaydi — tajriba usulini yaxshilash kerak.</p>'),
         sec("grafik", 3, "Jadval va grafik qurish", ul(["Jadval sarlavhasida kattalik va birligini yozing: «t, °C».", "Mustaqil o‘zgaruvchini gorizontal o‘qqa, bog‘liqni vertikal o‘qqa qo‘ying.", "Masshtabni nuqtalar grafikning kamida yarmini egallaydigan qilib tanlang.", "Nuqtalar orasidan eng yaxshi mos keladigan to‘g‘ri chiziq yoki silliq egri chiziq o‘tkazing (nuqtalarni siniq chiziq bilan tutashtirmang).", "Qiyalikni katta uchburchak bo‘yicha toping: k = Δy/Δx."])),
         sec("xavfsizlik", 4, "Xavfsizlik qoidalari", ul(SAFETY["issiq"] + SAFETY["optika"][:1] + ["Laboratoriyada ovqatlanish va asboblarni ruxsatsiz yoqish taqiqlanadi."])),
         sec("hisobot", 5, "Hisobot tuzilishi va baholash", ul(REPORT, True) + RUBRIC),
         sec("royxat", 6, "Laboratoriya va amaliy ishlar", ul([f'<a href="mavzu{x["n"]}.html">{x["n"]}-dars. {x["t"]}</a>' for x in labs]))]
    body = (head("Laboratoriya ishlariga kirish", "O‘lchash, xatoliklar, grafik, xavfsizlik va hisobot talablari") + header("index.html#laboratoriya") + '<main id="main">'
            + hero([("index.html", "Bosh sahifa"), ("index.html#laboratoriya", "Laboratoriya"), ("", "Kirish")], "Laboratoriya praktikumi", "Laboratoriya ishlariga kirish: o‘lchash va xatoliklar", "O‘lchash, xatolikni baholash, grafik qurish, xavfsizlik va hisobot talablari.", [("c", f"{len(labs)} ta ish"), ("g", "IGCSE: Experimental skills")], read="kirish,xatolik")
            + doc(toc, S, pager(("index.html#laboratoriya", "Laboratoriya"), (f"mavzu{labs[0]['n']}.html", labs[0]["t"]))) + "</main>" + footer())
    write("laboratoriya.html", body)


# ---------------- Darslik haqida ----------------
def annot_page():
    cnt = lambda a, b, t: sum(1 for x in D if a <= x["n"] <= b and x["type"] in t)
    mods = [[f'{ROMAN[r]}. {name}', f"{a}–{b}", str(cnt(a, b, ("dars",))), str(cnt(a, b, ("masala",))), str(cnt(a, b, ("lab", "amaliy"))), str(cnt(a, b, ("nazorat",))), intl] for r, name, a, b, intl in BOBS]
    plan = [[str(x["n"]), f'<a href="mavzu{x["n"]}.html">{x["t"]}</a>', TYPE[x["type"]], x.get("igcse", "") or "—"] for x in D]
    std = table(["Xalqaro talab", "Darslikda qanday aks etadi"], [
        ["<b>Cambridge IGCSE Physics (0625)</b>", "Har bir dars IGCSE bo‘limiga bog‘langan (sahifadagi «IGCSE» belgisi): 1.7 (energiya, ish, quvvat, FIK, energiya manbalari), 2.1–2.2 (zarralar modeli, gazlar, issiqlik xossalari, agregat holatlar), 3.2 (yorug‘lik: qaytish, sinish, linzalar). IGCSE dan kengroq milliy mavzular alohida belgilangan."],
        ["<b>IGCSE «Experimental skills»</b>", "8 ta laboratoriya va amaliy ish: o‘zgaruvchilarni rejalashtirish, o‘lchash, jadval va grafik, xatolikni baholash, xulosa; har biriga virtual (3D) qurilma."],
        ["<b>PISA ilmiy savodxonlik</b>", "Hodisalarni ilmiy tushuntirish (nazariya, tipik xatolar), tadqiqotni loyihalash (laboratoriya), ma’lumotlarni talqin qilish (grafiklar, masalalar)."],
        ["<b>Bloom taksonomiyasi</b>", "Natijalar o‘lchanadigan fe’llar bilan yozilgan; savollar bilish, qo‘llash va tahlil darajalarida."],
        ["<b>Formativ va summativ baholash</b>", "Har darsda o‘z-o‘zini tekshirish testi; bo‘lim (BSB) va chorak (ChSB) summativ baholash sahifalari; chorak boshida diagnostik test."],
        ["<b>Raqamli ta’lim va WCAG 2.1</b>", "Ovozli o‘qish, kun/tun rejimi, klaviatura bilan boshqaruv, formulalar KaTeX/MathML’da, UZ/RU/EN tarjima."],
    ])
    S = [sec("annotatsiya", 1, "Annotatsiya", f'<p>«9-sinf Fizika» — umumiy o‘rta ta’lim maktablarining 9-sinf o‘quvchilari uchun interaktiv ovozli elektron darslik. Tuzilma yangi milliy 9-sinf fizika darsligining {ND} darslik rejasiga mos; mazmun xalqaro talablar (Cambridge IGCSE Physics, PISA) bilan uyg‘unlashtirilgan. Har bir darsda o‘lchanadigan ta’lim natijalari, nazariya, ishlangan misollar, interaktiv model, test, savol va topshiriqlar hamda o‘qituvchi uchun dars rejasi bor.</p>'),
         sec("tuzilma", 2, "Darslik tuzilmasi", table(["Bob", "Darslar", "Yangi mavzu", "Masala", "Laboratoriya", "Nazorat", "Xalqaro moslik"], mods) + f'<p class="muted">Jami {ND} dars (haftasiga 2 soat). Chorak boshlarida diagnostik testlar.</p>'),
         sec("standartlar", 3, "Xalqaro talablarga muvofiqlik", std),
         sec("manbalar", 4, "Manbalar va mualliflik", ul(["Dizayn, sahifa generatori, ovozli o‘qish, 2D simulyatorlar va 3D modellar — «Umumiy fizika» interaktiv darsligi (Meliqo‘ziyev D.J., github.com/Dadaxon82/Umumiy-fizika).", "70 darslik reja va atamalar kartochkalari — «9-Fizika_Loyiham» (Solixonova M.) loyihasidan.", "Chorak kirish testlari va bob nazorat savollari — «9-Fizika_Dialog» va unga o‘xshash talabalar loyihalaridan (tekshirilgan va tahrirlangan).", "Mavzular mazmuni — talabalar loyihalari va xalqaro darsliklar asosida qayta yozilgan.", '<span lang="en">Cambridge IGCSE™ Physics (0625) Syllabus; OpenStax Physics; PhET Interactive Simulations.</span>'])),
         sec("reja", 5, "Tematik reja", table(["№", "Dars", "Turi", "IGCSE"], plan))]
    toc = [("annotatsiya", "Annotatsiya"), ("tuzilma", "Tuzilma"), ("standartlar", "Xalqaro talablar"), ("manbalar", "Manbalar"), ("reja", "Tematik reja")]
    body = (head("Darslik haqida", "Annotatsiya, tuzilma, xalqaro talablarga muvofiqlik va tematik reja") + header("annotatsiya.html") + '<main id="main">'
            + hero([("index.html", "Bosh sahifa"), ("", "Darslik haqida")], "Kirish", "Annotatsiya, tuzilma va xalqaro talablar", "", [("c", f"{ND} dars"), ("", f"{len(BOBS)} bob"), ("g", "Cambridge IGCSE · PISA")], read="annotatsiya")
            + doc(toc, S, pager(None, ("mavzu1.html", "1-dars"))) + "</main>" + footer())
    write("annotatsiya.html", body)


# ---------------- Bosh sahifa ----------------
_IC = '<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
FEAT_IC = {
    "lec": _IC + '<path d="M24 7 41 14.5 24 22 7 14.5Z"/><path d="M7 14.5V19L24 26.5 41 19v-4.5"/><path d="M7 23.5V28L24 35.5 41 28v-4.5"/><path d="M7 32.5V37L24 44.5 41 37v-4.5"/></svg>',
    "lab": _IC + '<path d="M18 6h12M20.5 6v13L9.6 37.4A3.8 3.8 0 0 0 12.9 43h22.2a3.8 3.8 0 0 0 3.3-5.6L27.5 19V6"/><path d="M13.6 31h20.8"/><circle cx="20" cy="36.6" r="1.7" fill="currentColor" stroke="none"/><circle cx="27.6" cy="35" r="1.3" fill="currentColor" stroke="none"/><circle cx="24.4" cy="39.7" r="1.1" fill="currentColor" stroke="none"/></svg>',
    "std": _IC + '<circle cx="24" cy="24" r="18"/><path d="M6 24h36M24 6c5 5 7.5 11 7.5 18S29 37 24 42M24 6c-5 5-7.5 11-7.5 18S19 37 24 42"/></svg>',
    "sim": _IC + '<rect x="4.5" y="7" width="39" height="27" rx="3.5"/><path d="M17 42h14M24 34v8"/><path d="M10 21c2.5 0 3.2-7 6.4-7s3.9 14 7.6 14 4.4-14 7.6-14 3.6 7 6.4 7"/></svg>',
}


def index_page():
    n3d = len(set(glob.glob(os.path.join(OUT, "*-modellari.html"))))
    nsim = len({s for x in D for s in x.get("sim", [])})
    mods = ""
    for r, name, a, b, intl in BOBS:
        cards = "".join(card_link(f"mavzu{x['n']}.html", f"{x['n']}-dars · {TYPE[x['type']]}", x["t"], strip_tags(x.get("goal", "Bo‘lim bo‘yicha test va baholash."))[:110] + "…") for x in D if a <= x["n"] <= b)
        mods += f'<h3 class="mod-h" id="bob{r}" style="margin:1.6rem 0 .8rem">{ROMAN[r]} bob. {name} <span class="muted" style="font-weight:500;font-size:.9rem">· {a}–{b}-darslar · {intl}</span></h3><div class="grid grid-3">{cards}</div>'
    labs = [x for x in D if x["type"] in ("lab", "amaliy")]
    lab_cards = card_link("laboratoriya.html", "Kirish", "O‘lchash, xatoliklar va xavfsizlik", "Laboratoriya ishlaridan oldin o‘qiladi: o‘lchash, grafik, hisobot.")
    lab_cards += "".join(card_link(f"mavzu{x['n']}.html", f"{x['n']}-dars · {TYPE[x['type']]}", x["t"], "3D virtual qurilma bilan" if x.get("lab3d") else "") for x in labs)
    tests = "".join(card_link(f"chorak{i}.html", f"{i}-chorak", f"{i}-chorak kirish testi", "30 savol, izohli javoblar: " + ", ".join(CHORAK[i]["bob"][:2]) + "…") for i in range(1, 5))
    tests += "".join(card_link(f"mavzu{x['n']}.html", f"{x['n']}-dars", x["t"], f"{x['rng'][0]}–{x['rng'][1]}-darslar bo‘yicha") for x in D if x["type"] == "nazorat")
    steps = [("1", "Diagnostika", "Chorak boshida kirish testi: nimani takrorlash kerakligini aniqlaydi."), ("2", "Nazariya", "Asosiy tushunchalar va qonunlar sodda tilda, formulalar va ovozli o‘qish bilan."), ("3", "Interaktiv model", "Parametrni o‘zgartiring, natijani bashorat qiling va 2D/3D modelda tekshiring."), ("4", "Masala", "Ishlangan misollar, tipik xatolar va mustaqil yechish uchun masalalar."), ("5", "Laboratoriya", "O‘lchash, jadval, grafik va xulosa; har bir ishga virtual qurilma."), ("6", "Baholash", "Har darsda o‘z-o‘zini tekshirish; bo‘lim va chorak bo‘yicha summativ testlar.")]
    st = "".join(f'<article class="card"><span class="badge">QADAM {a}</span><h3>{b}</h3><p class="muted">{c}</p></article>' for a, b, c in steps)
    feats = [("lec", "#mavzular", "01", f"{ND} ta dars", f"{len(BOBS)} bob: molekulyar fizika, termodinamika, issiqlik dvigatellari, suyuqlik va qattiq jismlar, optika."),
             ("lab", "#laboratoriya", "02", f"{len(labs)} ta laboratoriya", "Tartib, jadval, hisob va 3D virtual qurilma."),
             ("std", "annotatsiya.html#standartlar", "03", "Xalqaro talablar", "Cambridge IGCSE Physics va PISA ilmiy savodxonlik talablariga moslangan."),
             ("sim", "#mavzular", "04", f"{nsim + n3d} ta model", f"{nsim} ta simulyator va {n3d} ta 3D model, ovozli namoyish bilan.")]
    fc = "".join(f'<a class="card feat" href="{h}"><span class="feat-ic">{FEAT_IC[i]}</span><div class="feat-head"><div class="feat-n">{n}</div><h3>{t}</h3></div><p>{d}</p></a>' for i, h, n, t, d in feats)
    html = head("Bosh sahifa", f"9-sinf Fizika — xalqaro talablar asosidagi interaktiv ovozli elektron darslik: {ND} dars, {len(labs)} laboratoriya, testlar va 3D modellar.", body_cls="home") + header() + f"""<main id="main">
<section class="hero-lab"><div class="hero-photo" aria-hidden="true"><img src="img/hero-lab.webp" alt="" width="882" height="392" fetchpriority="high"></div><div class="container"><div class="eyebrow">9-sinf · Umumiy o‘rta ta’lim · Cambridge IGCSE va PISA talablari asosida</div><h1>Modda, issiqlik va yorug‘lik qonunlarini kuzating, o‘lchang va tushuntiring.</h1></div></section>
<section class="intro"><div class="container"><p class="lead">Molekulalardan issiqlik dvigatellari va linzalargacha — 9-sinf fizika darsligining {ND} darsi bitta interaktiv saytda: har bir dars ovozli o‘qiladi, formulalar so‘z bilan aytiladi, qonunlarni modelda sinab ko‘rish va laboratoriyada o‘lchab tekshirish mumkin.</p>
<div class="grid grid-4 feat-cards">{fc}</div></div></section>
<section id="darslik" class="section"><div class="container"><div class="section-head"><div class="eyebrow">Darslik haqida</div><h2>Annotatsiya, xalqaro talablar va tematik reja</h2><p class="muted">Milliy darslik rejasi xalqaro talablar bilan uyg‘unlashtirilgan.</p></div><div class="grid grid-3">
{card_link("annotatsiya.html", "Kirish", "Annotatsiya va darslik tuzilmasi", "Boblar, darslar turlari va manbalar.")}
{card_link("annotatsiya.html#standartlar", "Standartlar", "Xalqaro talablarga muvofiqlik", "Cambridge IGCSE Physics (0625), PISA, Bloom va raqamli ta’lim talablari.")}
{card_link("annotatsiya.html#reja", "Reja", "Tematik reja", f"{ND} darsning to‘liq ro‘yxati, turlari va IGCSE bo‘limlari.")}
</div></div></section>
<section id="model" class="section"><div class="container"><div class="section-head"><div class="eyebrow">O‘quv modeli</div><h2>Har bir mavzu bo‘yicha olti qadam</h2><p class="muted">Diagnostika, nazariya, model, masala, laboratoriya va baholash bitta o‘quv sikliga birlashtirilgan.</p></div><div class="grid grid-3">{st}</div></div></section>
<section id="mavzular" class="section"><div class="container"><div class="section-head"><div class="eyebrow">Mundarija</div><h2>{ND} dars — {len(BOBS)} bob</h2><p class="muted">Har bir dars sahifasida “Tinglash” tugmasi bor: matn o‘zbekcha ovozda o‘qiladi.</p></div>{mods}</div></section>
<section id="laboratoriya" class="section"><div class="container"><div class="section-head"><div class="eyebrow">Laboratoriya</div><h2>{len(labs)} ta laboratoriya va amaliy ish</h2><p class="muted">Maqsad, jihozlar, tartib, jadval, hisob, nazorat savollari va virtual qurilma.</p></div><div class="grid grid-3">{lab_cards}</div></div></section>
<section id="diagnostika" class="section"><div class="container"><div class="section-head"><div class="eyebrow">Testlar</div><h2>Diagnostika va summativ baholash</h2><p class="muted">Chorak boshidagi kirish testlari hamda bo‘lim (BSB) va chorak (ChSB) nazoratlariga tayyorlanish testlari.</p></div><div class="grid grid-3">{tests}</div></div></section>
<section id="muallif" class="section"><div class="container"><div class="card author-card" style="grid-template-columns:260px minmax(0,1fr)"><img class="author-photo" src="img/muallif.webp" alt="{AUTHOR} — muallif surati" width="293" height="219" loading="lazy" style="aspect-ratio:auto;object-fit:contain"><div class="author-info"><div class="eyebrow">Muallif</div><h2>{AUTHOR}</h2><p class="author-role">Fizika va astronomiya kafedrasi v.v.b. dotsenti, PhD</p><p class="muted">Qo‘qon davlat universiteti, Fizika va astronomiya kafedrasi. «Umumiy fizika» interaktiv elektron darsligi muallifi.</p><p class="muted">Darslikka talabalar loyihalaridan materiallar kiritilgan (<a href="annotatsiya.html#manbalar">manbalar</a>).</p></div></div></div></section>
</main>""" + footer()
    write("index.html", html)


def notfound():
    body = head("Sahifa topilmadi", "Sahifa topilmadi") + header() + '<main id="main">' + hero([("index.html", "Bosh sahifa")], "404", "Sahifa topilmadi", "Havola eskirgan yoki sahifa ko‘chirilgan. Bosh sahifadan kerakli darsni tanlang.") + "</main>" + footer()
    write("404.html", body)


if __name__ == "__main__":
    for f in glob.glob(os.path.join(OUT, "mavzu*.html")) + glob.glob(os.path.join(OUT, "lab[0-9]*.html")):
        os.remove(f)  # eski tuzilmadagi sahifalar
    for d in D:
        lesson_page(d)
    for i in range(1, 5):
        chorak_page(i)
    lab_intro_page()
    annot_page()
    index_page()
    notfound()
    print(f"Tayyor: {ND} dars, 4 chorak testi, index, annotatsiya, laboratoriya, 404")
