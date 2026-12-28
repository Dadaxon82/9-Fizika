"""1.1 dan boshqa hamma mavzular sahifasi: mavzu bayoni, mashq daftari, masalalar va ularning ma’lumot fayllari."""
import json, re
from pathlib import Path
from common import card_link, doc, esc, footer, head, header, hero, prompt, quiz, sec, table, ul
import masala as Mq, mundarija, topshiriq as Tq
from izohlar import IZOH
from yadro import uch
import fotoroyxat as FR
from t1_1 import OXIR
LUG = Tq.LUG; YOQ_FOTO = []
BL = {b["n"]: b for b in mundarija.BOBLAR}; MV = {m["n"]: m for b in mundarija.BOBLAR for m in b["mavzular"]}
kal = lambda s: re.sub(r"</a>", "]", re.sub(r"<a [^>]*>", "[", s)); havola = lambda s, a: a and re.sub(r"\[(.+?)\]\((.+?)\)", r'<a href="\2" rel="noopener">\1</a>', s)
def yoz(u): LUG[kal(u[0])] = (kal(u[1]), kal(u[2])); return u[0]
def L(uz, ru=None, en=None):
    u = tuple(havola(x, 1) for x in (uz if ru is None else (uz, ru, en))); yoz(u); yoz(tuple(f"<b>{x}</b>" for x in u)); yoz(tuple(f"«{x}»" for x in u)); return u[0]
def K(q, *a):
    """Qolip (uchlik yoki bitta yozuv) + uchliklar → birikma va uning tarjimasi."""
    q = (q,) * 3 if isinstance(q, str) else q; return L(*(q[i].format(*(x[i] if isinstance(x, tuple) else x for x in a)) for i in range(3)))
det = lambda s, x: f'<details class="sol"><summary>{s}</summary>{x if x.startswith("<") else f"<p>{x}</p>"}</details>'
def yozma(k, tid, izoh, nima, q=2): return f'<textarea class="mtext" rows="{q}" data-saq="{k}:{tid}" aria-label="{izoh}" placeholder="{nima}"></textarea>'
fayl = lambda T, x="mavzu": f"{x}-{T.k}.html"
def yon(T, joriy): return Tq.yonalish(joriy, T.n)


def _manba(f, uz):
    u = lambda x: x if isinstance(x, tuple) else (x,) * 3; F, B, O = ("Fotosurat", "Фото", "Photo"), ("Manba", "Источник", "Source"), ("O‘zgartirish", "Изменения", "Changes")
    Z = [f'<span>{F[i]}: {u(f["mu"])[i]}, {u(f["sana"])[i]}.</span> <a href="{f["manba"]}" rel="noopener">{B[i]}</a>, <a href="{f["lu"]}" rel="noopener">{u(f["li"])[i]}</a>. <span>{O[i]}: {u(uz)[i]}.</span>' for i in range(3)]; yoz(Z); return Z[0]


def rasm(T, n, dangasa=True):
    dan = ' loading="lazy"' if dangasa else ""
    if n in T.RASM:
        S, p, alt, izoh = T.RASM[n][:4]; a, z = uch(alt), uch(izoh)
        return f'<figure class="jr"><div class="jr-ich"><img src="img/m/{T.k}-{n}.webp" width="1280" height="720" alt="{esc(L(*a))}"{dan}></div><figcaption>{L(*z)} <span class="rang-u">3D render, fotosurat emas.</span></figcaption></figure>'
    if n not in FR.FOTO: YOQ_FOTO.append((T.n, n)); return ""
    f = FR.FOTO[n]; a, z = uch(f["alt"]), uch(f["izoh"]); sv = f'<svg viewBox="0 0 1600 {round(1600 * f["b"] / f["w"])}" aria-hidden="true">{f["svg"]}</svg>' if f.get("svg") else ""
    uz = uch(f["uzg"]) if f.get("uzg") else (("kadr kesildi va kichraytirildi, belgilar qo‘shildi", "кадр обрезан и уменьшен, добавлены обозначения", "cropped and resized, labels added") if sv else ("kadr kesildi va kichraytirildi", "кадр обрезан и уменьшен", "cropped and resized"))
    return (f'<figure class="jr foto"><div class="jr-ich"><img src="img/foto/{n}.webp" width="{f["w"]}" height="{f["b"]}" alt="{esc(L(*a))}"{dan}>{sv}</div><figcaption><span>{L(*z)}</span> <span class="rang-u">{_manba(f, uz)}</span></figcaption></figure>')


def matn(T, Q):
    """# sarlavha; @rasm yoki @a+b; | jadval; - ro‘yxat; qolgani – abzas."""
    o, jad, roy = [], [], []
    def tush():
        nonlocal jad, roy
        if jad:
            q = [[c.strip() for c in zip(*[])] for _ in ()]; R = [[tuple(x) for x in zip(*(p.split(" ; ") for p in uch(z)))] for z in jad]; o.append(table([L(*c) for c in R[0]], [[L(*c) for c in r] for r in R[1:]])); jad = []
        if roy: o.append(ul([L(*uch(z)) for z in roy])); roy = []
    for q in Q:
        if q[0] == "|": jad.append(q[1:].strip()); continue
        if q[:2] == "- ": roy.append(q[2:]); continue
        tush()
        if q[0] == "#": o.append(f"<h3>{L(*uch(q[1:].strip()))}</h3>")
        elif q[0] == "@":
            n = [x for x in q[1:].strip().split("+") if x in T.RASM or x in FR.FOTO or rasm(T, x)]; o.append("" if not n else rasm(T, n[0]) if len(n) == 1 else f'<div class="jr-ikki">{rasm(T, n[0])}{rasm(T, n[1])}</div>')
        elif q[0] == "!": o.append(f'<div class="formula">{L(*uch(q[1:].strip()))}</div>')
        else: o.append(f"<p>{L(*uch(q))}</p>")
    tush(); return "".join(o)


def ikki(q):  # «Nom: matn» uchligi → (nom, matn)
    a = [x.split(": ", 1) for x in uch(q)]; assert all(len(x) == 2 for x in a), q; return tuple(x[0] for x in a), tuple(x[1] for x in a)
def tanlov(q):
    """«*a ;; b ;; c» → (variantlar, to‘g‘ri)."""
    V = [tuple(x) for x in zip(*([y.strip() for y in z.split(";;")] for z in uch(q)))]; t = [i for i, v in enumerate(V) if v[0][0] == "*"]; assert len(t) == 1 and all(len(z.split(";;")) == len(V) for z in uch(q)), q; return [L(*(x.lstrip("*") for x in v)) for v in V], t[0]


BLUM = [("Eslash", ("ta’rif, belgi va birlik to‘g‘ri aytilgan", "определение, обозначение и единица названы верно", "the definition, symbol and unit are correct")), ("Tushunish", ("sabab o‘z so‘zi bilan tushuntirilgan", "причина объяснена своими словами", "the reason is explained in the pupil’s own words")), ("Qo‘llash", ("formula, hisob va birlik ko‘rsatilgan", "показаны формула, расчёт и единица", "the formula, calculation and unit are shown")), ("Tahlil", ("xulosa ma’lumotga tayangan", "вывод опирается на данные", "the conclusion is based on data")), ("Baholash", ("ikki tomon mezon bilan solishtirilgan", "стороны сравнены по критерию", "the options are compared against a criterion")), ("Yaratish", ("reja bajariladigan, o‘lchov va chegarasi yozilgan", "план выполним, указаны измерения и ограничения", "the plan is feasible, with measurements and limits stated"))]
MEZON = [(("Faraz va reja", "Гипотеза и план", "Hypothesis and plan"), ("Tekshiriladigan faraz yo‘q", "Нет проверяемой гипотезы", "No testable hypothesis"), ("Faraz bor, nazorat sharti noaniq", "Гипотеза есть, условия контроля неясны", "A hypothesis exists, but the controls are unclear"), ("Faraz va o‘zgaruvchilar aniq", "Гипотеза и переменные ясны", "The hypothesis and variables are clear")), (("O‘lchash", "Измерение", "Measurement"), ("Ma’lumot yo‘q", "Данных нет", "No data"), ("Birlik yoki qayd to‘liq emas", "Единицы или записи неполны", "Units or records are incomplete"), ("O‘lchov, birlik va aniqlik mos", "Измерение, единица и точность согласованы", "Measurement, unit and precision agree")), (("Tahlil", "Анализ", "Analysis"), ("Dalil ishlatilmagan", "Доказательства не использованы", "No evidence used"), ("Natija berilgan, bog‘lanish qisman ochilgan", "Результат дан, связь раскрыта частично", "A result is given; the relationship is partly explained"), ("Jadval yoki grafik bilan bog‘lanish asoslangan", "Связь обоснована таблицей или графиком", "The relationship is justified with a table or graph")), (("Xulosa", "Вывод", "Conclusion"), ("Dalilga zid yoki yo‘q", "Противоречит данным или отсутствует", "Contradicts the evidence or is missing"), ("Natija qayta aytilgan", "Результат просто пересказан", "The result is only restated"), ("Faraz baholangan, cheklov va keyingi qadam ko‘rsatilgan", "Гипотеза оценена, указаны ограничения и следующий шаг", "The hypothesis is evaluated; limits and a next step are given"))]


def reja(T):
    q, B = [], []
    for z in T.D["reja"] + ["---"]:
        if z == "---": B.append(q); q = []
        else: q.append(z)
    o = []
    for k, b in enumerate([b for b in B if b], 1):
        assert len(b) == 13, (T.n, "reja", k, len(b)); g = lambda i: L(*uch(b[i])); v, tg = tanlov(b[3]); jav, _, bir = b[11].partition(" "); xb = uch(b[7])
        o.append(Mq.reja(dict(t=g(0), q=g(1), tx=(g(2), v, tg, g(4)), baj=g(5), kuz=g(6), tush=f"<p>{L(*xb)}</p>", xato=(L(*uch(b[8][1:].strip())), 1 if b[8][0] == "+" else 0, g(9)), yangi=(g(10), float(jav.replace(",", ".").replace("−", "-")), bir, g(12))), k, f"{T.k}-R{k}"))
        yoz(tuple(f"<b>{a}:</b> «{x}»" for a, x in zip(("Fikr", "Мнение", "Claim"), uch(b[8][1:].strip()))))
    return "".join(o)


def dars(T):
    q = [("0–5", ("Qiziqish", "Мотивация", "Engage"), K(("Kirish savoli: «{}» O‘quvchilar taxminini yozadi, javob aytilmaydi.", "Вводный вопрос: «{}» Ученики записывают предположение, ответ не называется.", "Opening question: “{}” Pupils write a prediction; the answer is not given."), T.savol)), ("5–8", ("Oldingi bilim", "Прежние знания", "Prior knowledge"), L("Ikki tashxis savoli og‘zaki so‘raladi.", "Устно задаются два диагностических вопроса.", "Two diagnostic questions are asked orally.")), ("8–15", ("Tushuncha", "Понятие", "Concept"), L("Nazariya bo‘limi. Har rasmga bitta kuzatish savoli beriladi.", "Раздел «Теория». К каждому рисунку даётся один вопрос на наблюдение.", "The theory section. One observation question is asked for each picture.")), ("15–20", ("Tizim ko‘rsatadi", "Показывает система", "The system demonstrates"), L("Laboratoriya namoyishi katta ekranda, ovozi bilan ko‘riladi.", "Показ лаборатории смотрят на большом экране со звуком.", "The laboratory demonstration is watched on a large screen with sound.")), ("20–33", ("O‘quvchi bajaradi", "Работает ученик", "Pupils work"), L("Juftlikda kamida to‘rt xil sharoitda o‘lchanadi, natija jadvalga yoziladi.", "В парах измеряют не менее чем при четырёх условиях и заполняют таблицу.", "In pairs, pupils measure under at least four conditions and fill in the table.")), ("33–40", ("Muhokama va qo‘llash", "Обсуждение и применение", "Discuss and apply"), L("Grafik muhokama qilinadi. Mashq daftaridan bitta mashq, testdan uch savol ishlanadi.", "Обсуждают график. Решают одно упражнение из тетради и три вопроса теста.", "The graph is discussed. One workbook exercise and three test questions are done.")), ("40–45", ("Refleksiya", "Рефлексия", "Reflection"), L("Taxmin bilan natija solishtiriladi, uy ishi beriladi.", "Предположение сравнивают с результатом, задают домашнюю работу.", "The prediction is compared with the result and homework is set."))]
    return f"<h3>{L('45 daqiqalik dars rejasi', 'План урока на 45 минут', 'A 45-minute lesson plan')}</h3>" + table([L("Daqiqa", "Минуты", "Minutes"), L("Bosqich", "Этап", "Stage"), L("Faoliyat", "Деятельность", "Activity")], [[a, L(*b), c] for a, b, c in q]) + f"<h3>{L('Haqiqiy tajriba va xavfsizlik', 'Реальный опыт и безопасность', 'Real experiment and safety')}</h3>" + ul([L(*x) for x in T.hamma("tajriba")]) + f"<h3>{L('Uy vazifasi', 'Домашнее задание', 'Homework')}</h3><p>" + K(("«Uyda va mahallada» topshirig‘i va [Masalalar sahifasidagi 2-masala]({}). Uy manzili so‘ralmaydi.", "Задание «Дома и в махалле» и [задача 2 на странице задач]({}). Домашний адрес не спрашивается.", "The “At home and nearby” task and [problem 2 on the Problems page]({}). No home address is asked."), fayl(T, "masala") + "#M2") + "</p>"


def mavzu(T):
    m = MV[T.n]; b = int(T.n[0]); S = []; T.savol = T.bir("savol"); bo = lambda i, t, x: S.append((i, t, x)); H = lambda k: [L(*u) for u in T.hamma(k)]; juft = lambda k: list(zip(H(k)[::2], H(k)[1::2]))
    tid = T.n; Y = lambda *a, **k: yozma(a[0], tid, *a[1:], **k)
    bo("kirish", "Bugun nimani bilib olaman?", next(filter(None, (rasm(T, n, False) for n in T.D["muqova"][0].split())), "") + "<p>" + K(("<b>Muammoli savol.</b> {} Javobni hozir aytmaymiz. Avval taxminingizni yozing, dars oxirida unga qaytasiz.", "<b>Проблемный вопрос.</b> {} Ответ пока не называем. Сначала запишите предположение, в конце урока вы к нему вернётесь.", "<b>The question.</b> {} We will not give the answer yet. Write your prediction first; you will return to it at the end."), T.savol) + "</p>" + Y("taxmin", "Taxminim", "Menimcha, … chunki …") + f"<h3>Dars oxirida men:</h3>{ul(H('natija'))}<h3>Oldingi bilimni tekshiring</h3>" + "".join(det(q, a) for q, a in juft("tashxis"))
       + f"<h3>Tayanch tushunchalar</h3>{ul([K('<b>{}</b>: {}', *ikki(q)) for q in T.D['termin']])}<h3>Asosiy formulalar</h3>" + "".join(f'<div class="formula">{L(*u)}</div>' for u in T.hamma("formula")))
    bo("nazariya", "Nazariya", matn(T, T.D["nazariya"]))
    bo("texno", L(*uch(T.D["texno"][0])), matn(T, T.D["texno"][1:]) + "<h3>Bilimlar xaritasi</h3><ol class=\"xar\">" + "".join(f"<li><b>{L(*a)}</b><span>{L(*z)}</span></li>" for a, z in map(ikki, T.D["xarita"])) + "</ol>")
    bo("model3d", K(("3D laboratoriya: {}", "3D-лаборатория: {}", "3D laboratory: {}"), T.bir("labnom")), '<p>Laboratoriya ikki qismdan iborat. Avval <b>tizim tajribani o‘zi ko‘rsatadi</b> va har qadamni tushuntiradi. Keyin <b>siz mustaqil bajarasiz</b>: farazni tanlaysiz, asboblarni o‘qiysiz va natijani jadvalga yozasiz.</p><div id="labkit"><p class="muted" style="padding:1rem">Laboratoriya yuklanmoqda…</p></div><noscript><p>Laboratoriya uchun JavaScript kerak.</p></noscript>'
       f'<p class="muted">{L("Virtual tajriba haqiqiy o‘lchash ko‘nikmasining o‘rnini to‘liq bosmaydi: imkon bo‘lsa, uni haqiqiy asboblar bilan ham bajaring.", "Виртуальный опыт не заменяет навык реальных измерений: если есть возможность, повторите его с настоящими приборами.", "A virtual experiment does not fully replace real measuring skills: if you can, repeat it with real instruments.")}</p><p class="muted">{L(*T.bir("tajriba"))}</p>' + f"<h3>Xulosam</h3>{Y('xulosa', 'Tajriba xulosasi', 'Dalilim: … Demak, …', 3)}")
    bo("reja", "Reja bandlari (3 ta)", '<p class="muted">Har bandda yetti qadam bor. Taxminingiz saqlanadi va «Tushuntir» qadamida tekshiriladi.</p>' + reja(T))
    bo("noaniqlik", "O‘lchash noaniqligi", matn(T, T.D["noaniq"]))
    si = T.D["si"]; dv = [(L(*uch(si[i][1:].strip())), 1 if si[i][0] == "+" else 0, L(*uch(si[i + 1]))) for i in range(1, len(si), 2)]; yoz(tuple(f"<b>{a}:</b> «{x}»" for a, x in zip(("So‘rov", "Запрос", "Prompt"), uch(si[0]))))
    bo("si", "Sun’iy intellekt bilan ishlash", Mq.davo(L(*uch(si[0])), dv, tid) + "<h3>O‘zingiz so‘rab ko‘ring</h3>" + prompt("si-sorov", L(*T.bir("sora"))) + f"<p>{L('Javobni darslik ta’rifi va o‘z o‘lchovingiz bilan tekshiring. Ismingiz va manzilingizni yozmang.', 'Проверьте ответ по определению из учебника и своим измерениям. Не пишите имя и адрес.', 'Check the answer against the textbook definition and your own measurements. Do not write your name or address.')}</p>")
    x = H("xato"); bo("xatolar", "Tipik xatolar", "".join(det(f"«{x[i]}»", "<p>" + K(("<b>Qarshi misol.</b> {}", "<b>Контрпример.</b> {}", "<b>Counterexample.</b> {}"), uch(T.D["xato"][i + 1])) + "</p><p>" + K(("<b>Qayta tekshiring.</b> {}", "<b>Проверьте ещё раз.</b> {}", "<b>Check again.</b> {}"), uch(T.D["xato"][i + 2])) + "</p>") for i in range(0, len(x), 3)))
    q = T.D["test"]; assert len(q) == 30, (T.n, "test", len(q)); ts = [(L(*uch(q[i])), *tanlov(q[i + 1]), L(*uch(q[i + 2]))) for i in range(0, 30, 3)]
    bo("test", "Nazorat testi (10 savol)", quiz(Mq.test(ts, tid), f"f9{T.k}-q").replace('class="quiz"', f'class="quiz" data-tid="{tid}"'))
    bo("blits", "Blits-so‘rov", '<p class="muted">Javobni ovoz chiqarib ayting, keyin ochib solishtiring.</p>' + "".join(det(a, z) for a, z in juft("blits")))
    bq = T.D["blum"]; assert len(bq) == 24, (T.n, "blum", len(bq)); bl = ""
    for i, (nom, mz) in enumerate(BLUM):
        s4 = [uch(z) for z in bq[4 * i:4 * i + 4]]; nm = {"Eslash": ("Eslash", "Запоминание", "Remember"), "Tushunish": ("Tushunish", "Понимание", "Understand"), "Qo‘llash": ("Qo‘llash", "Применение", "Apply"), "Tahlil": ("Tahlil", "Анализ", "Analyse"), "Baholash": ("Baholash", "Оценка", "Evaluate"), "Yaratish": ("Yaratish", "Создание", "Create")}[nom]
        bl += f"<details class=\"sol\"><summary>{K('<b>{}.</b> {}', nm, s4[0])}</summary><p>{K(('<b>Kutiladigan javob.</b> {}', '<b>Ожидаемый ответ.</b> {}', '<b>Expected answer.</b> {}'), s4[1])}</p><p>{K(('<b>Mezon:</b> {}.', '<b>Критерий:</b> {}.', '<b>Criterion:</b> {}.'), mz)}</p><p>{K(('<b>Ko‘p uchraydigan xato:</b> {}', '<b>Частая ошибка:</b> {}', '<b>Common error:</b> {}'), s4[2])}</p><p>{K(('<b>Yordamchi savol.</b> {}', '<b>Наводящий вопрос.</b> {}', '<b>Helper question.</b> {}'), s4[3])}</p></details>"
    ps = T.D["pisa"]; pj = [z for z in ps if z[0] == "|"]; pq = [z for z in ps[2:] if z[0] != "|"]; st = T.D["steam"]; nam = T.D["namuna"]
    kart = '<div class="t-oxir">' + card_link(fayl(T, "mashq"), T.n, "Mashq daftari", L(f"{len(T.MASHQ)} ta mashq: ovozli shart, 3D sahna, bosqichma-bosqich tekshiruv", f"Упражнений: {len(T.MASHQ)}. Озвученное условие, 3D-сцена, пошаговая проверка", f"{len(T.MASHQ)} exercises: spoken problem, 3D scene, step-by-step checking")) + card_link(fayl(T, "masala"), T.n, "Masalalar", L(f"{len(T.MASALA)} ta yangi masala: tayanchdan ijodiygacha", f"Новых задач: {len(T.MASALA)}. От базовых до творческих", f"{len(T.MASALA)} new problems, from basic to creative")) + "</div>"
    bo("masalalar", "Namuna va topshiriqlar", f"<h3>Namuna: izohli yechim</h3><p>{L(*uch(nam[0]))}</p>{ul([K('<b>{}:</b> {}', *ikki(z)) for z in nam[1:]], True)}<h3>Mustaqil ish</h3><p>Mashqlar va masalalar alohida sahifalarda. Har birida o‘z 3D sahnasi va yechim daftari bor.</p>{kart}"
       + f'<h3>Olti darajali topshiriqlar</h3><p class="muted">Eslashdan yaratishgacha. Avval javobingizni daftarga yozing, keyin oching.</p>{bl}<h3>{K(("Hayotiy vaziyat: {}", "Жизненная ситуация: {}", "Real-life situation: {}"), uch(ps[0]))}</h3><p class="muted">Muallif savollari. Xalqaro baholash dasturlarining rasmiy savollari emas.</p><p>{L(*uch(ps[1]))}</p>{matn(T, pj)}' + "".join(f"<p><b>{i // 2 + 1}.</b> {L(*uch(pq[i]))}</p>{det('Javobni solishtirish', L(*uch(pq[i + 1])))}" for i in range(0, len(pq), 2))
       + f"<h3>Uyda va mahallada</h3><p>{L(*T.bir('hayot'))}</p><h3>{K(('STEAM loyihasi: {}', 'STEAM-проект: {}', 'STEAM project: {}'), uch(st[0]))}</h3><p>{L(*uch(st[1]))}</p>" + table(["Yo‘nalish", "Nima qilinadi"], [[L(*a), L(*z)] for a, z in map(ikki, st[2:])]))
    bo("refleksiya", "Refleksiya va baholash", "<p>Dars boshida yozgan taxminingizni o‘qing. U tasdiqlandimi? Qaysi dalil fikringizni o‘zgartirdi?</p>" + Y("refleksiya", "Refleksiya", "Avval … deb o‘ylagan edim. Endi bilamanki, …", 3) + "<h3>Keyingi savolim</h3>" + Y("savol", "Keyingi savolim", "Endi menga … qiziq")
       + "<h3>Ishimni baholayman (8 ball)</h3>" + table(["Mezon", "0 ball", "1 ball", "2 ball"], [[L(*c) for c in r] for r in MEZON]) + '<p>Ball emas, keyingi qadam muhim. 1 ball olgan mezoningizni tanlang va laboratoriyada bitta o‘lchovni qayta bajaring.</p>')
    bo("adabiyot", "Adabiyotlar", ul(H("manba")) + '<p class="muted">Fotosuratlar ochiq litsenziyali manbalardan olingan, 3D rasmlar shu darslik uchun yaratilgan. Batafsil: <a href="manbalar.html#rasmlar">rasmlar va litsenziyalar</a>.</p>')
    bo("oqituvchi", "O‘qituvchi uchun", dars(T) + '<p><a class="secondary btn" href="oqituvchi.html">To‘liq uslubiy qo‘llanma: 20 bosqich, mezonlar, xavfsizlik →</a></p>')
    nom = L(m["nom"], *uch(T.D["nom"][0])[1:]) if "nom" in T.D else m["nom"]; ss = [sec(i, str(k), t, x) for k, (i, t, x) in enumerate(S, 1)]; ld = L(*T.bir("lead")); yoz((f"{b}-bob", f"Глава {b}", f"Chapter {b}"))
    h = hero([("index.html", "Bosh sahifa"), (f"index.html#bob{b}", f"{b}-bob"), (None, T.n)], f"{b}-BOB · " + BL[b]["nom"], f"{T.n}. {nom}", ld, [("c", "9-sinf"), ("g", "45 daqiqa"), ("a", "3D laboratoriya"), ("v", "10 savolli test")], read=True)
    return head(f"{T.n}. {nom}", ld) + header("index.html#mavzular") + yon(T, fayl(T)) + f'<main id="main">{h}{doc([(i, t) for i, t, _ in S], ss, keyingi(T))}</main>' + footer([f"js/t/{T.k}-lab.js", "js/mavzu-kit.js"], T.n)


def keyingi(T):
    """Oldingi va keyingi tayyor mavzuga havola."""
    q = [n for n in MV if n in mundarija.TAYYOR]; i = q.index(T.n); o = ""
    for k, s in ((i - 1, ("Oldingi mavzu", "Предыдущая тема", "Previous topic")), (i + 1, ("Keyingi mavzu", "Следующая тема", "Next topic"))):
        if 0 <= k < len(q): o += card_link(f"mavzu-{q[k].replace('.', '-')}.html", q[k], L(*s), MV[q[k]]["nom"])
    return f'<nav class="t-oxir">{o}</nav>' if o else ""


def malumot(T):
    def bir(t):
        o = dict(id=t["id"], nom=t["nom"], kad={b: list(v) for b, v in t["kad"].items()}, bosh=t["bosh"], bog=t["bog"], yangi=list(t["yangi"]), ovoz=t["ovoz"], bet=fayl(T, "mashq" if t["id"][0] == "D" else "masala"), sahna=t["sahna"], nishon=[{k: v for k, v in n.items() if k[0] != "_"} for n in t["nishon"]], ov=T.ov[t["id"]])
        for k in ("sifat", "grafik", "asos"):
            if t.get(k): o[k] = t[k]
        return o
    return dict(mv=T.n, iz=T.iz, t=[bir(t) for t in T.MASHQ + T.MASALA], izoh=IZOH, oxir=OXIR, bir="")


def ovoz_reja(T):
    """Qaysi gap qaysi ovoz faylida: {fayl: [uchlik…]} va izoh kalitlari. Fayllar: o-N-M-m (mashq), -s (masala), -l (laboratoriya), -i (izoh)."""
    F = {}; T.ov = {}; T.iz = {}; p = f"o-{T.k}-"; bor = {}
    for t in T.MASHQ + T.MASALA:
        f = p + ("m" if t["id"][0] == "D" else "s"); q = F.setdefault(f, []); T.ov[t["id"]] = [f, len(q)]; q.extend([tuple(x[0]) for x in t["ovoz"]] + [tuple(OXIR)])
    def qosh(k, u):
        q = F.setdefault(p + "i", []); u = tuple(u)
        if u not in bor: bor[u] = len(q); q.append(u)
        T.iz[k] = [p + "i", bor[u]]
    for t in T.MASHQ + T.MASALA:
        for k, n in enumerate(t["nishon"]):
            for i, x in enumerate(n["xato"]): qosh(f"{t['id']}.{k}.{i}", x[1])
            qosh(f"{t['id']}.{k}.y0", ("Avval nima berilganini va nimani topish kerakligini aniqlang.", "Сначала определите, что дано и что нужно найти.", "First decide what is given and what you need to find.")); qosh(f"{t['id']}.{k}.y1", n["yordam"][0] if len(n["yordam"]) == 2 else n["yordam"][1]); qosh(f"{t['id']}.{k}.y2", ("Formula ekranda ko‘rsatildi. Endi undan noma’lumni ifodalang.", "Формула показана на экране. Теперь выразите из неё неизвестное.", "The formula is on the screen. Now isolate the unknown."))
            if len(n["yordam"]) == 2:
                b = [v[2] for v in t["kad"].values()]; n["yordam"].insert(0, tuple(f"{a}: {t['bosh'][n['b']][i] if n['b'] in t['bosh'] else ''}. {z}: {', '.join(x[i] for x in b)}." for i, (a, z) in enumerate((("Topish kerak", "Berilgan"), ("Найти", "Дано"), ("To find", "Given")))))
        for i, s in enumerate(t.get("sifat", [])): qosh(f"{t['id']}.s{i}", s[2 + 1])
    F[p + "l"] = [tuple(uch(q["m"])) for q in T.LAB["nam"]]; return F


def u3(o):
    """LAB lug‘atidagi «uz // ru // en» yozuvlarini uchlikka aylantiradi."""
    if isinstance(o, str): return list(uch(o)) if " // " in o else o
    if isinstance(o, dict): return {k: (v if k in ("sahna", "f", "b", "u") else u3(v)) for k, v in o.items()}
    return [u3(x) for x in o] if isinstance(o, (list, tuple)) else o


def malumot_lab(T):
    D = u3(T.LAB); D.update(mv=T.n, ov=f"o-{T.k}-l", sahna=T.LAB["sahna"])
    for q in D["nam"]:
        for k in ("s", "m"): assert len(q[k]) == 3
    return D


def yoz_fayl(T, out):
    P = Path(out, "js/t"); P.mkdir(exist_ok=True); J = lambda o: json.dumps(o, ensure_ascii=False, separators=(",", ":")); (P / f"{T.k}.js").write_text(f"window.F9T={J(malumot(T))};\n", encoding="utf-8"); (P / f"{T.k}-lab.js").write_text(f"window.F9LB={J(malumot_lab(T))};\n", encoding="utf-8")
