# Fizika 9: yangi avlod darsligi, 52 mavzu

Holat: **foydalanuvchi ko‘rib chiqishi uchun tayyor.** 6 bob, 52 mavzu; har mavzuda uch sahifa: mavzu bayoni, mashq daftari, masalalar. O‘qituvchi uchun alohida `oqituvchi.html`.

## Ochish
`index.html` faylini Chrome yoki Edge brauzerida oching. Internet kerak emas.

## Qayta yig‘ish
1. `npm install`
2. `pip install bpy beautifulsoup4` (`bpy` faqat rasm va modelni qayta yasash uchun)
3. `npm run build` (tur tekshiruvi, fizika sinovlari, laboratoriya, sahifalar)
4. Brauzer sinovi: `CHROME=/yo‘l/chrome node tools/sinov.cjs 2d`, keyin `3d`; 1.1 topshiriqlari: `node tools/sinov-topshiriq.cjs 2d uz` (yoki `3d`, `ru`, `en`; playwright kerak); 1.2 dan keyingi mavzu: `node tools/sinov2.cjs 2-5 3d`
5. Matn o‘zgarsa, ovozlar: `python tools/ovoz.py MODELLAR_PAPKASI` (avval `--matn` bilan o‘qilishini tekshiring); 1.2 dan keyingi mavzular uchun `tools/ovoz2.py`
6. Yangi fotosurat: `gen/mavzular/fotoroyxat.py` ga yozing, `python3 tools/fotolar2.py ASL_SURATLAR_PAPKASI`, keyin mavzu matnida `@nom`

## Papkalar
- `gen/`: mavzu matni, masalalar, tarjimalar. `gen/mavzular/m1_1.py` 1.1-mavzu, `t1_1.py` 14 ta topshiriq, `izohlar.py` xato izohlari, `fotolar.py` fotosuratlar manbasi. `gen/mavzular/t/N_M.py` qolgan 51 mavzu (matn, topshiriqlar, sahnalar), `fotoroyxat.py` ularning fotosuratlari.
- `src/masala`: yechim tekshirgichi, muharrir va topshiriq sahnalari; `src/math`: formula tahlilchisi (eval ishlatilmaydi).
- `js/ovoz/`: tayyor yozuvlar va gaplar vaqti; `img/foto/`: haqiqiy fotosuratlar; `js/model/m-*.js`: topshiriq modellari.
- `src/physics`: hisob, `src/scene`: 3D va 2D ko‘rinish, `src/ui`: namoyish va mustaqil ish.
- `blender/`: jihozlar manbasi va `lab-1-1.blend`; `js/model/lab-1-1.glb` shundan olingan.
- `dalil/sinov.txt`: oxirgi sinov yozuvi. Natijalar jadvali `manbalar.html` sahifasida.

## Ma’lum cheklovlar
Ma’lumotlar 2026-yil dekabrdagi manbalarga tayanadi. Haqiqiy telefon, Safari va Firefox sinalmagan. Ovozlar sun’iy; o‘zbekcha ovoz modeli faqat notijorat foydalanishga ruxsat beradi. Mutaxassis ekspertizasi o‘tkazilmagan. Ruscha va inglizcha matnni tarjimon ko‘rmagan.
