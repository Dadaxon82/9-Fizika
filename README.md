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

## Tahrirlash

Saytning manbasi HTML fayllarning o‘zi: sahifa matnini to‘g‘ridan-to‘g‘ri shu yerda tahrirlang. Yig‘ish bosqichi yo‘q.

- Matn elementida `data-i="kod"` bo‘lsa, ruscha va inglizcha tarjimasi `js/til/*.ru.js` va `js/til/*.en.js` da shu kod bilan turadi. Matn o‘zgarsa, uchalasini ham yangilang.
- Bitta masala mavzu sahifasida ham, `masalalar.html` da ham bor: ikkalasini birga o‘zgartiring.
- To‘g‘ri javob `data-ans='[[son, "birlik"]]'`, ruxsat etilgan nisbiy farq `data-tol` da.
- JS yoki CSS o‘zgarsa, sahifalardagi `?v=` raqamini oshiring, aks holda brauzer eski nusxani ko‘rsatadi.

Har o‘zgarishdan keyin ichki havola, langar va resurslarni tekshiring:

```bash
python3 tools/check_pages.py .
```

## Dastur tuzilishi

| Joy | Nima |
|---|---|
| `js/lab3d.js`, `js/sahna.js` | 3D dvigatel va sahnalar |
| `js/model-zichlik.js` | zichlik moduli |
| `js/darslik9.js`, `js/mashq.js` | javob tekshirgich, birliklar, testlar, natija |
| `js/f7.js`, `js/alifbo.js` | til, ovoz, yangi o‘zbek yozuvi (ö, ğ, ş, ç) |
| `js/eski-*.js`, `js/sims.js`, `css/eski-darslik.css` | avvalgi 70 darslik nashr |

Avvalgi nashrning Python generatori (`gen/`) olib tashlandi: u yangi sahifalarni eski nashr bilan almashtirib yuborardi. Kerak bo‘lsa, git tarixida turibdi.

## Litsenziya

Matn va rasmlar CC BY-NC-SA 4.0 (`LICENSE`), kod MIT (`LICENSE-CODE`). Batafsil: `MANBALAR.md`.
