"""Tarjima xotirasi: o‘zbekcha asos → (ruscha, inglizcha). Bir matnning turli o‘ramlari (mundarija havolasi, raqamli sarlavha, rasm izohi) bitta asosdan tarjima qilinadi.
Asosda havolalar [ ] bilan yoziladi: [matn] – birinchi <a …>, keyingi [matn] – ikkinchi va h.k."""
import re
from pathlib import Path
RENDER = ' <span class="rang-u">3D render, fotosurat emas.</span>'
QISM = {"mavzu": ("тема", "topic"), "mashq daftari": ("рабочая тетрадь", "workbook"), "masalalar daftari": ("задачник", "problem book")}
ORAM = [(r'(<span class="rid">\d-band</span>)(.*)()', (("-band", "-й пункт"), ("-band", ""))), (r'(<a href="#[^"]*">)(.*)(</a>)', None), (r'(<span class="num">\d+</span>)(.*)()', None), (r"(<span>[A-D]\) )(.*)(</span>)", None), (r"([A-D]\) )(.*)()", None), (r"(\d+\. )(.*)()", None), (r"(<b>\d+\.</b> )(.*)()", None), (r"(<b>[a-d]\)</b> )(.*)()", None), (r"(\d+\.\d+\. )(.*)()", None), (r"()(.*)( — Fizika 9)", (" — Физика 9", " — Physics 9")), (r"(To‘g‘ri javob: <b>[A-D]</b>\. )(.*)()", (("Правильный ответ: ", ""), ("Correct answer: ", ""))), (r"()(.*)(" + re.escape(RENDER) + ")", (' <span class="rang-u">3D-рендер, не фотография.</span>', ' <span class="rang-u">3D render, not a photograph.</span>'))]


def asos(uz):
    """(asos, tiklash) – tiklash(tarjima, i) o‘ramni qaytaradi."""
    m = re.fullmatch(r"(<(?:span|a)[^>]*>)?(\d+\.\d+)[.-] ?(mavzu|mashq daftari|masalalar daftari)(</(?:span|a)>)?", uz)
    if m: return None, lambda t, i: (m[1] or "") + (f"{m[2]}. " + QISM[m[3]][i]) + (m[4] or "")
    for q, almash in ORAM:
        m = re.fullmatch(q, uz, re.S)
        if m:
            ich, tik = asos(m[2])
            def f(t, i, m=m, tik=tik, almash=almash):
                b, o = m[1], m[3]
                if almash and isinstance(almash[0], str): o = almash[i]
                elif almash and "-band" in b: b = re.sub(r"(\d)-band", (r"Пункт \1", r"Part \1")[i], b)
                elif almash: b = re.sub("^To‘g‘ri javob: ", almash[i][0], b)
                return b + tik(t, i) + o
            return ich, f
    A = re.findall(r"<a [^>]*>", uz)
    def g(t, i):
        for a in A: t = t.replace("[", a, 1).replace("]", "</a>", 1)
        return t
    return re.sub(r"</a>", "]", re.sub(r"<a [^>]*>", "[", uz)), g


def oqi(papka):
    d = {}
    for f in sorted(Path(papka).glob("m-*.tsv")):
        for q in f.read_text(encoding="utf-8").split("\n"):
            if q and q[0] != "#": a, r, e = q.split("\t"); d[a] = (r, e)
    return d


LEAD = {"Avval nima berilganini va nimani topish kerakligini aniqlang: ": ("Сначала определите, что дано и что нужно найти: ", "First decide what is given and what you need to find: "), "Kerakli bog‘lanish: ": ("Нужная связь: ", "Relationship you need: "), "Sonlarni qo‘ying: ": ("Подставьте числа: ", "Put in the numbers: "),
 "<b>Berilganlarni yozing.</b> ": ("<b>Запишите, что дано.</b> ", "<b>Write what is given.</b> "), "<b>Nimani topish kerak.</b> ": ("<b>Что нужно найти.</b> ", "<b>What to find.</b> "), "<b>Birliklarni tekshiring (SI).</b> ": ("<b>Проверьте единицы (СИ).</b> ", "<b>Check the units (SI).</b> "), "<b>Qonun yoki formulani tanlang.</b> ": ("<b>Выберите закон или формулу.</b> ", "<b>Choose a law or formula.</b> "), "<b>Noma’lumni ifodalang.</b> ": ("<b>Выразите неизвестное.</b> ", "<b>Express the unknown.</b> "), "<b>Sonlarni birliklari bilan qo‘ying.</b> ": ("<b>Подставьте числа с единицами.</b> ", "<b>Substitute numbers with units.</b> "), "<b>Hisoblang va yaxlitlang.</b> ": ("<b>Вычислите и округлите.</b> ", "<b>Calculate and round.</b> "), "<b>Javobni tekshiring.</b> ": ("<b>Проверьте ответ.</b> ", "<b>Check the answer.</b> "),
 "<b>Kutiladigan javob.</b> ": ("<b>Ожидаемый ответ.</b> ", "<b>Expected answer.</b> "), "<b>Mezon:</b> ": ("<b>Критерий:</b> ", "<b>Criterion:</b> "), "<b>Ko‘p uchraydigan xato:</b> ": ("<b>Частая ошибка:</b> ", "<b>Common error:</b> "), "<b>Yordamchi savol.</b> ": ("<b>Наводящий вопрос.</b> ", "<b>Helper question.</b> "), "Javob: ": ("Ответ: ", "Answer: "), "son va birlik: … ": ("число и единица: … ", "number and unit: … "), "faqat son, masalan: ": ("только число, например: ", "number only, e.g. "), "son va birlik, masalan: ": ("число и единица, например: ", "number and unit, e.g. ")}
RU_BIR = {"km": "км", "m": "м", "cm": "см", "min": "мин", "s": "с", "m/min": "м/мин", "m/s": "м/с"}


def betaraf(uz, i):
    """So‘zsiz matn: EN – o‘nli nuqta, RU – birliklar kirillcha."""
    return re.sub(r"(?<=\d),(?=\d)", ".", uz) if i else re.sub(r"(?<=\d) (km|cm|m/min|m/s|min|m|s)(?![\w²³/])", lambda m: " " + RU_BIR[m[1]], uz)


def tarjima(uz, i, D, neytral, yoq):
    a, tik = asos(uz)
    if a is None: return tik("", i)
    if a in D: return tik(D[a][i], i)
    for l, t in LEAD.items():
        if a.startswith(l): return tik(t[i] + tarjima(a[len(l):], i, D, neytral, yoq), i)
    m = re.fullmatch(r"(.+)\.", a)
    if m and m[1] in D: return tik(D[m[1]][i] + ".", i)
    if neytral(a) or not re.search(r"[^\W\d_Δ]{3,}", re.sub(r"<[^>]+>|\bmin\b", "", a)): return tik(betaraf(a, i), i)
    yoq.add(a); return uz
