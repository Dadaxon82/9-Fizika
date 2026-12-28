"""UZ/RU/EN ovoz fayllari (js/ovoz/*.js) — ochiq modellar bilan oldindan yoziladi, brauzerga tayyor mp3 boradi.
Ishlatish: python tools/ovoz.py MODELLAR_PAPKASI [--matn]   (torch, transformers, piper-tts, num2words, lameenc, numpy)
--matn: ovoz yozmaydi, faqat o‘qiladigan matnni chiqaradi (son va belgilar to‘g‘ri aytilishini tekshirish uchun).
Modellar: uz facebook/mms-tts-uzb-script_cyrillic, ru piper ru_RU-dmitri-medium, en piper en_US-ljspeech-high."""
import base64, hashlib, json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "gen/mavzular")]
import topshiriq as T
TIL = ("uz", "ru", "en")

# ---------- O‘qiladigan matnlar ----------
def matnlar():
    D = T.malumot(); F = {t["id"]: [tuple(x[0]) for x in t["ovoz"]] + [tuple(D["oxir"])] for t in D["t"]}
    F["izoh"], joy = [], {}
    def qosh(f, k, u): F.setdefault(f, []); joy[k] = [f, len(F[f])]; F[f].append(tuple(u))
    for k, v in D["izoh"].items(): qosh("izoh", k, v[0])
    for t in D["t"]:
        f = "izoh-" + t["id"]
        for k, n in enumerate(t["nishon"]):
            for i, x in enumerate(n["xato"]): qosh(f, f"{t['id']}.{k}.{i}", x[1])
            for i, x in enumerate(n["yordam"]): qosh(f, f"{t['id']}.{k}.y{i}", x)
        for i, q in enumerate(t.get("sifat", [])): qosh(f, f"{t['id']}.s{i}", q[3])
    tar = {}
    for p in (ROOT / "gen/tarjima").glob("*.tsv"):
        for q in p.read_text(encoding="utf-8").splitlines():
            u = q.split("\t")
            if len(u) == 3: tar[u[0]] = (u[1], u[2])
    F["lab"] = [(m, *tar[m]) for m in re.findall(r"matn: '([^']+)'", (ROOT / "src/ui/namoyish.ts").read_text(encoding="utf-8"))]
    return F, joy

# ---------- Son va belgilarni so‘zga aylantirish ----------
BIR = "nol bir ikki uch to‘rt besh olti yetti sakkiz to‘qqiz".split(); ON = " o‘n yigirma o‘ttiz qirq ellik oltmish yetmish sakson to‘qson".split(" ")
def uz_son(n):
    if n >= 1000: return ((uz_son(n // 1000) + " ") if n >= 2000 else "") + "ming" + (" " + uz_son(n % 1000) if n % 1000 else "")
    if n >= 100: return ((BIR[n // 100] + " ") if n >= 200 else "") + "yuz" + (" " + uz_son(n % 100) if n % 100 else "")
    if n >= 10: return ON[n // 10] + (" " + BIR[n % 10] if n % 10 else "")
    return BIR[n]
TARTIB = {1: "birinchi", 3: "uchinchi", 5: "beshinchi"}
def uz(s):
    s = s.replace("x = 0 va y = 0", "iks nolga teng, igrek ham nolga teng").replace("0,80 m + 0,60 m = 1,40 m", "0,8 qo‘shuv 0,6, jami 1,4 m").replace("2,5 marta", "ikki yarim marta")
    s = re.sub(r"(\d)-qavat", lambda m: TARTIB[int(m[1])] + " qavat", s)
    def son(m):
        a, k = m[1].replace("−", "minus "), (m[2] or "").rstrip("0"); q = ("minus " if "minus" in a else "") + uz_son(int(a.split()[-1]))
        if k: q += " butun " + {1: "o‘ndan ", 2: "yuzdan "}[len(k)] + uz_son(int(k))
        u = {"m": "metr", "km": "kilometr", "cm": "santimetr", "min": "minut"}.get(m[3] or "", ""); return q + (" " + u if u else "") + (m[4].strip() if m[4] else "")
    s = re.sub(r"(−?\d+)(?:,(\d+))?(?: (km|cm|min|m)\b)?( (?:ni|ga|dan|da|gacha)\b)?", son, s)
    for a, b in (("x", "iks"), ("y", "igrek"), ("s", "es"), ("B", "be"), ("b", "be"), ("A", "a")): s = re.sub(rf"\b{a}\b(?![‘’])", b, s)
    return s.replace("iks o‘qi", "iks o‘qi").replace("«", "").replace("»", "")
RU_U = {"м": ("метр", "метра", "метров"), "км": ("километр", "километра", "километров"), "см": ("сантиметр", "сантиметра", "сантиметров"), "мин": ("минута", "минуты", "минут")}
RU_X = [("x = 0 и y = 0", "икс равен нулю и игрек равен нулю"), ("0,80 м + 0,60 м = 1,40 м", "0,8 плюс 0,6 равно 1,4 м"), ("2,5 круга", "два с половиной круга"), ("в 1,0 м от", "в одном метре от"), ("С 1-го до 5-го", "С первого до пятого"), ("с 1-го на 3-й", "с первого на третий"), ("5-й", "пятый"), ("от 12 до 3", "от двенадцати до трёх"), ("От 12 до 3", "От двенадцати до трёх"), ("Разделите 1000 на", "Разделите тысячу на"), ("1000 м", "тысяча метров"), ("проехал 91,31 м", "проехал девяносто одну целую тридцать одну сотую метра")]
def ru(s):
    from num2words import num2words as w
    for a, b in RU_X: s = s.replace(a, b)
    kop = lambda n, f: f[0] if n % 10 == 1 and n % 100 != 11 else f[1] if 2 <= n % 10 <= 4 and not 12 <= n % 100 <= 14 else f[2]
    ayol = lambda n: re.sub(r"один$", "одна", re.sub(r"два$", "две", w(n, lang="ru")))
    def son(m):
        n, k = int(m[2]), (m[3] or "").rstrip("0"); q = "минус " if m[1] else ""
        if k: return q + f"{ayol(n)} {'целая' if n % 10 == 1 and n % 100 != 11 else 'целых'} {ayol(int(k))} " + ({1: ('десятая', 'десятых'), 2: ('сотая', 'сотых')}[len(k)][0 if int(k) % 10 == 1 and int(k) != 11 else 1]) + (" " + RU_U[m[4]][1] if m[4] else "")
        return q + w(n, lang="ru") + (" " + kop(n, RU_U[m[4]]) if m[4] else "")
    s = re.sub(r"(−)?(\d+)(?:,(\d+))?(?: (км|см|мин|м)(?![\w]))?", son, s)
    for a, b in (("x", "икс"), ("y", "игрек"), ("s", "эс"), ("A", "а"), ("B", "бэ"), ("a", "а"), ("b", "бэ")): s = re.sub(rf"\b{a}\b", b, s)
    return s.replace("«", "").replace("»", "")
def en(s):
    from num2words import num2words as w
    s = s.replace("x = 0 and y = 0", "x equals zero and y equals zero").replace("0.80 m + 0.60 m = 1.40 m", "0.8 plus 0.6 equals 1.4 m").replace("“", "").replace("”", "")
    def son(m):
        n, k = int(m[2]), (m[3] or "").rstrip("0"); q = ("minus " if m[1] else "") + w(n).replace(",", "") + (" point " + " ".join(w(int(c)) for c in k) if k else ""); u = {"m": "metre", "km": "kilometre", "cm": "centimetre", "min": "minute"}.get(m[4] or "")
        return q + (" " + u + ("" if m[5] or (n == 1 and not k) else "s") if u else "")
    s = re.sub(r"(−)?(\d+)(?:\.(\d+))?(?: (km|cm|min|m)\b(?= (mark))?)?", son, s)
    return re.sub(r"\b(at|to|from|point|between|From) A\b", r"\1 [[ˈeɪ]]", s)  # aks holda «a» artikli kabi o‘qiladi
SOZ = dict(uz=uz, ru=ru, en=en)
K2 = {"o‘": "ў", "g‘": "ғ", "sh": "ш", "ch": "ч", "yo": "ё", "yu": "ю", "ya": "я", "ye": "е", "ts": "ц", "’": "ъ", "a": "а", "b": "б", "v": "в", "g": "г", "d": "д", "e": "е", "z": "з", "i": "и", "y": "й", "k": "к", "l": "л", "m": "м", "n": "н", "o": "о", "p": "п", "r": "р", "s": "с", "t": "т", "u": "у", "f": "ф", "x": "х", "q": "қ", "h": "ҳ", "j": "ж"}
def kirill(t):
    t, o, i = t.lower(), "", 0
    while i < len(t):
        if t[i:i + 3] == "yo‘": o += "йў"; i += 3
        elif t[i:i + 2] in K2 and t[i:i + 2] != "ts": o += K2[t[i:i + 2]]; i += 2
        elif t[i] == "e" and (i == 0 or not t[i - 1].isalpha()): o += "э"; i += 1
        else: o += K2.get(t[i], t[i]); i += 1
    return o

# ---------- Yozish ----------
def main():
    F, joy = matnlar()
    if "--matn" in sys.argv:
        for i, t in enumerate(TIL):
            for m in dict.fromkeys(u[i] for f in F.values() for u in f):
                q = SOZ[t](m)
                if q != m: print(t, q)
                assert not re.search(r"[\d=+√²Δ|/·°×…−]", q), q
        return
    import lameenc, numpy as np, torch
    from piper import PiperVoice, SynthesisConfig
    from transformers import AutoTokenizer, VitsModel
    P = Path(sys.argv[1]); kesh = P / "kesh"; kesh.mkdir(exist_ok=True); torch.set_num_threads(4)
    N = "facebook/mms-tts-uzb-script_cyrillic"; um, uk = VitsModel.from_pretrained(N), AutoTokenizer.from_pretrained(N); um.speaking_rate, um.noise_scale, um.noise_scale_duration = .9, .3, .3  # nutqni taniydigan model bilan tanlangan: shu sozlamada eng aniq
    pv = dict(ru=PiperVoice.load(P / "ru_RU-dmitri-medium.onnx"), en=PiperVoice.load(P / "en_US-ljspeech-high.onnx")); cf = SynthesisConfig(length_scale=1.08)
    def gap(t, m):
        """Bitta gap: jim joylari kesilgan, balandligi tenglashtirilgan to‘lqin."""
        f = kesh / (hashlib.sha1(f"{t}|{m}|3".encode()).hexdigest() + ".npy")
        if f.exists(): return np.load(f)
        if t == "uz":
            torch.manual_seed(1)
            with torch.no_grad(): a = um(**uk(kirill(m), return_tensors="pt")).waveform[0].numpy()
        else: a = np.concatenate([c.audio_float_array for c in pv[t].synthesize(m, cf)])
        sr = um.config.sampling_rate if t == "uz" else pv[t].config.sample_rate; i = np.flatnonzero(np.abs(a) > .008); a = a[max(0, i[0] - int(.08 * sr)):i[-1] + int(.1 * sr)]; r = np.sqrt(np.mean(a[np.abs(a) > .02] ** 2)); a = a * min(.13 / r, .95 / np.abs(a).max()); np.save(f, a.astype(np.float32)); return a
    out = ROOT / "js/ovoz"; out.mkdir(exist_ok=True)
    for li, t in enumerate(TIL):
        sr = um.config.sampling_rate if t == "uz" else pv[t].config.sample_rate
        for nom, qat in F.items():
            B, C, n = [np.zeros(int(.12 * sr))], [], int(.12 * sr)
            for u in qat:
                b = n
                for g in re.split(r"(?<=[.!?])\s+", SOZ[t](u[li])):
                    a = gap(t, g); z = np.zeros(int(.28 * sr)); B += [a, z]; n += len(a) + len(z)
                C.append([round(b / sr, 2), round((n - int(.12 * sr)) / sr, 2)]); z = np.zeros(int(.25 * sr)); B.append(z); n += len(z)
            e = lameenc.Encoder(); e.set_bit_rate(32); e.set_in_sample_rate(sr); e.set_channels(1); e.set_quality(2); e.silence()
            m = e.encode((np.clip(np.concatenate(B), -1, 1) * 32767).astype(np.int16).tobytes()) + e.flush(); k = f"{nom}.{t}"
            (out / f"{k}.js").write_text(f"(window.F9OV=window.F9OV||{{}})[{json.dumps(k)}]=" + json.dumps(dict(m=base64.b64encode(bytes(m)).decode(), c=C), separators=(",", ":")) + ";\n"); print(k, round(n / sr), "s", len(m) // 1024, "KB", flush=True)
    (out / "izoh.js").write_text("window.F9IZ=" + json.dumps(joy, separators=(",", ":")) + ";\n")


if __name__ == "__main__": main()
