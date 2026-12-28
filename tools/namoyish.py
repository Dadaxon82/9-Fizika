"""Brauzerdagi namoyish nusxasini tayyorlaydi: python3 tools/namoyish.py [belgila]
Kichik rasmlar sahifa ichiga joylanadi (fayllar soni kamayadi). «belgila» – hozirgi holatni yuborilgan deb yozadi. Tugallanmagan (ovozi yo‘q) mavzular o‘tkaziladi."""
import base64, hashlib, json, os, re, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
A = Path(__file__).resolve().parent.parent; N = A.parent / "namoyish"; R = A.parent / "yigma-nusxa"; H = A.parent / "namoyish-holat.json"
META = '<meta name="claude:search" content="9-sinf fizika uchun o‘zbekcha interaktiv darslik. O‘quvchi mavzuni o‘qiydi, 3D modelda tajriba qiladi, test va masalalar yechadi, javobi birligi bilan tekshiriladi. Elektron darslik, virtual laboratoriya.">'
# Bitta versiyada ko‘pi bilan 512 fayl bo‘ladi, shuning uchun namoyishda ovozlar mavzu bo‘yicha, tarjimalar bob bo‘yicha yig‘iladi, masala ma’lumoti sahifa ichiga yoziladi.
OVOZ = lambda j: j.replace("js/ovoz/${t}.js", r"js/ovoz/${t.replace(/^o-(\d-\d+)-[msli]\./,'h-$1.').replace(/^[DM]\d\./,'h-1-1d.').replace(/^izoh-[DM]\d\./,'h-1-1i.')}.js")
MIME = lambda j: j.replace('type:"audio/mpeg"', 'type:r[0]===26?"audio/webm":"audio/mpeg"')
KESH = A.parent / "opus-kesh"
def opus(f):
    "Versiya hajmi 256 MiB dan oshmasligi uchun namoyishdagi ovoz Opus 12 kbit/s ga siqiladi (ZIP nusxada asl MP3 qoladi)"
    s = f.read_text(encoding="utf-8")
    if '"m":"' not in s: return
    a = s.index('"m":"') + 5; b = s.index('"', a); g = KESH / hashlib.sha1(s[a:b].encode()).hexdigest()
    if not g.exists():
        KESH.mkdir(exist_ok=True)
        with tempfile.TemporaryDirectory() as t:
            Path(t, "a.mp3").write_bytes(base64.b64decode(s[a:b])); subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{t}/a.mp3", "-ar", "16000", "-c:a", "libopus", "-b:a", "12k", "-application", "voip", "-frame_duration", "60", "-map_metadata", "-1", "-fflags", "+bitexact", "-flags:a", "+bitexact", f"{t}/a.webm"], check=True); g.write_bytes(Path(t, "a.webm").read_bytes())
    f.write_text(s[:a] + base64.b64encode(g.read_bytes()).decode() + s[b:], encoding="utf-8")
TIL = lambda j: j.replace("js/til/${n}.js", r"js/til/${n.replace(/^m(\d)-\d+\./,'mb$1.')}.js")
tich = lambda h: re.sub(r'<script defer(?:="")? src="(js/t/[\w-]+\.js)[^"]*"></script>', lambda m: "<script>" + (R / m[1]).read_text(encoding="utf-8").replace("</", "<\\/") + "</script>", h)
ich = lambda h: re.sub(r'src="(img/(?:t|m|foto)/[^"]+\.webp)"', lambda m: 'src="data:image/webp;base64,' + base64.b64encode((R / m[1]).read_bytes()).decode() + '"', h)
if "belgila" not in sys.argv:
    if R.exists(): shutil.rmtree(R)
    shutil.copytree(A, R, ignore=shutil.ignore_patterns("node_modules", "__pycache__"))
    for f in (R / "gen/mavzular/t").glob("[0-9]_*.py"):
        k = f.stem.replace("_", "-")
        if len(list((R / "js/ovoz").glob(f"o-{k}-*"))) < 12:  # ovozi tugamagan mavzu bu safar qo‘shilmaydi
            print("o‘tkazildi:", k); f.unlink()
            for x in [*R.glob(f"*-{k}.html"), *(R / "js").rglob(f"*{k}*")]: x.unlink()
    subprocess.run([sys.executable, "gen/build.py", "."], cwd=R, check=True, stdout=subprocess.DEVNULL)
    with ThreadPoolExecutor(4) as h: list(h.map(opus, [f for f in (R / "js/ovoz").glob("*.??.js")]))
    for f in (R / "js/ovoz").glob("o-*-m.uz.js"):  # 2.2 dan boshlab namoyishda to‘rt ovoz fayli bittaga yig‘iladi (fayllar soni kam bo‘lsin)
        k = f.name[2:-8]
        for l in ("uz", "ru", "en"): (R / f"js/ovoz/h-{k}.{l}.js").write_text(";\n".join((R / f"js/ovoz/o-{k}-{q}.{l}.js").read_text(encoding="utf-8") for q in "msli"), encoding="utf-8")
    for l in ("uz", "ru", "en"):
        for b, o in (("d", ""), ("i", "izoh-")): (R / f"js/ovoz/h-1-1{b}.{l}.js").write_text(";\n".join((R / f"js/ovoz/{o}{q}.{l}.js").read_text(encoding="utf-8") for q in [f"D{i}" for i in range(1, 7)] + [f"M{i}" for i in range(1, 9)]), encoding="utf-8")
    for l in ("ru", "en"):
        for b in "123456":
            q = sorted((R / "js/til").glob(f"m{b}-*.{l}.js"), key=lambda f: int(f.name.split(".")[0].split("-")[1]))
            if q: (R / f"js/til/mb{b}.{l}.js").write_text("".join(f.read_text(encoding="utf-8") for f in q), encoding="utf-8")
    tur = [f for q in ("css", "img/foto", "img/m1-1", "js", "vendor") for f in (R / q).rglob("*") if f.is_file()] + [f for f in (R / "img").glob("*") if f.is_file()] + list(R.glob("*.html"))
    if (R / "img/t").exists(): tur += [f for f in (R / "img/t").glob("1-1-*")]
    for f in tur:
        k = f.relative_to(R)
        if f.suffix == ".glb" or re.match(r"(o-\d-\d+-[msli]|(izoh-)?[DM]\d)\.", f.name) or re.match(r"m\d-\d+\.", f.name) or k.parts[:2] == ("js", "t"): continue
        g = N / k; g.parent.mkdir(parents=True, exist_ok=True)
        if f.suffix == ".html":
            h = f.read_text(encoding="utf-8"); h = tich(h if "-1-1.html" in f.name else ich(h))
            if f.name == "index.html": h = h.replace("<title", META + "\n<title", 1)
            g.write_text(h, encoding="utf-8")
        elif f.name == "f7.js": g.write_text(TIL(f.read_text(encoding="utf-8")), encoding="utf-8")
        elif f.name in ("mavzu-kit.js", "topshiriq-1-1.js", "lab-1-1.js") and k.parts[1] != "model": g.write_text(MIME(OVOZ(f.read_text(encoding="utf-8"))), encoding="utf-8")
        else: shutil.copyfile(f, g)
    kerak = lambda k: not (re.match(r"js/ovoz/(o-\d-\d+-[msli]|(izoh-)?[DM]\d)\.", k) or re.match(r"js/til/m\d-\d+\.", k) or k.startswith("js/t/"))
    for f in [f for f in N.rglob("*") if f.is_file() and not kerak(str(f.relative_to(N)))]: f.unlink()
Y = {str(f.relative_to(N)): hashlib.sha1(f.read_bytes()).hexdigest() for f in sorted(N.rglob("*")) if f.is_file()}
E = json.loads(H.read_text()) if H.exists() else {}
if "belgila" in sys.argv: H.write_text(json.dumps(Y)); print("belgilandi", len(Y)); sys.exit()
q = [k for k in Y if E.get(k) != Y[k]]; print(len(Y), "fayl; yangi:", len(q), "hajm MB:", round(sum((N / k).stat().st_size for k in q) / 1e6, 1)); print("\n".join(q)); print("OLIB TASHLASH:", [k for k in E if k not in Y])
