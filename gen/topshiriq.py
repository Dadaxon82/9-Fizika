"""Mashq daftari va Masalalar sahifalari hamda ularning ma’lumot fayli (js/topshiriq-1-1.js). Mazmun: gen/mavzular/t1_1.py, izohlar: gen/mavzular/izohlar.py."""
import json
from pathlib import Path
from common import card_link, doc, footer, head, header, hero, sec, ul
import t1_1 as X
from izohlar import IZOH
MAVZU, MASHQ, MASALA = "mavzu-1-1.html", "mashq-1-1.html", "masala-1-1.html"
LUG = {**{f"[{a}]": (f"[{b}]", f"[{c}]") for a, b, c in (("Bosh sahifa", "Главная", "Home"), ("Mavzu bayoni", "Изложение темы", "Topic"), ("Mashq daftari", "Рабочая тетрадь", "Workbook"), ("Masalalar", "Задачи", "Problems"))}, "sqrt(3^2+4^2)": ("sqrt(3^2+4^2)",) * 2}


def L(uz, ru, en):
    """Uch tilli matn: tarjimasi lug‘atga tushadi, sahifaga o‘zbekchasi yoziladi."""
    LUG[uz] = (ru, en); return uz


def yonalish(joriy, n="1.1"):
    k = n.replace(".", "-"); MAVZU, MASHQ, MASALA = (f"{x}-{k}.html" for x in ("mavzu", "mashq", "masala"))
    q = [("index.html", L("Bosh sahifa", "Главная", "Home")), (MAVZU, L("Mavzu bayoni", "Изложение темы", "Topic")), (MASHQ, L("Mashq daftari", "Рабочая тетрадь", "Workbook")), (MASALA, L("Masalalar", "Задачи", "Problems"))]
    b = "".join(f'<li><a href="{h}"{" aria-current=\"page\"" if h == joriy else ""}>{n}</a></li>' for h, n in q)
    return f'<nav class="uchlik" aria-label="{n}"><ul class="container">{b}</ul></nav>'


def karta(t, i, nechta, pap=""):
    d, tu = L(*X.DARAJA[t["daraja"]]), L(*X.TUR[t["tur"]]); bel = lambda b: b[:-1] + f"<sub>{b[-1]}</sub>" if len(b) > 1 and b[-1].isdigit() else b
    kad = "" if "sifat" in t else f'<div class="t-kat"><p class="t-kich">{L("Belgilashlar:", "Обозначения:", "Symbols:")}</p><ul>' + "".join(f"<li><i>{bel(b)}</i> <span>{L(*n)}</span></li>" for b, n in [*((b, v[2]) for b, v in t["kad"].items()), *t["bosh"].items()]) + "</ul></div>"
    graf = '<div class="t-graf"></div>' if "grafik" in t else ""
    mos = "" if "sifat" in t else (f'<details class="t-qurol"><summary>{L("Qoralama va kalkulyator", "Черновик и калькулятор", "Scratchpad and calculator")}</summary><div class="t-kalk"><label>{L("Kalkulyator", "Калькулятор", "Calculator")} <input type="text" autocomplete="off" placeholder="sqrt(3^2+4^2)"></label><output></output></div><canvas class="t-qor" aria-hidden="true"></canvas><button type="button" class="secondary" data-qt>{L("Qoralamani tozalash", "Очистить черновик", "Clear the scratchpad")}</button></details>')
    return f"""<article class="t-karta" id="{t['id']}"><header><span class="t-raq">{i}</span><div><h3>{L(*t['nom'])}</h3><p><span class="chip">{d}</span> <span class="chip v">{tu}</span> <span class="t-id">{t['id']}</span></p></div></header>
<div class="t-ust"><div class="t-sahna"><div class="t-joy"><img src="img/t/{pap}{t['id']}.webp" width="{640 if pap else 960}" height="{360 if pap else 540}" alt="" loading="lazy"><button type="button" class="t-och" data-s="och">{L("<span>3D sahnani ochish</span>", "<span>Открыть 3D-сцену</span>", "<span>Open the 3D scene</span>")}</button></div><p class="t-sub" aria-live="off"></p><div class="t-boshq"></div></div>
<div class="t-shart"><p class="cond">{L(*t['shart'])}</p>{graf}{kad}<p class="t-kich"><b>{L("Model shartlari.", "Условия модели.", "Model assumptions.")}</b> <span>{L(*t['chegara'])}</span></p></div></div>
<div class="t-muh"><noscript><p>JavaScript</p></noscript></div>{mos}</article>"""


def sahifa(fayl, nom, lid, R, qaror, n="1.1"):
    k = n.replace(".", "-"); pap = "" if n == "1.1" else k + "-"; MAVZU, MASHQ, MASALA = (f"{x}-{k}.html" for x in ("mavzu", "mashq", "masala"))
    S = [("tartib", L("Qanday ishlaymiz", "Как работаем", "How it works"), ul([L("Ovozli shartni tinglang va sahnani kuzating. Ovoz javobni aytmaydi.", "Прослушайте условие и посмотрите сцену. Голос не называет ответ.", "Listen to the problem and watch the scene. The voice does not give the answer."), L("Yechimni to‘qqiz bosqichda yozing, keyin «Bajardim, tekshir» tugmasini bosing.", "Запишите решение за девять шагов и нажмите «Готово, проверь».", "Write your solution in nine steps, then press “Done, check it”."), L("Tizim birinchi xato bosqichni ko‘rsatadi. Tuzating va yana tekshiring: to‘g‘ri bosqichlar saqlanib qoladi.", "Система покажет первый ошибочный шаг. Исправьте и проверьте снова: верные шаги сохранятся.", "The system shows the first wrong step. Fix it and check again: correct steps are kept."), L("Formulani o‘zingizga qulay usulda yozing. Fizik jihatdan to‘g‘ri bo‘lsa, boshqa ko‘rinishi ham qabul qilinadi.", "Записывайте формулу удобным способом. Если она физически верна, подойдёт и другой её вид.", "Write the formula in the way that suits you. Any physically correct form is accepted.")], True) + f'<p class="muted">{qaror}</p>')]
    S.append(("ish", nom, "".join(karta(t, i, len(R), pap) for i, t in enumerate(R, 1))))
    S.append(("natija", L("Mening natijalarim", "Мои результаты", "My results"), f'<p class="muted">{L("Natijalar faqat shu qurilmada saqlanadi, hech qayerga yuborilmaydi. Ism so‘ralmaydi.", "Результаты хранятся только на этом устройстве и никуда не отправляются. Имя не спрашивается.", "Results are stored only on this device and are not sent anywhere. No name is asked.")}</p><div id="natijalar"></div>'))
    toc = [(S[0][0], S[0][1])] + [(t["id"], L(*(f"{t['id']}. {x}" for x in t["nom"]))) for t in R] + [(S[2][0], S[2][1])]
    keyin = [(MAVZU, L("Mavzu bayoni", "Изложение темы", "Topic"), L("Nazariya va 3D laboratoriya", "Теория и 3D-лаборатория", "Theory and the 3D laboratory"))] + ([(MASALA, L("Masalalar", "Задачи", "Problems"), L("Yangi vaziyatlar, darajasi oshib boradi", "Новые ситуации, сложность растёт", "New situations of increasing difficulty"))] if fayl == MASHQ else [(MASHQ, L("Mashq daftari", "Рабочая тетрадь", "Workbook"), L("Bosqichma-bosqich mashqlar", "Пошаговые упражнения", "Step-by-step exercises"))])
    pager = '<nav class="t-oxir">' + "".join(card_link(h, n, x, z) for h, x, z in keyin) + "</nav>"
    h = hero([("index.html", "Bosh sahifa"), (MAVZU, L(f"{n}-mavzu", f"Тема {n}", f"Topic {n}")), (None, nom)], n, f"{n}. {nom}", lid, [("c", "9-sinf"), ("g", L(f"{len(R)} ta topshiriq", f"Заданий: {len(R)}", f"{len(R)} tasks")), ("a", L("Har birida 3D sahna", "3D-сцена в каждом", "A 3D scene in each")), ("v", L("Ovozli shart", "Озвученное условие", "Spoken problem"))])
    return head(f"{n}. {nom}", lid).replace("<head>", '<head>', 1) + header("index.html#mavzular") + yonalish(fayl, n) + f'<main id="main">{h}{doc(toc, [sec(i, str(k), t, x) for k, (i, t, x) in enumerate(S, 1)], pager)}</main>' + footer(["js/topshiriq-1-1.data.js" if n == "1.1" else f"js/t/{k}.js", "js/ovoz/izoh.js", "js/topshiriq-1-1.js"], n)


def sahifalar(T=None):
    ovz = L("Ovozlar sun’iy: ochiq ovoz modellari bilan yozilgan. Mashq daftaridagi masalalar bu sahifada takrorlanmaydi.", "Голоса синтезированы открытыми моделями. Задания рабочей тетради здесь не повторяются.", "The voices are synthetic, made with open voice models. Workbook tasks are not repeated on this page.")
    ovm = L("Ovozlar sun’iy: ochiq ovoz modellari bilan yozilgan.", "Голоса синтезированы открытыми моделями.", "The voices are synthetic, made with open voice models.")
    if T: q = T.hamma("daftarlid"); return {f"mashq-{T.k}.html": sahifa(f"mashq-{T.k}.html", L("Mashq daftari", "Рабочая тетрадь", "Workbook"), L(*q[0]), T.MASHQ, ovm, T.n), f"masala-{T.k}.html": sahifa(f"masala-{T.k}.html", L("Masalalar", "Задачи", "Problems"), L(*q[1]), T.MASALA, ovz, T.n)}
    return {MASHQ: sahifa(MASHQ, L("Mashq daftari", "Рабочая тетрадь", "Workbook"), L("Yo‘l va ko‘chishni olti xil vaziyatda bosqichma-bosqich hisoblaysiz.", "Шаг за шагом вычислите путь и перемещение в шести ситуациях.", "Calculate distance and displacement step by step in six situations."), X.MASHQ, ovm),
            MASALA: sahifa(MASALA, L("Masalalar", "Задачи", "Problems"), L("Sakkizta yangi masala: tayanch darajadan ijodiy ishgacha.", "Восемь новых задач: от базового уровня до творческой работы.", "Eight new problems, from basic to creative."), X.MASALA, ovz)}


def malumot():
    """Brauzer uchun ma’lumot: matnlar uch tilda yonma-yon."""
    def bir(t):
        o = dict(id=t["id"], nom=t["nom"], kad={b: list(v) for b, v in t.get("kad", {}).items()}, bosh=t.get("bosh", {}), bog=t.get("bog", []), yangi=[t["yangi"][0], t["yangi"][1]], ovoz=t["ovoz"], bet=MASHQ if t["id"][0] == "D" else MASALA)
        o["nishon"] = [dict(b=n["b"], u=n["u"], mano=n["mano"], xato=n["xato"], yordam=n["yordam"], yechim=n["yechim"]) for n in t.get("nishon", [])]
        for k in ("sifat", "grafik"):
            if k in t: o[k] = t[k]
        return o
    return dict(t=[bir(t) for t in X.MASHQ + X.MASALA], izoh=IZOH, oxir=X.OXIR)


def yoz(out): Path(out, "js/topshiriq-1-1.data.js").write_text("window.F9T=" + json.dumps(malumot(), ensure_ascii=False, separators=(",", ":")) + ";\n", encoding="utf-8")
