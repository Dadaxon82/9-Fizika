"""Haqiqiy fotosuratlarni kesib, img/foto/*.webp qiladi: python3 tools/fotolar.py ASL_SURATLAR_PAPKASI. Manba va litsenziyalar: gen/mavzular/fotolar.py."""
import sys
from pathlib import Path
from PIL import Image, ImageOps
A, OUT = Path(sys.argv[1]), Path(__file__).resolve().parent.parent / "img/foto"; OUT.mkdir(exist_ok=True)
# nom: (asl fayl, kesim (x0, y0, x1, y1), eni)
F = {
    "navigator": ("Mobiles_Navigationsgeraet_Navigon_im_Einsatz.JPG", (0, 40, 1280, 760), 1280),
    "hodometr": ("KONA_odometer_at_10000km.jpg", (0, 110, 960, 650), 960),
    "iz": ("Contrails_of_KLM_Boeing_747-400_over_Khimki_22-Oct-2011.jpg", (0, 0, 1280, 720), 1280),
    "stadion": ("Clairville_Stadium_athletics_track_-_geograph.org.uk_-_1672615.jpg", (0, 180, 960, 720), 960),
    "ogilby": ("Surveyor's_wheel_in_use.jpg", (240, 170, 1280, 920), 1040),
    "mars": ("Perseverance_Navcam_Image_Marks_Record_Drive_(PIA26812).png", (0, 0, 960, 720), 960),
    "yer": ("The_Earth_seen_from_Apollo_17.jpg", (0, 0, 3000, 3000), 900),
    "yer_nuqta": ("pbd_Pale_Blue_Dot.png", (0, 80, 453, 533), 900),
}
for n, (f, k, w) in F.items():
    a = ImageOps.exif_transpose(Image.open(A / f)).convert("RGB").crop(k); a = a.resize((w, round(w * a.height / a.width)), Image.LANCZOS); a.save(OUT / f"{n}.webp", quality=84, method=6); print(n, a.size)
