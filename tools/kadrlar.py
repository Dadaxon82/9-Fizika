"""Topshiriq va mavzu rasmlarini 3D sahnalardan tayyorlaydi: python3 tools/kadrlar.py 1.2 1.3 …  → img/t/N-M-D1.webp, img/m/N-M-nom.webp. Ikkinchi natija – ko‘rib chiqish varaqasi."""
import base64, json, subprocess, sys, tempfile
from io import BytesIO
from pathlib import Path
from PIL import Image, ImageDraw
R = Path(__file__).resolve().parent.parent; sys.path[:0] = [str(R / "gen"), str(R / "gen/mavzular")]
import yadro
def bitta(n, faqat=None, d2=False):
    T = yadro.Mavzu(yadro.PAPKA / (n.replace(".", "_") + ".py")); Q = []
    for t in T.MASHQ + T.MASALA:
        par = {k: v for k, v in t.get("_A", {}).items()}; par.update({f"q{i}": v[0] for i, v in enumerate(t["kad"].values(), 1)}); Q.append([t["id"], {**t["sahna"], "par": {**t["sahna"]["par"], **par}}, t["sahna"].get("kp", .55), 640, 360, f"img/t/{T.k}-{t['id']}.webp"])
    for k, v in T.RASM.items(): Q.append([k, v[0], v[1], 1280, 720, f"img/m/{T.k}-{k}.webp"])
    p0 = {**T.LAB["sahna"]["par"], **{p["b"]: p["bosh"] for p in T.LAB["par"]}, "ozim": 0}
    for p in (0, .5, 1): Q.append([f"lab{p}", {**T.LAB["sahna"], "par": p0}, p, 640, 360, None])
    if faqat: Q = [q for q in Q if q[0] in faqat or any(q[0].startswith(f) for f in faqat if f == "lab")]
    f = tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8"); json.dump(Q, f); f.close()
    r = subprocess.run(["node", str(R / "tools/kadrlar.cjs"), f.name, *(["2d"] if d2 else [])], capture_output=True, text=True); xato = [q for q in r.stdout.splitlines() if not q.startswith("{")]; print(n, len(Q), "\n".join(xato), r.stderr[-600:]); K = []
    for q in r.stdout.splitlines():
        if not q.startswith("{"): continue
        o = json.loads(q); a = Image.open(BytesIO(base64.b64decode(o["s"]))).convert("RGB"); u = next(x for x in Q if x[0] == o["n"])
        if u[5] and not d2: (R / u[5]).parent.mkdir(parents=True, exist_ok=True); a.save(R / u[5], quality=80, method=6)
        a.thumbnail((400, 225)); ImageDraw.Draw(a).text((5, 210), o["n"], fill="#ff0", stroke_fill="#000", stroke_width=2); K.append(a)
    w = Image.new("RGB", (4 * 404, 229 * -(-len(K) // 4)), "white")
    for i, a in enumerate(K): w.paste(a, (i % 4 * 404, i // 4 * 229))
    w.save(f"/tmp/k/kk/v-{T.k}{'-2d' if d2 else ''}.jpg", quality=82)
if __name__ == "__main__":
    N = [a for a in sys.argv[1:] if a[0].isdigit()]; F = [a for a in sys.argv[1:] if not a[0].isdigit() and a != "--2d"]
    for n in N: bitta(n, F, "--2d" in sys.argv)
