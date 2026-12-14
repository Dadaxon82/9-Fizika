"""9-sinf Fizika elektron darsligi sahifalarini generatsiya qilish:  python gen/build.py .
Dizayn va tuzilma: «Umumiy fizika» interaktiv darsligi asosida."""
import os, sys, re
sys.path.insert(0, os.path.dirname(__file__))
from common import *
from mavzular import T as TOPICS, MODULES
from labs import B as LABS
from alifbo import html_to_new

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
NT = len(TOPICS)
MOD = {m: (name, intl) for m, name, intl in MODULES}
ROMAN = ["", "I", "II", "III", "IV", "V", "VI", "VII", "VIII"]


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


def mod_title(m):
    return f"{ROMAN[m]}. {MOD[m][0]}"


def phet_list(items):
    return ul([f'<a href="https://phet.colorado.edu/en/simulations/{slug}" target="_blank" rel="noopener"><span lang="en">{name}</span></a>' for name, slug in items])


INTL_LIT = [
    '<span lang="en">Cambridge IGCSE™ Physics (0625). Syllabus. — Cambridge International Education.</span>',
    '<span lang="en">OECD. PISA 2025 Science Framework. — Paris: OECD Publishing.</span>',
    '<span lang="en">OpenStax. Physics (high school). — Houston: OpenStax, 2020 (ochiq darslik).</span>',
    '<span lang="en">PhET Interactive Simulations. — University of Colorado Boulder (phet.colorado.edu).</span>',
]


# ---------------- Mavzu sahifalari ----------------
def topic_page(L):
    n, m = L["n"], L["mod"]
    labs = [b for b in LABS if b["mavzu"] == n]
    toc = [("maqsad", "Maqsad va natijalar"), ("reja", "Tayanch tushunchalar"), ("nazariya", "Nazariy qism"), ("misol", "Ishlangan misollar"), ("model", "Interaktiv model"), ("xatolar", "Tipik xato tushunchalar"), ("test", "O‘z-o‘zini tekshirish"), ("savollar", "Savol va topshiriqlar"), ("adabiyot", "Adabiyotlar"), ("oqituvchi", "O‘qituvchi uchun")]
    S = [
        sec("maqsad", 1, "Dars maqsadi va kutilayotgan natijalar", f'<p>{L["goal"]}</p><h3>Darsdan so‘ng o‘quvchi:</h3>{ul(L["out"])}<p class="muted">Xalqaro dasturga muvofiqlik: Cambridge IGCSE Physics (0625), <b>{L["igcse"]}</b>-bo‘lim.</p>'),
        sec("reja", 2, "Tayanch tushunchalar", '<div class="chips">' + "".join(f'<span class="chip c">{t}</span>' for t in L["terms"]) + "</div>"),
        sec("nazariya", 3, "Nazariy qism", todo("Mavzu matni, formulalar, rasm va chizmalar shu bo‘limga yoziladi.")),
        sec("misol", 4, "Ishlangan misollar", todo("Kamida ikkita bosqichma-bosqich yechilgan masala: «Berilgan — Formula — Yechish — Javob — Tekshirish».")),
        sec("model", 5, "Interaktiv model", todo("Mavzu bo‘yicha brauzerda ishlaydigan model va ovozli namoyish qo‘shiladi.") + ('<h3>Virtual laboratoriya (PhET, Kolorado universiteti)</h3>' + phet_list(L["phet"]) if L["phet"] else "")),
        sec("xatolar", 6, "Tipik xato tushunchalar", todo("«Noto‘g‘ri tasavvur — to‘g‘ri tushuncha» jadvali.")),
        sec("test", 7, "O‘z-o‘zini tekshirish testi", todo("8–10 ta test savoli, javob va izoh bilan.")),
        sec("savollar", 8, "Savol va topshiriqlar", todo("Bilish, qo‘llash va tahlil darajasidagi savollar hamda uyga vazifa.") + ("<h3>Bog‘liq laboratoriya ishlari</h3>" + ul([f'<a href="lab{b["n"]}.html">{b["n"]}-laboratoriya ishi. {b["title"]}</a>' for b in labs]) if labs else "")),
        sec("adabiyot", 9, "Adabiyotlar va manbalar", ul(INTL_LIT)),
        f'<section class="doc-sec teacher-note" id="oqituvchi"><h2>O‘qituvchi uchun: 45 daqiqalik dars rejasi</h2>{table(["Vaqt", "Bosqich", "Faoliyat"], [["0–5", "Motivatsiya", "Muammoli savol yoki qisqa namoyish, oldingi mavzu bilan bog‘lash"], ["5–20", "Yangi mavzu", "3-bo‘lim: asosiy tushuncha va qonunlar, birliklar"], ["20–30", "Model", "5-bo‘lim: o‘quvchilar avval natijani bashorat qiladi, so‘ng modelda tekshiradi"], ["30–40", "Mustahkamlash", "4-bo‘lim: juftlikda masala yechish"], ["40–45", "Refleksiya", "7-bo‘limdan 2–3 savol, uyga vazifa"]])}</section>',
    ]
    prev = (f"mavzu{n-1}.html", f"{n-1}-mavzu") if n > 1 else ("annotatsiya.html", "Darslik haqida")
    nxt = (f"mavzu{n+1}.html", f"{n+1}-mavzu") if n < NT else ("laboratoriya.html", "Laboratoriya ishlariga kirish")
    chips = [("c", f"{n}-mavzu"), ("v", mod_title(m)), ("a", f"IGCSE {L['igcse']}")] + [("", f"L{b['n']}") for b in labs]
    body = (head(f"{n}-mavzu: {strip_tags(L['title'])}", strip_tags(L["goal"])[:160]) + header("index.html#mavzular") + '<main id="main">'
            + hero([("index.html", "Bosh sahifa"), ("index.html#mavzular", "Mavzular"), ("", f"{n}-mavzu")], f"{n}-mavzu · {mod_title(m)}", L["title"], "", chips, read="maqsad,reja,nazariya")
            + doc(toc, S, pager(prev, nxt)) + "</main>" + footer())
    write(f"mavzu{n}.html", body)


# ---------------- Laboratoriya sahifalari ----------------
SAFETY = {
    "mex": ["Yuk va mayatniklarni ehtiyotkorlik bilan osing; tebranayotgan jism yo‘nalishida turmang.", "Dumalayotgan sharchalarni stoldan tushirib yubormang — ular oyoq ostida sirpanishga sabab bo‘ladi.", "Asboblarni ish tugagach dastlabki holatiga qaytaring."],
    "kvant": ["Bu ish modellashtirish ishi: haqiqiy radioaktiv manba ishlatilmaydi.", "Haqiqiy radioaktiv manbalar faqat o‘qituvchi tomonidan, maxsus qisqich bilan va qisqa vaqt ko‘rsatiladi.", "Natijalarni jadvalga yozing va hisobotga ilova qiling."],
}
REPORT = ["Ish nomi, maqsadi, asbob va jihozlar ro‘yxati", "Qurilma chizmasi va asosiy hisoblash formulasi", "O‘lchash natijalari jadvali (birliklari bilan)", "Hisoblash va xatolikni baholash; natija \\(x=\\bar x\\pm\\Delta x\\) ko‘rinishida", "Grafik (zarur bo‘lsa) va xulosa: gipoteza tasdiqlandimi, xatolik manbalari qaysilar"]
RUBRIC = table(["Mezon", "Ball"], [["Tajribani rejalashtirish va xavfsiz bajarish", "2"], ["O‘lchash va jadvalni to‘g‘ri to‘ldirish", "2"], ["Hisoblash, grafik va xatolikni baholash", "3"], ["Xulosa va natijani baholash", "2"], ["Hisobotning rasmiylashtirilishi", "1"], ["Jami", "10"]])


def lab_page(b):
    n, t = b["n"], TOPICS[b["mavzu"] - 1]
    toc = [("maqsad", "Ishning maqsadi"), ("jihoz", "Asbob va jihozlar"), ("nazariy", "Nazariy asos"), ("tartib", "Bajarish tartibi"), ("jadval", "O‘lchash jadvali"), ("hisob", "Hisoblash va xatolik"), ("savollar", "Nazorat savollari"), ("xavfsizlik", "Xavfsizlik"), ("baho", "Hisobot va baholash")]
    S = [sec("maqsad", 1, "Ishning maqsadi", f'<p>{b["goal"]}</p><h3>Rivojlanadigan tajriba ko‘nikmalari</h3>{ul(b["skill"])}<p class="muted">Nazariy asos: <a href="mavzu{t["n"]}.html">{t["n"]}-mavzu. {t["title"]}</a>. Hajmi: 1 dars soati (45 daqiqa).</p><div class="callout info"><b>Tayyorgarlik</b>Darsdan oldin nazariy asos va bajarish tartibini o‘qing, o‘lchash jadvalini daftarga chizib keling. O‘lchash va xatolik qoidalari: <a href="laboratoriya.html#xatolik">laboratoriya ishlariga kirish</a>.</div>'),
         sec("jihoz", 2, "Asbob va jihozlar", ul(b["equip"])),
         sec("nazariy", 3, "Nazariy asos", todo("Ishga oid qonun va hisoblash formulasi, qurilma chizmasi.")),
         sec("tartib", 4, "Ishni bajarish tartibi", todo("Bosqichma-bosqich ko‘rsatma (fotosurat yoki chizma bilan).")),
         sec("jadval", 5, "O‘lchash natijalari jadvali", todo("Namunaviy o‘lchash jadvali.")),
         sec("hisob", 6, "Natijalarni hisoblash va xatolikni baholash", todo("Namunaviy hisob va xatolikni baholash.")),
         sec("savollar", 7, "Nazorat savollari", todo("4–5 ta nazorat savoli.")),
         sec("xavfsizlik", 8, "Xavfsizlik texnikasi", ul(SAFETY[b["area"]] + ["Laboratoriyada ovqatlanish va asboblarni ruxsatsiz yoqish taqiqlanadi."])),
         sec("baho", 9, "Hisobot va baholash", "<h3>Hisobot tarkibi</h3>" + ul(REPORT, True) + "<h3>Baholash mezonlari (10 ball)</h3>" + RUBRIC)]
    prev = (f"lab{n-1}.html", f"{n-1}-laboratoriya") if n > 1 else ("laboratoriya.html", "Laboratoriyaga kirish")
    nxt = (f"lab{n+1}.html", f"{n+1}-laboratoriya") if n < len(LABS) else ("index.html#mavzular", "Mavzular ro‘yxati")
    chips = [("c", f"L{n}"), ("", "1 dars soati"), ("v", mod_title(t["mod"])), ("a", f"Mavzu: {t['n']}")]
    body = (head(f"{n}-laboratoriya ishi: {strip_tags(b['title'])}", strip_tags(b["goal"])[:160]) + header("index.html#laboratoriya") + '<main id="main">'
            + hero([("index.html", "Bosh sahifa"), ("index.html#laboratoriya", "Laboratoriya"), ("", f"L{n}")], f"{n}-laboratoriya ishi", b["title"], "", chips, read="maqsad,jihoz")
            + doc(toc, S, pager(prev, nxt)) + "</main>" + footer())
    write(f"lab{n}.html", body)


def lab_intro_page():
    toc = [("kirish", "Laboratoriya ishlari nima uchun"), ("xatolik", "O‘lchash va xatoliklar"), ("grafik", "Jadval va grafik"), ("xavfsizlik", "Xavfsizlik qoidalari"), ("hisobot", "Hisobot tuzilishi")]
    S = [sec("kirish", 1, "Laboratoriya ishlari nima uchun kerak", f'<p>Laboratoriya ishlarida o‘quvchi fizik qonunni o‘zi o‘lchab tekshiradi: gipoteza tuzadi, o‘zgaruvchilarni tanlaydi, o‘lchaydi, natijani grafikda tahlil qiladi va xulosa chiqaradi. Bu Cambridge IGCSE dasturidagi «Experimental skills and investigations» talablariga mos keladi.</p>{ul(["Tajribani rejalashtirish: mustaqil, bog‘liq va nazorat o‘zgaruvchilari", "Asboblardan xavfsiz va to‘g‘ri foydalanish", "O‘lchash, jadval va grafik", "Natijani baholash va xulosa"])}'),
         sec("xatolik", 2, "O‘lchash va xatoliklar", todo("Asbob aniqligi, ko‘p marta o‘lchash va o‘rtacha qiymat, absolyut va nisbiy xatolik, natijani yozish qoidasi.")),
         sec("grafik", 3, "Jadval va grafik qurish", todo("Jadval tuzish qoidalari, o‘qlar va masshtab, eng yaxshi to‘g‘ri chiziq, qiyalikni topish.")),
         sec("xavfsizlik", 4, "Xavfsizlik qoidalari", ul(SAFETY["mex"] + ["Elektr asboblarini faqat o‘qituvchi ruxsati bilan yoqing.", "Laboratoriyada ovqatlanish va asboblarni ruxsatsiz yoqish taqiqlanadi."])),
         sec("hisobot", 5, "Hisobot tuzilishi va baholash", ul(REPORT, True) + RUBRIC)]
    body = (head("Laboratoriya ishlariga kirish", "O‘lchash, xatoliklar, grafik, xavfsizlik va hisobot talablari") + header("index.html#laboratoriya") + '<main id="main">'
            + hero([("index.html", "Bosh sahifa"), ("index.html#laboratoriya", "Laboratoriya"), ("", "Kirish")], "Laboratoriya praktikumi", "Laboratoriya ishlariga kirish: o‘lchash va xatoliklar", "Fizik kattaliklarni o‘lchash, xatolikni baholash, grafik qurish, xavfsizlik va hisobot talablari.", [("c", f"{len(LABS)} ta ish"), ("g", "IGCSE: Experimental skills")], read="kirish")
            + doc(toc, S, pager((f"mavzu{NT}.html", f"{NT}-mavzu"), ("lab1.html", "1-laboratoriya ishi"))) + "</main>" + footer())
    write("laboratoriya.html", body)


# ---------------- Darslik haqida ----------------
def annot_page():
    mods = [[mod_title(m), str(sum(1 for t in TOPICS if t["mod"] == m)), str(sum(1 for b in LABS if TOPICS[b["mavzu"] - 1]["mod"] == m)), intl] for m, _, intl in MODULES]
    plan = [[str(t["n"]), f'<a href="mavzu{t["n"]}.html">{t["title"]}</a>', ROMAN[t["mod"]], t["igcse"], ", ".join(f'<a href="lab{b["n"]}.html">L{b["n"]}</a>' for b in LABS if b["mavzu"] == t["n"])] for t in TOPICS]
    std = table(["Xalqaro talab", "Darslikda qanday aks etadi"], [
        ["<b>Cambridge IGCSE Physics (0625)</b>", "Har bir mavzu va modul IGCSE bo‘limiga bog‘langan (sahifadagi «IGCSE» belgisi); mavzular dasturning 1 (harakat, kuch, energiya), 3 (to‘lqinlar), 5 (yadro fizikasi) va 6 (koinot fizikasi) bo‘limlarini qamrab oladi."],
        ["<b>IGCSE «Experimental skills»</b>", "Laboratoriya ishlari: tajribani rejalashtirish, o‘lchash, jadval va grafik, xatolikni baholash, xulosa."],
        ["<b>PISA ilmiy savodxonlik</b>", "Uch kompetensiya: hodisalarni ilmiy tushuntirish; ilmiy tadqiqotni loyihalash va baholash; ma’lumot va dalillarni talqin qilish — misollar, model bilan topshiriqlar va testlarda."],
        ["<b>Bloom taksonomiyasi</b>", "Natijalar o‘lchanadigan fe’llar bilan yozilgan (tushuntiradi, hisoblaydi, quradi, taqqoslaydi, baholaydi); savollar bilish, qo‘llash va tahlil darajalariga ajratiladi."],
        ["<b>Raqamli ta’lim va WCAG 2.1</b>", "Ovozli o‘qish, kun/tun rejimi, klaviatura bilan boshqaruv, formulalar KaTeX/MathML’da, uch tilga tarjima (UZ/RU/EN)."],
    ])
    S = [sec("annotatsiya", 1, "Annotatsiya", '<p>«9-sinf Fizika» — umumiy o‘rta ta’lim maktablarining 9-sinf o‘quvchilari uchun interaktiv ovozli elektron darslik. U milliy o‘quv dasturi mazmunini xalqaro talablar (Cambridge IGCSE Physics, PISA) bilan uyg‘unlashtiradi: har bir mavzuda o‘lchanadigan ta’lim natijalari, ishlangan misollar, brauzerdagi interaktiv model, o‘z-o‘zini tekshirish testi va o‘qituvchi uchun dars rejasi bor.</p>' + todo("Rus va ingliz tilidagi annotatsiya hamda bibliografik ma’lumot qo‘shiladi.")),
         sec("tuzilma", 2, "Darslik tuzilmasi", table(["Modul", "Mavzular", "Laboratoriya", "IGCSE bo‘limi"], mods) + f'<p class="muted">Jami {NT} ta mavzu va {len(LABS)} ta laboratoriya ishi. Taxminiy hajm: haftasiga 2 soat, o‘quv yilida 68 soat (mavzular, laboratoriya, masala yechish va takrorlash darslari).</p>'),
         sec("standartlar", 3, "Xalqaro talablarga muvofiqlik", std),
         sec("reja", 4, "Tematik reja", table(["№", "Mavzu", "Modul", "IGCSE", "Laboratoriya"], plan))]
    toc = [("annotatsiya", "Annotatsiya"), ("tuzilma", "Darslik tuzilmasi"), ("standartlar", "Xalqaro talablar"), ("reja", "Tematik reja")]
    body = (head("Darslik haqida", "Annotatsiya, darslik tuzilmasi, xalqaro talablarga muvofiqlik va tematik reja") + header("annotatsiya.html") + '<main id="main">'
            + hero([("index.html", "Bosh sahifa"), ("", "Darslik haqida")], "Kirish", "Annotatsiya, tuzilma va xalqaro talablar", "", [("c", f"{NT} mavzu"), ("", f"{len(LABS)} laboratoriya"), ("g", "Cambridge IGCSE · PISA")], read="annotatsiya")
            + doc(toc, S, pager(None, ("mavzu1.html", "1-mavzu"))) + "</main>" + footer())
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
    mods = ""
    for m, name, intl in MODULES:
        ts = [t for t in TOPICS if t["mod"] == m]
        cards = "".join(card_link(f"mavzu{t['n']}.html", f"{t['n']}-mavzu", t["title"], strip_tags(t["goal"])[:115] + ("…" if len(t["goal"]) > 115 else "")) for t in ts)
        mods += f'<h3 class="mod-h" style="margin:1.6rem 0 .8rem">{ROMAN[m]}. {name} <span class="muted" style="font-weight:500;font-size:.9rem">· {ts[0]["n"]}–{ts[-1]["n"]}-mavzular · {intl}</span></h3><div class="grid grid-3">{cards}</div>'
    lab_cards = card_link("laboratoriya.html", "Kirish", "O‘lchash, xatoliklar va xavfsizlik", "Laboratoriya ishlaridan oldin o‘qiladi: o‘lchash, grafik, hisobot.")
    lab_cards += "".join(card_link(f"lab{b['n']}.html", f"L{b['n']}", b["title"], f"{MOD[TOPICS[b['mavzu'] - 1]['mod']][0]} · {b['mavzu']}-mavzu · 1 soat") for b in LABS)
    steps = [("1", "Motivatsiya", "Hayotiy muammoli savol yoki qisqa tajriba: o‘quvchi nima bilishini aniqlaydi."), ("2", "Nazariya", "Asosiy tushunchalar va qonunlar sodda tilda, rasm va chizmalar bilan."), ("3", "Interaktiv model", "Parametrni o‘zgartiring, natijani oldindan bashorat qiling va modelda tekshiring."), ("4", "Masala", "Bosqichma-bosqich ishlangan misollar va tipik xatolar tahlili."), ("5", "Laboratoriya", "O‘lchash, jadval, grafik va xulosa — tajriba ko‘nikmalari."), ("6", "O‘z-o‘zini tekshirish", "Test, savol va topshiriqlar: bilish, qo‘llash va tahlil darajalari.")]
    st = "".join(f'<article class="card"><span class="badge">QADAM {a}</span><h3>{b}</h3><p class="muted">{c}</p></article>' for a, b, c in steps)
    feats = [("lec", "#mavzular", "01", f"{NT} ta mavzu", f"{len(MODULES)} ta modul: mexanikadan atom yadrosi va koinotgacha."),
             ("lab", "#laboratoriya", "02", f"{len(LABS)} ta laboratoriya ishi", "Jihozlar, tartib, jadval, xatolik hisobi va hisobot."),
             ("std", "annotatsiya.html#standartlar", "03", "Xalqaro talablar", "Cambridge IGCSE Physics va PISA ilmiy savodxonlik talablariga moslangan."),
             ("sim", "#model", "04", "Interaktiv modellar", "Brauzerdagi modellar va PhET virtual laboratoriyalari, ovozli o‘qish bilan.")]
    fc = "".join(f'<a class="card feat" href="{h}"><span class="feat-ic">{FEAT_IC[i]}</span><div class="feat-head"><div class="feat-n">{n}</div><h3>{t}</h3></div><p>{d}</p></a>' for i, h, n, t, d in feats)
    html = head("Bosh sahifa", f"9-sinf Fizika — maktab o‘quvchilari uchun xalqaro talablar asosidagi interaktiv ovozli elektron darslik: {NT} mavzu, {len(LABS)} laboratoriya ishi.", body_cls="home") + header() + f"""<main id="main">
<section class="hero-lab"><div class="hero-photo" aria-hidden="true"><img src="img/hero-lab.webp" alt="" width="882" height="392" fetchpriority="high"></div><div class="container"><div class="eyebrow">9-sinf · Umumiy o‘rta ta’lim · Cambridge IGCSE va PISA talablari asosida</div><h1>Tabiat qonunlarini kuzating, o‘lchang va tushuntiring.</h1></div></section>
<section class="intro"><div class="container"><p class="lead">Harakat va kuchlardan atom yadrosi va koinotgacha — 9-sinf o‘quvchilari uchun ochiq interaktiv elektron darslik: har bir mavzu ovozli o‘qiladi, formulalar so‘z bilan aytiladi, qonunlarni brauzerdagi modelda sinab ko‘rish va laboratoriyada o‘lchab tekshirish mumkin.</p>
<div class="grid grid-4 feat-cards">{fc}</div></div></section>
<section id="darslik" class="section"><div class="container"><div class="section-head"><div class="eyebrow">Darslik haqida</div><h2>Annotatsiya, xalqaro talablar va tematik reja</h2><p class="muted">Milliy o‘quv dasturi mazmuni xalqaro talablar bilan uyg‘unlashtirilgan.</p></div><div class="grid grid-3">
{card_link("annotatsiya.html", "Kirish", "Annotatsiya va darslik tuzilmasi", "Darslikning maqsadi, modullar, mavzular va laboratoriya ishlari soni.")}
{card_link("annotatsiya.html#standartlar", "Standartlar", "Xalqaro talablarga muvofiqlik", "Cambridge IGCSE Physics (0625), PISA, Bloom taksonomiyasi va raqamli ta’lim talablari.")}
{card_link("annotatsiya.html#reja", "Reja", "Tematik reja", "Barcha mavzular, ularning IGCSE bo‘limlari va bog‘liq laboratoriya ishlari bitta jadvalda.")}
</div></div></section>
<section id="model" class="section"><div class="container"><div class="section-head"><div class="eyebrow">O‘quv modeli</div><h2>Har bir mavzu bo‘yicha olti qadam</h2><p class="muted">Nazariya, interaktiv model, masala va laboratoriya tajribasi bitta o‘quv sikliga birlashtirilgan.</p></div><div class="grid grid-3">{st}</div></div></section>
<section id="mavzular" class="section"><div class="container"><div class="section-head"><div class="eyebrow">Mavzular</div><h2>{NT} ta mavzu — {len(MODULES)} ta modul</h2><p class="muted">Har bir mavzu sahifasida “Tinglash” tugmasi bor: matn o‘zbekcha ovozda o‘qiladi.</p></div>{mods}</div></section>
<section id="laboratoriya" class="section"><div class="container"><div class="section-head"><div class="eyebrow">Laboratoriya ishlari</div><h2>{len(LABS)} ta laboratoriya ishi</h2><p class="muted">Har birida maqsad, asbob-jihozlar, bajarish tartibi, o‘lchash jadvali, xatolik hisobi va nazorat savollari.</p></div><div class="grid grid-3">{lab_cards}</div></div></section>
<section id="muallif" class="section"><div class="container"><div class="card author-card" style="grid-template-columns:260px minmax(0,1fr)"><img class="author-photo" src="img/muallif.webp" alt="{AUTHOR} — muallif surati" width="293" height="219" loading="lazy" style="aspect-ratio:auto;object-fit:contain"><div class="author-info"><div class="eyebrow">Muallif</div><h2>{AUTHOR}</h2><p class="author-role">Fizika va astronomiya kafedrasi v.v.b. dotsenti, PhD</p><p class="muted">Qo‘qon davlat universiteti, Fizika va astronomiya kafedrasi. «Umumiy fizika» interaktiv elektron darsligi muallifi.</p></div></div></div></section>
</main>""" + footer()
    write("index.html", html)


def notfound():
    body = head("Sahifa topilmadi", "Sahifa topilmadi") + header() + '<main id="main">' + hero([("index.html", "Bosh sahifa")], "404", "Sahifa topilmadi", "Havola eskirgan yoki sahifa ko‘chirilgan. Bosh sahifadan kerakli mavzuni tanlang.") + "</main>" + footer()
    write("404.html", body)


if __name__ == "__main__":
    for L in TOPICS:
        topic_page(L)
    for b in LABS:
        lab_page(b)
    lab_intro_page()
    annot_page()
    index_page()
    notfound()
    print(f"Tayyor: {NT} mavzu, {len(LABS)} laboratoriya, index, annotatsiya, laboratoriya, 404")
