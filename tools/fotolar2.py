"""1.2 dan keyingi mavzular fotosuratlarini kesib, img/foto/*.webp qiladi: python3 tools/fotolar2.py ASL_SURATLAR_PAPKASI. Fayl nomi: <nom>.jpg; ro‘yxat va kesim: gen/mavzular/fotoroyxat.py."""
import sys
from pathlib import Path
from PIL import Image, ImageCms, ImageOps
import io
ILDIZ = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(ILDIZ / "gen/mavzular"))
import fotoroyxat as F
A, OUT, W = Path(sys.argv[1]), ILDIZ / "img/foto", 1280
for n, (x0, y0, x1, y1) in F.KES.items():
    p = A / f"{n}.jpg"
    if not p.exists(): print("ASL FAYL YO‘Q", n); continue
    a = ImageOps.exif_transpose(Image.open(p)); icc = a.info.get("icc_profile")
    if icc and a.mode == "RGB": a = ImageCms.profileToProfile(a, ImageCms.ImageCmsProfile(io.BytesIO(icc)), ImageCms.createProfile("sRGB"))
    a = a.convert("RGB").crop((round(x0 * a.width), round(y0 * a.height), round(x1 * a.width), round(y1 * a.height))); w = min(W, a.width)
    a = a.resize((w, round(w * a.height / a.width)), Image.LANCZOS); a.save(OUT / f"{n}.webp", quality=80, method=6); print(n, a.size)
