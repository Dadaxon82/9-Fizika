"""Masala kartasi, 8 bosqichli yechim, reja bandi va test bloklari (7-Fizika sahifalaridagi tuzilma)."""
import json, random, re, zlib
from common import esc, ul
BOSQICH = ("Berilganlarni yozing", "Nimani topish kerak", "Birliklarni tekshiring (SI)", "Qonun yoki formulani tanlang", "Noma’lumni ifodalang", "Sonlarni birliklari bilan qo‘ying", "Hisoblang va yaxlitlang", "Javobni tekshiring")
STEP7 = ["Qiziqtir", "Taxmin qil", "Bajar", "Kuzat", "Tushuntir", "Xatoni tekshir", "Yangi vaziyatda qo‘lla"]
TUR = {"hisob": "hisoblash", "sifat": "tushuntirish"}
j = lambda o: esc(json.dumps(o, ensure_ascii=False), quote=True)


def son(x, birlik=""):
    t = f"{x:.10g}"
    if "." in t and x == round(x, 1) and birlik in ("m", "km") and x < 10: t = f"{x:.2f}" if birlik == "m" else t
    return (t.replace(".", ",").replace("-", "−") + (" " + birlik if birlik else ""))


def yechim(q, javob):
    b, t, si, f, ifo, qo, tek = (x.replace("‖", "|") for x in q.split("|"))
    st = (b, t, si or "Birliklar mos, o‘tkazish shart emas.", f or "Ta’rifdan foydalanamiz.", ifo or "Formula noma’lumga nisbatan yozilgan.", qo, f"Javob: <b>{javob}</b>", tek)
    ish = [f"Avval nima berilganini va nimani topish kerakligini aniqlang: {t}.", f"Kerakli bog‘lanish: {f or ifo}.", f"Sonlarni qo‘ying: {qo}."]
    return '<ol class="steps8">' + "".join(f"<li><b>{a}.</b> {x}</li>" for a, x in zip(BOSQICH, st)) + "</ol>", ish


def masala(i, m, mid):
    dar, tur, shart, bandlar = m; subs = []
    for k, (l, q, jav, bir, y) in enumerate(bandlar):
        qid = f"{mid}-q{k}"; lab = f"<b>{l})</b> " if l else ""
        if jav is None:
            subs.append(f'<div class="sub" data-model="1"><p id="{qid}">{lab}{q}</p><textarea class="mtext" rows="2" aria-label="Javobingiz" aria-describedby="{qid}"></textarea><details class="sol"><summary>Namuna javob bilan solishtirish</summary><p>{y}</p><div class="ans-row"><button class="secondary" type="button" data-self="ok">Javobim mos</button><button class="secondary" type="button" data-self="re">Qayta o‘ylab ko‘raman</button></div></details></div>'); continue
        s8, hs = yechim(y, son(jav, bir)); aniq = jav == int(jav); ph = f"son va birlik, masalan: 12,5 {bir}" if bir else "faqat son, masalan: 2,5"
        subs.append(f'<div class="sub" data-ans=\'{j([[jav, bir]])}\' data-tol="{0 if aniq else .01}"><p id="{qid}">{lab}{q}</p><div class="ans-row"><input type="text" inputmode="decimal" autocomplete="off" aria-label="Javob" aria-describedby="{qid}" placeholder="{ph}"></div>'
                    f'<div class="ans-row"><button class="primary" type="button" data-check-ans>Tekshirish</button><button class="secondary" type="button" data-hint>Yordam ({len(hs)})</button><span class="u">{"Birlikni ham yozing." if bir else "Faqat sonni yozing."}</span></div><div class="fbk" aria-live="polite" hidden></div>'
                    f'<ol class="hints" hidden>{"".join(f"<li hidden>{x}</li>" for x in hs)}</ol><details class="sol"><summary>Yechish usuli (8 bosqich)</summary>{s8}</details></div>')
    return (f'<article class="mcard" id="{mid}" data-id="{mid}" data-bob="1" data-topic="1.1" data-tur="{tur}" data-daraja="{dar}" data-q=""><div class="mh"><b>{i}-masala</b><span class="chip">{dar}</span><span class="chip v">{TUR[tur]}</span></div><p class="cond">{shart}</p>'
            f'<div class="ans-row mmode"><button class="secondary" type="button" data-mode="self" aria-pressed="true">O‘zim yechaman</button><button class="secondary" type="button" data-mode="learn" aria-pressed="false">Yechish usulini o‘rganaman</button></div>{"".join(subs)}</article>')


def reja(r, k, rid):
    tx, xs, yg = r["tx"], r["xato"], r["yangi"]; o, a = aralash(tx[1], tx[2], rid)
    opts = "".join(f'<label><input type="radio" name="{rid}-tx" value="{i}"> <span>{x}</span></label>' for i, x in enumerate(o))
    p = [f'<p>{r["q"]}</p>', f'<p><b>{tx[0]}</b></p><div class="opt-list">{opts}</div><div class="ans-row"><button class="primary" type="button" data-save-tx>Taxminimni saqlash</button></div><div class="fbk info" hidden aria-live="polite"></div>',
         f'<p>{r["baj"]}</p><p><a class="secondary btn" href="#model3d">3D laboratoriyaga o‘tish →</a></p>', f'<p>{r["kuz"]}</p><textarea class="mtext" rows="2" aria-label="Kuzatuvim" placeholder="Kuzatganingizni qisqa yozing"></textarea>', f'{r["tush"]}<div class="fbk info tx-back" hidden></div>',
         f'<p><b>Fikr:</b> «{xs[0]}»</p><div class="ans-row"><button class="secondary" type="button" data-xato="1">To‘g‘ri</button><button class="secondary" type="button" data-xato="0">Noto‘g‘ri</button></div><div class="fbk" hidden aria-live="polite" data-right="{xs[1]}" data-why="{esc(xs[2], quote=True)}"></div>',
         f'<div class="sub" data-ans=\'{j([[yg[1], yg[2]]])}\' data-tol="0"><p>{yg[0]}</p><div class="ans-row"><input type="text" inputmode="decimal" autocomplete="off" aria-label="Javob" placeholder="{('son va birlik: … ' + yg[2]) if yg[2] else 'faqat son yozing'}"><button class="primary" type="button" data-check-ans>Tekshirish</button></div><div class="fbk" hidden aria-live="polite"></div><details class="sol"><summary>Yechim</summary><p>{yg[3]}</p></details></div>']
    tabs = "".join(f'<button type="button" role="tab" id="{rid}-t{i}" aria-controls="{rid}-p{i}" aria-selected="{"true" if i == 0 else "false"}" tabindex="{0 if i == 0 else -1}">{i + 1}. {n}</button>' for i, n in enumerate(STEP7))
    ps = "".join(f'<div class="step-pane" role="tabpanel" id="{rid}-p{i}" aria-labelledby="{rid}-t{i}"{"" if i == 0 else " hidden"}>{x}</div>' for i, x in enumerate(p))
    return (f'<div class="reja" id="{rid}" data-rid="{rid}" data-tx="{a}" data-txe="{esc(tx[3], quote=True)}"><h3><span class="rid">{k}-band</span>{r["t"]}</h3><div class="steps7" role="tablist" aria-label="O‘rganish qadamlari">{tabs}</div>{ps}'
            f'<div class="step-nav"><button class="secondary" type="button" data-step="-1">← Oldingi qadam</button><button class="primary" type="button" data-step="1">Keyingi qadam →</button></div></div>')


def aralash(o, a, urug):
    r = random.Random(zlib.crc32(urug.encode())); i = list(range(len(o))); r.shuffle(i); return [o[k] for k in i], i.index(a)
def test(T, tid): return [(q, *aralash(o, a, tid + q), ex) for q, o, a, ex in T]
def davo(q, d, tid):
    li = "".join(f'<li class="dv" data-dv="{tid}-SI{i}" data-right="{ok}" data-why="{esc(iz, quote=True)}"><p>«{x}»</p><div class="ans-row"><button class="secondary" type="button" data-dvj="1">Ishonaman</button><button class="secondary" type="button" data-dvj="0">Xato deb bilaman</button></div><div class="fbk" hidden aria-live="polite"></div></li>' for i, (x, ok, iz) in enumerate(d, 1))
    return f'<h3>Javobni baholang</h3><p><b>So‘rov:</b> «{q}»</p><p>Quyidagi uch da’vo namuna sifatida darslik uchun yozilgan. Har birini hisob yoki tajriba bilan tekshirib, qaroringizni belgilang.</p><ol class="dvl">{li}</ol>'
