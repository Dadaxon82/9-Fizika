# Fizika 9: interaktiv darslik va mashq daftari

9-sinf fizikasi bo‘yicha statik sayt: 6 bob, 33 mavzu, 33 mashq sahifasi, 33 ta 3D sahna, sakkiz sahnali zichlik moduli va 7 ta 3D laboratoriya ishi. O‘zbek, rus va ingliz tillarida ishlaydi. Server, ro‘yxatdan o‘tish va internet talab qilinmaydi: `index.html` faylini brauzerda ochish yetarli.

Bu nashr rasmiy sertifikat yoki xalqaro dasturga to‘liq muvofiqlik xulosasiga ega emas. Qaysi hujjatlarga tayanilgani `annotatsiya.html#standartlar` da, bajarilgan tekshiruvlar `SINOVLAR.md` da yozilgan.

## Sahifalar

| Fayl | Vazifasi |
|---|---|
| `index.html` | bosh sahifa: boblar, qidiruv, natija, avvalgi nashr |
| `mavzu-B-M.html` | mavzu, 13 bo‘lim (`#model3d` 3-o‘rinda) |
| `mashq-B-M.html` | mashq daftari topshiriqlari, 9 bo‘lim (`#model3d` 6-o‘rinda) |
| `bob-1.html` … `bob-6.html` | bob xulosasi, testi va loyihasi |
| `model-zichlik.html` | sakkiz sahnali zichlik moduli: `?mode=learn` yoki `?mode=practice`, `&scene=hajm`, `kub`, `tosh`, `suyuqlik`, `suzish`, `aysberg`, `minora`, `kema` |
| `lab-01.html` … `lab-07.html` | 3D laboratoriya ishlari |
| `masalalar.html` | kitob, daftar va zichlik topshiriqlari bitta bankda, filtr bilan |
| `vaziyatlar.html` | 12 ta hayotiy vaziyat |
| `natijalarim.html` | o‘quvchi natijasi: chop etish, CSV, JSON |
| `glossariy.html`, `indeks.html`, `formulalar.html`, `qoshimcha.html` | lug‘at, ko‘rsatkich, formulalar, jadvallar |
| `oqituvchi.html`, `annotatsiya.html`, `minnatdorlik.html` | o‘qituvchiga, darslik haqida, mualliflar |
| `mavzu1.html` … `mavzu70.html`, `chorak1.html` … `chorak4.html`, `*-modellari.html` | avvalgi 70 darslik nashr, manzillari o‘zgarmagan (`MIGRATSIYA.csv`) |

## Qayta yig‘ish

Python 3.10 yoki yangiroq; qo‘shimcha kutubxona kerak emas. HTML fayllarni qo‘lda tahrirlamang.

```bash
python3 -W error gen/build.py .     # sahifalar, tarjima fayllari va CSV jadvallar (taxminan 35 soniya)
python3 tools/check_pages.py .      # ichki havola, langar va resurslar
```

To‘liq sinov (Node.js, Playwright va Chrome kerak):

```bash
export PLAYWRIGHT=/yo‘l/node_modules/playwright CHROME=/usr/bin/google-chrome
python3 tools/check_pages.py . && node tools/sinov.js && node tools/ekran.js
```

- `tools/sinov.js`: 33 sahna va 8 zichlik sahnasining nazorat hisoblari, javob tekshirgich, bo‘limlar tartibi, mashq rejimi. Natijasi `gen/model_sinov.json` ga yoziladi, keyingi yig‘ishda `MODELLAR.csv` ga o‘tadi.
- `tools/ekran.js`: 6 ta kenglik, uch til, yorug‘ va qorong‘i ko‘rinish, klaviatura, saqlash, WebGLsiz ishlash. Sayt `/9-Fizika/` yo‘li ostidagi lokal serverda sinaladi.

## Manba tuzilishi

| Joy | Nima |
|---|---|
| `gen/kitob9/`, `gen/kitobdan.py` | kitob mazmuni va undan mavzu yasash |
| `gen/daftar9/`, `gen/daftar_veb.py` | mashq daftari topshiriqlari |
| `gen/yechim.py` | 8 bosqichli yechimlar |
| `gen/qosh/`, `gen/qosh.py`, `gen/mavzu_x.py` | testlar, mashqdagi yashirin kattaliklar, qo‘shimcha matnlar |
| `gen/modellar9.py` | sahnalarning qonuni, cheklovi va nazorat misoli |
| `js/lab3d.js`, `js/sahna.js` | 3D dvigatel va sahnalar |
| `js/model-zichlik.js` | zichlik moduli |
| `gen/alifbo.py` | yangi o‘zbek yozuviga (ö, ğ, ş, ç) o‘tkazish |

`gen/` ichida javoblar bor. O‘quvchiga beriladigan ZIP nusxada `gen/` yo‘q.

## Tarjima

Tarjima tashqi xizmatsiz, `gen/tarjima/*.tsv` fayllaridan olinadi («o‘zbekcha TAB ruscha TAB inglizcha»). Yangi matn qo‘shilganda:

```bash
python3 gen/tarjima_chiqar.py chiqar ''            # tarjimasiz birliklar: «raqam TAB matn»
python3 gen/tarjima_chiqar.py qosh FAYL 10-yangi   # «raqam|ruscha|inglizcha» satrlarini tekshirib qo‘shadi
```

`gen/tarjima/navbat.json` ni o‘chirmang: raqamlar shu yerda turadi.

## Litsenziya

Matn va rasmlar CC BY-NC-SA 4.0 (`LICENSE`), kod MIT (`LICENSE-CODE`). Batafsil: `MANBALAR.md`.
