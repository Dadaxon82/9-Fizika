"""1.1 dan boshqa mavzular ovozi: python tools/ovoz2.py MODELLAR_PAPKASI 1-2 1-3 … [--matn] [--til uz]   Matnlar: gen/ovoz_reja.json (gen/build.py yozadi)."""
import base64, hashlib, json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent; sys.path[:0] = [str(ROOT / "tools"), str(ROOT / "gen")]
from nutq import ayt
K2 = {"o‘": "ў", "g‘": "ғ", "sh": "ш", "ch": "ч", "yo": "ё", "yu": "ю", "ya": "я", "ye": "е", "’": "ъ", "a": "а", "b": "б", "v": "в", "g": "г", "d": "д", "e": "е", "z": "з", "i": "и", "y": "й", "k": "к", "l": "л", "m": "м", "n": "н", "o": "о", "p": "п", "r": "р", "s": "с", "t": "т", "u": "у", "f": "ф", "x": "х", "q": "қ", "h": "ҳ", "j": "ж", "c": "с", "w": "в"}
def kirill(t):
    t, o, i = t.lower(), "", 0
    while i < len(t):
        if t[i:i + 3] == "yo‘": o += "йў"; i += 3
        elif t[i:i + 2] in K2: o += K2[t[i:i + 2]]; i += 2
        elif t[i] == "e" and (i == 0 or not t[i - 1].isalpha()): o += "э"; i += 1
        else: o += K2.get(t[i], t[i]); i += 1
    return o
TIL = ("uz", "ru", "en")
def main():
    A = sys.argv[1:]; P = Path(A[0]); M = [a for a in A if re.fullmatch(r"\d-\d+", a)]; tl = [A[A.index("--til") + 1]] if "--til" in A else TIL; R = json.loads((ROOT / "gen/ovoz_reja.json").read_text(encoding="utf-8")); F = {k: v for k, v in R.items() if any(k.startswith(f"o-{m}-") for m in M)}
    if "--matn" in A:
        for i, t in enumerate(TIL):
            for m in dict.fromkeys(u[i] for f in F.values() for u in f):
                q = ayt(m, i); xato = re.search(r"[\d=+√²³Δ|/·°×−₀-₉α-ωΓμ%<>⁰-⁹{}_]" + ("|[A-Za-z]" if t == "ru" else "|[а-яА-Я]"), q)
                if xato: print("XATO", t, repr(xato[0]), q)
                elif "-v" in A and q != m: print(t, q)
        return
    import lameenc, numpy as np
    kesh = P / "kesh2"; kesh.mkdir(exist_ok=True); out = ROOT / "js/ovoz"
    for t in tl:
        li = TIL.index(t)
        if t == "uz":
            import torch; from transformers import AutoTokenizer, VitsModel
            torch.set_num_threads(2); N = "facebook/mms-tts-uzb-script_cyrillic"; um, uk = VitsModel.from_pretrained(N), AutoTokenizer.from_pretrained(N); um.speaking_rate, um.noise_scale, um.noise_scale_duration = .9, .3, .3; sr = um.config.sampling_rate
        else:
            from piper import PiperVoice, SynthesisConfig
            pv = PiperVoice.load(P / dict(ru="ru_RU-dmitri-medium.onnx", en="en_US-ljspeech-high.onnx")[t]); cf = SynthesisConfig(length_scale=1.08); sr = pv.config.sample_rate
        def gap(m):
            f = kesh / (hashlib.sha1(f"{t}|{m}|3".encode()).hexdigest() + ".npy")
            if f.exists(): return np.load(f).astype(np.float32) / 32767
            if t == "uz":
                torch.manual_seed(1)
                with torch.no_grad(): a = um(**uk(kirill(m), return_tensors="pt")).waveform[0].numpy()
            else: a = np.concatenate([c.audio_float_array for c in pv.synthesize(m, cf)])
            i = np.flatnonzero(np.abs(a) > .008); a = a[max(0, i[0] - int(.08 * sr)):i[-1] + int(.1 * sr)]; r = np.sqrt(np.mean(a[np.abs(a) > .02] ** 2)); a = a * min(.13 / r, .95 / np.abs(a).max()); np.save(f, (a * 32767).astype(np.int16)); return a
        for nom, qat in F.items():
            B, C, n = [np.zeros(int(.12 * sr))], [], int(.12 * sr)
            for u in qat:
                b = n
                for g in re.split(r"(?<=[.!?])\s+", ayt(u[li], li)):
                    a = gap(g); z = np.zeros(int(.28 * sr)); B += [a, z]; n += len(a) + len(z)
                C.append([round(b / sr, 2), round((n - int(.12 * sr)) / sr, 2)]); z = np.zeros(int(.25 * sr)); B.append(z); n += len(z)
            e = lameenc.Encoder(); e.set_bit_rate(24); e.set_in_sample_rate(sr); e.set_channels(1); e.set_quality(2); e.silence(); m = e.encode((np.clip(np.concatenate(B), -1, 1) * 32767).astype(np.int16).tobytes()) + e.flush(); k = f"{nom}.{t}"
            (out / f"{k}.js").write_text(f"(window.F9OV=window.F9OV||{{}})[{json.dumps(k)}]=" + json.dumps(dict(m=base64.b64encode(bytes(m)).decode(), c=C), separators=(",", ":")) + ";\n"); print(k, round(n / sr), "s", len(m) // 1024, "KB", flush=True)
if __name__ == "__main__": main()
