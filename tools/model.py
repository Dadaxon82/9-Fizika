"""Blender natijasini (GLB va pishirilgan teksturalar) js/model/lab-1-1.js ga joylaydi: file:// da ham o‘qiladi.
python3 tools/model.py /tmp/bl"""
import base64, io, json, os, shutil, sys
from PIL import Image
S = sys.argv[1]; ILDIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def webp(f, q, w=None):
    im = Image.open(os.path.join(S, f)).convert("RGB"); im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS) if w else im
    b = io.BytesIO(); im.save(b, "WEBP", quality=q, method=6); return "data:image/webp;base64," + base64.b64encode(b.getvalue()).decode()
b64 = lambda f: "data:application/octet-stream;base64," + base64.b64encode(open(os.path.join(S, f), "rb").read()).decode()
M = dict(glb=b64("lab-1-1.glb"), exr=b64("lobby.exr"), pol=webp("pol.png", 82), xona=webp("xona.png", 82), gilam=webp("gilam.png", 88), oqx=webp("tex/chizgich0.png", 90), oqy=webp("tex/chizgich1.png", 90))
d = os.path.join(ILDIZ, "js", "model"); os.makedirs(d, exist_ok=True); shutil.copy(os.path.join(S, "lab-1-1.glb"), d)
with open(os.path.join(d, "lab-1-1.js"), "w") as f: f.write("window.F9M=" + json.dumps(M) + ";\n")
print({k: len(v) // 1024 for k, v in M.items()}, "KB")
