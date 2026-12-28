"""Sahifalarni yig‘adi: python3 -W error gen/build.py .   (manba – gen/mavzular, gen/tarjima; natija – *.html, js/til/*.js)"""
import csv, json, os, re, sys
from pathlib import Path
sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.join(os.path.dirname(os.path.abspath(__file__)), "mavzular")]
from common import *
from alifbo import html_to_new, to_new
from i18n import Page, norm
import i18n, tarjimon, masala as Mq, mundarija, m1_1 as M, qoshimcha as Q, topshiriq as Tq, fotolar, sahifa as Sh, yadro
OUT = sys.argv[1] if len(sys.argv) > 1 else "."; GEN = os.path.dirname(os.path.abspath(__file__)); MF = "mavzu-1-1.html"
M.qoy(json.loads(Path(GEN, "nuqtalar.json").read_text(encoding="utf-8")))


def rasm(n, dangasa=True):
    """Fotosurat bo‘lsa manbasi bilan, aks holda «3D render» deb belgilanadi."""
    dan = ' loading="lazy"' if dangasa else ""
    if n in fotolar.FOTO:
        w, b, alt, izoh, mu, sana, (li, lu), manba, uzg, svg = fotolar.FOTO[n]
        ich = f'<svg viewBox="0 0 1600 {round(1600 * b / w)}" aria-hidden="true">{svg}</svg>' if svg else ""; fayl = "img/m1-1/fargona.webp" if n == "fargona" else f"img/foto/{n}.webp"
        return f'<figure class="jr foto"><div class="jr-ich"><img src="{fayl}" width="{w}" height="{b}" alt="{esc(alt)}"{dan}>{ich}</div><figcaption><span>{izoh}</span> <span class="rang-u"><span>{"Gravyura" if n == "ogilby" else "Fotosurat"}: {mu}, {sana}.</span> <a href="{manba}" rel="noopener">Manba</a>, <a href="{lu}" rel="noopener">{li}</a>. <span>O‘zgartirish: {uzg}.</span></span></figcaption></figure>'
    alt, izoh = M.RASMLAR[n]; svg = M.RASM.get(n, "")
    ich = f'<svg viewBox="0 0 1600 900" aria-hidden="true">{svg}</svg>' if svg else ""
    return f'<figure class="jr"><div class="jr-ich"><img src="img/m1-1/{n}.webp" width="1600" height="900" alt="{esc(alt)}"{dan}>{ich}</div><figcaption>{izoh} <span class="rang-u">3D render, fotosurat emas.</span></figcaption></figure>'


def matn(x):
    """@nom – bitta rasm; @a+b – yonma-yon ikkita; & – taqqoslash jadvali."""
    x = re.sub(r"@([a-z_]+)\+([a-z_]+)", lambda m: f'<div class="jr-ikki">{rasm(m[1])}{rasm(m[2])}</div>', x); x = re.sub(r"@([a-z_]+)", lambda m: rasm(m[1]), x)
    return x.replace("</p>&<p>", "</p>" + table(*M.TENGLIK) + "<p>")


det = lambda s, x: f'<details class="sol"><summary>{s}</summary>{x if x.startswith("<") else f"<p>{x}</p>"}</details>'
def yoz(k, izoh, nima, qator=2): return f'<textarea class="mtext" rows="{qator}" data-saq="{k}:{M.ID}" aria-label="{izoh}" placeholder="{nima}"></textarea>'


def mavzu():
    S = []; bo = lambda i, t, x: S.append((i, t, x))
    bo("kirish", "Bugun nimani bilib olaman?", f'{rasm("navigator", False)}<p><b>Muammoli savol.</b> {M.SAVOL} Javobni hozir aytmaymiz. Avval taxminingizni yozing, dars oxirida unga qaytasiz.</p>{yoz("taxmin", "Taxminim", "Menimcha, … chunki …")}<h3>Dars oxirida men:</h3>{ul(M.NATIJA)}<h3>Oldingi bilimni tekshiring</h3>' + "".join(det(a, b) for a, b in M.TASHXIS)
       + f'<h3>Tayanch tushunchalar</h3>{ul([f"<b>{a}</b>: {b}" for a, b in M.TERMIN])}<h3>Asosiy formulalar</h3>' + "".join(f'<div class="formula">{f}</div>' for f in M.FORMULA))
    bo("nazariya", "Nazariya", "".join(f"<h3>{h}</h3>{matn(x)}" for h, x in M.NAZARIYA))
    bo("texno", "Fan-texnika yangiligi: Marsda 45 km yo‘l", matn(M.TEXNO) + "<h3>Bilimlar xaritasi</h3><ol class=\"xar\">" + "".join(f"<li><b>{a}</b><span>{b}</span></li>" for a, b in M.XARITA) + "</ol>")
    bo("model3d", "3D laboratoriya: yo‘l va ko‘chishni o‘lchash", '<p>Laboratoriya ikki qismdan iborat. Avval <b>tizim tajribani o‘zi ko‘rsatadi</b> va har qadamni tushuntiradi. Keyin <b>siz mustaqil bajarasiz</b>: farazni tanlaysiz, asboblarni o‘qiysiz va natijani jadvalga yozasiz.</p><div id="lab11"><p class="muted" style="padding:1rem">Laboratoriya yuklanmoqda…</p></div><noscript><p>Laboratoriya uchun JavaScript kerak. Uni qog‘ozda ham bajarish mumkin: polga ikki o‘q chizing, 0,80 m va 0,60 m bo‘laklarni ruletka bilan o‘lchang.</p></noscript>'
       '<p class="muted">Klaviaturada: Tab tugmasi bilan o‘ting, Enter bilan bosing. Virtual tajriba haqiqiy o‘lchash ko‘nikmasining o‘rnini to‘liq bosmaydi: imkon bo‘lsa, uni ruletka bilan polda ham bajaring.</p>' + f'<h3>Xulosam</h3>{yoz("xulosa", "Tajriba xulosasi", "Dalilim: … Demak, …", 3)}')
    bo("reja", "Reja bandlari (3 ta)", '<p class="muted">Har bandda yetti qadam bor. Taxminingiz saqlanadi va «Tushuntir» qadamida tekshiriladi.</p>' + "".join(Mq.reja(r, k, f"{M.ID.replace('.', '-')}-R{k}") for k, r in enumerate(M.REJA, 1)))
    bo("noaniqlik", "O‘lchash noaniqligi", M.NOANIQ)
    bo("si", "Sun’iy intellekt bilan ishlash", Mq.davo(*M.SI, M.ID) + "<h3>O‘zingiz so‘rab ko‘ring</h3>" + prompt("si-sorov", M.SI_SORA) + "<p>Javobni darslik ta’rifi va o‘z o‘lchovingiz bilan tekshiring. Ismingiz va manzilingizni yozmang.</p>")
    bo("xatolar", "Tipik xatolar", "".join(det(f"«{a}»", f"<p><b>Qarshi misol.</b> {b}</p><p><b>Qayta tekshiring.</b> {c}</p>") for a, b, c in M.XATO))
    bo("test", f"Nazorat testi ({len(M.TEST)} savol)", quiz(Mq.test(M.TEST, M.ID), "f911-q").replace('class="quiz"', f'class="quiz" data-tid="{M.ID}"'))
    bo("blits", "Blits-so‘rov", '<p class="muted">Javobni ovoz chiqarib ayting, keyin ochib solishtiring.</p>' + "".join(det(q, a) for q, a in M.BLITS))
    nm, ps = M.NAMUNA, M.PISA
    bl = "".join(f'<details class="sol"><summary><b>{a}.</b> {q}</summary><p><b>Kutiladigan javob.</b> {jv}</p><p><b>Mezon:</b> {mz}.</p><p><b>Ko‘p uchraydigan xato:</b> {xt}.</p><p><b>Yordamchi savol.</b> {yo}</p></details>' for a, q, jv, mz, xt, yo in M.BLUM)
    st = M.STEAM
    kart = '<div class="t-oxir">' + card_link(Tq.MASHQ, "1.1", "Mashq daftari", "6 ta mashq: ovozli shart, 3D sahna, bosqichma-bosqich tekshiruv") + card_link(Tq.MASALA, "1.1", "Masalalar", "8 ta yangi masala: tayanchdan ijodiygacha") + "</div>"
    bo("masalalar", "Namuna va topshiriqlar", f"<h3>Namuna: izohli yechim</h3><p>{nm[0]}</p>{ul(nm[1], True)}<h3>Mustaqil ish</h3><p>Mashqlar va masalalar alohida sahifalarda. Har birida o‘z 3D sahnasi va yechim daftari bor.</p>{kart}"
       + f'<h3>Olti darajali topshiriqlar</h3><p class="muted">Eslashdan yaratishgacha. Avval javobingizni daftarga yozing, keyin oching.</p>{bl}<h3>Hayotiy vaziyat: {ps[0].lower()}</h3><p class="muted">Muallif savollari. Xalqaro baholash dasturlarining rasmiy savollari emas.</p><p>{ps[1]}</p>{table(*ps[2])}' + "".join(f"<p><b>{i}.</b> {q}</p>{det('Javobni solishtirish', a)}" for i, (q, a) in enumerate(ps[3], 1))
       + f'<h3>Uyda va mahallada</h3><p>{M.HAYOT}</p><h3>STEAM loyihasi: {st["nom"].lower()}</h3><p>{st["shart"]}</p>' + table(["Yo‘nalish", "Nima qilinadi"], [[a, b] for a, b in st["q"]]))
    bo("refleksiya", "Refleksiya va baholash", "<p>Dars boshida yozgan taxminingizni o‘qing. U tasdiqlandimi? Qaysi dalil fikringizni o‘zgartirdi?</p>" + yoz("refleksiya", "Refleksiya", "Avval … deb o‘ylagan edim. Endi bilamanki, …", 3) + "<h3>Keyingi savolim</h3>" + yoz("savol", "Keyingi savolim", "Endi menga … qiziq")
       + "<h3>Ishimni baholayman (8 ball)</h3>" + table(["Mezon", "0 ball", "1 ball", "2 ball"], M.RUBRIKA) + '<p>Ball emas, keyingi qadam muhim. 1 ball olgan mezoningizni tanlang va laboratoriyada bitta o‘lchovni qayta bajaring.</p>')
    bo("adabiyot", "Adabiyotlar", ul(M.ADABIYOT) + '<p class="muted">Fotosuratlar ochiq litsenziyali manbalardan olingan, 3D rasmlar shu darslik uchun yaratilgan. Batafsil: <a href="manbalar.html#rasmlar">rasmlar va litsenziyalar</a>.</p>')
    bo("oqituvchi", "O‘qituvchi uchun", Q.dars() + '<p><a class="secondary btn" href="oqituvchi.html">To‘liq uslubiy qo‘llanma: 20 bosqich, mezonlar, xavfsizlik →</a></p>')
    ss = [sec(i, str(k), t, x) for k, (i, t, x) in enumerate(S, 1)]
    h = hero([("index.html", "Bosh sahifa"), ("index.html#bob1", "1-bob"), (None, M.N)], "1-BOB · " + mundarija.BOBLAR[0]["nom"], f"{M.N}. {M.NOM}", M.LEAD, [("c", "9-sinf"), ("g", "45 daqiqa"), ("a", "3D laboratoriya"), ("v", "10 savolli test")], read=True)
    return head(f"{M.N}. {M.NOM}", M.LEAD) + header("index.html#mavzular") + Tq.yonalish(MF) + f'<main id="main">{h}{doc([(i, t) for i, t, _ in S], ss)}</main>' + footer(["js/model/lab-1-1.js", "js/lab-1-1.js"])


BOSHI = {"mavzu": "mavzu-", "mashq daftari": "mashq-", "masalalar daftari": "masala-"}


def bosh():
    qism = ("mavzu", "mashq daftari", "masalalar daftari"); out = ""
    for b in mundarija.BOBLAR:
        li = ""
        for m in b["mavzular"]:
            ok = m["n"] in mundarija.TAYYOR; f = "mavzu-" + m["n"].replace(".", "-") + ".html"
            u = "".join(f'<li>{f"<a href=\"{f.replace('mavzu-', BOSHI[q])}\">{m["n"]}. {q}</a>" if ok else f"<span>{m["n"]}. {q}</span>"}</li>' for q in qism)
            li += f'<li{" class=\"tayyor\"" if ok else ""}><h4>{m["n"]}. {m["nom"]}</h4><p class="muted">{m["savol"]}</p><ul class="uch">{u}</ul></li>'
        out += f'<section class="bob52" id="bob{b["n"]}"><h3>{b["n"]}-bob. {b["nom"]}</h3><p class="muted"><b>Natija:</b> {b["natija"]} <b>Bob loyihasi:</b> {b["loyiha"]}</p><ul class="mv">{li}</ul></section>'
    n = len(mundarija.TAYYOR); chip = f'<span class="chip a">{Tq.L("Hamma mavzu tayyor", "Все темы готовы", "All topics ready") if n == 52 else Tq.L(f"{n} mavzu tayyor", f"Готово тем: {n}", f"{n} topics ready")}</span>'; izoh = "" if n == 52 else "Uzuq chiziqli yozuvlar hali tayyorlanmoqda."; LQ = "Har raqam ostida uch qism turadi: mavzu, mashq daftari va masalalar daftari. Ko‘k tugma ochiladi."; Tq.L((LQ + " " + izoh).strip(), "Под каждым номером три части: тема, рабочая тетрадь и задачник. Синяя кнопка открывается." + (" Пунктиром отмечены темы, которые ещё готовятся." if izoh else ""), "Each number has three parts: topic, workbook and problems. A blue button opens a page." + (" Dashed items are still being prepared." if izoh else ""))
    body = f"""<section class="hero7"><div class="container boshrasm"><div><span class="eyebrow">9-SINF · FIZIKA · INTERAKTIV 3D DARSLIK</span><h1>Fizika 9. <span class="grad">Hayotdan boshlanadigan fizika</span></h1>
<p class="lead">Har mavzu hayotiy savoldan boshlanadi. Laboratoriyada avval tizim ko‘rsatadi, keyin siz o‘zingiz bajarasiz.</p><div class="actions"><a class="primary btn" href="{MF}">1.1-mavzuni ochish</a><a class="secondary btn" href="{MF}#model3d">3D laboratoriya</a></div>
<div class="chips"><span class="chip c">6 bob</span><span class="chip g">52 mavzu</span>{chip}</div></div><figure><img src="img/m1-1/sinfxona.webp" width="1600" height="900" alt="Laboratoriya gilamida robot-aravacha, chizg‘ichlar va sekundomer"></figure></div></section>
<div class="container" style="padding:2rem 0 3rem"><section class="doc-sec" id="mavzular"><h2>Mavzular</h2><p>Har raqam ostida uch qism turadi: mavzu, mashq daftari va masalalar daftari. Ko‘k tugma ochiladi. {izoh}</p>{out}</section></div>"""
    return head("Hayotdan boshlanadigan fizika", "9-sinf fizika: 6 bob, 52 mavzu, 3D laboratoriya") + header("index.html#mavzular") + f'<main id="main">{body}</main>' + footer()


def oddiy(nom, tavsif, fayl, S):
    h = hero([("index.html", "Bosh sahifa"), (None, nom)], "9-SINF · FIZIKA", nom, tavsif)
    return head(nom, tavsif) + header(fayl) + f'<main id="main">{h}{doc([(i, t) for i, t, _ in S], [sec(i, str(k), t, x) for k, (i, t, x) in enumerate(S, 1)])}</main>' + footer()


def vek(s):
    """Δr⃗ – vektor belgisi: shriftda qo‘shma strelka yo‘q, shuning uchun CSS bilan chiziladi; atribut va SVG ichida oddiy Δr."""
    s = re.sub(r"<svg.*?</svg>|<title.*?</title>|<[^>]+>", lambda m: m[0].replace("Δr⃗", "Δr"), s, flags=re.S)
    return s.replace("Δr⃗", '<i class="vk">Δr</i>')


def alifbo(h):
    """Yangi alifbo: xorijiy nom o‘zgarmaydi, rasm ustidagi o‘zbekcha yorliqlar esa o‘zgaradi."""
    h = html_to_new(h.replace("Caltech", "Calte\u0001h")).replace("Calte\u0001h", "Caltech")
    return re.sub(r"(<text\b[^>]*>)([^<]+)(</text>)", lambda m: m[1] + to_new(m[2]) + m[3], h)


def guruh(f): return "bob1" if re.fullmatch(r"\w+-1-1\.html", f) else "m" + f.split("-", 1)[1][:-5] if f.startswith(("mavzu-", "mashq-", "masala-")) else "umumiy"


def main():
    P = {"index.html": bosh(), MF: mavzu(), "oqituvchi.html": oddiy("O‘qituvchi uchun", "1.1-mavzuni o‘tish tartibi, baholash va xavfsizlik.", "oqituvchi.html", Q.oqituvchi()), "manbalar.html": oddiy("Manbalar va sinovlar", "Ma’lumotlar qayerdan olingan va nimalar tekshirilgan.", "manbalar.html", Q.manbalar()), **Tq.sahifalar()}; Tq.yoz(OUT); OV = {}
    for T in yadro.oqi(): P[Sh.fayl(T)] = Sh.mavzu(T); P.update(Tq.sahifalar(T)); OV.update(Sh.ovoz_reja(T)); Sh.yoz_fayl(T, OUT)
    Path(GEN, "ovoz_reja.json").write_text(json.dumps(OV, ensure_ascii=False), encoding="utf-8")
    B = {}; tar = json.loads(Path(GEN, "tarjima", "umumiy.json").read_text(encoding="utf-8")); oddiy_k = set()
    LUG = {**tarjimon.oqi(f"{GEN}/tarjima"), **Tq.LUG}; yoq = set()
    for f, h in P.items():
        assert "\n\n\n\n" not in h; p = Page(f, h).mark(); g = B.setdefault(guruh(f), {}); g.update({k: (u, k in p.neutral) for k, u in p.units.items()}); Path(os.path.join(OUT, f)).write_text(encoding="utf-8", data=vek(alifbo(p.html()))); oddiy_k.update(k for e in p.soup.select("svg [data-i], title") for k in [e["data-i"]]); oddiy_k.update(z.split(":")[1] for e in p.soup.select("[data-ia]") for z in e["data-ia"].split())
    os.makedirs(f"{OUT}/js/til", exist_ok=True)
    for g, u in B.items():
        for i, l in enumerate(("ru", "en")):
            d = {}
            for k, (uz, n) in u.items():
                d[k] = tar[k][i] if k in tar else tarjimon.tarjima(uz, i, LUG, i18n.is_neutral, yoq)
            d = {k: v.replace("Δr⃗", "Δr") if k in oddiy_k else vek(v) for k, v in d.items()}
            Path(f"{OUT}/js/til/{g}.{l}.js").write_text(encoding="utf-8", data=f'(window.F9D=window.F9D||{{}})["{g}.{l}"]=' + json.dumps(d, ensure_ascii=False, separators=(",", ":")) + ";\n")
    ui = {}
    for f in sorted(x for x in os.listdir(f"{GEN}/tarjima") if x.startswith("ui")):
        for q in Path(GEN, "tarjima", f).read_text(encoding="utf-8").split("\n"):
            q = q.rstrip("\n")
            if q and q[0] != "#": a, b, c = q.split("\t"); ui[a] = (b, c)
    for i, l in enumerate(("ru", "en")): Path(f"{OUT}/js/til/ui.{l}.js").write_text(encoding="utf-8", data=f'(window.F9D=window.F9D||{{}})["ui.{l}"]=' + json.dumps([[a, v[i]] for a, v in ui.items()], ensure_ascii=False, separators=(",", ":")) + ";\n")
    Path("/tmp/yoq.json").write_text(json.dumps(sorted(yoq), ensure_ascii=False, indent=0), encoding="utf-8")
    with open(f"{OUT}/QAMROV.csv", "w", encoding="utf-8-sig", newline="") as fh: w = csv.writer(fh); qj = Q.qamrov(); w.writerow(qj[0]); w.writerows([re.sub(r"<[^>]+>", "", c.replace("</li><li>", "; ")) for c in r] for r in qj[1])
    print(len(P), "sahifa;", sum(map(len, B.values())), "matn birligi; tarjimasiz:", len(yoq))


if __name__ == "__main__": main()
