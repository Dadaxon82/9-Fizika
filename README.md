# 9-sinf Fizika — interaktiv ovozli elektron darslik

Umumiy o‘rta ta’lim maktablarining 9-sinf o‘quvchilari uchun xalqaro talablar (Cambridge IGCSE Physics 0625, PISA) asosidagi elektron darslik. Dizayn va tuzilma «[Umumiy fizika](https://github.com/Dadaxon82/Umumiy-fizika)» darsligi asosida.

## Tarkibi

O‘zbekiston umumiy o‘rta ta’limining yangi 9-sinf fizika dasturi bo‘yicha 70 soatlik kurs (6 bob), har bir dars Cambridge IGCSE Physics (0625) bo‘limlariga bog‘langan.

| Bo‘lim | Fayllar |
|---|---|
| Bosh sahifa: boblar, darslar, laboratoriya ishlari, testlar, muallif | `index.html` |
| Annotatsiya, tuzilma, xalqaro talablarga muvofiqlik, manbalar, tematik reja | `annotatsiya.html` |
| 70 ta dars: yangi mavzu (nazariya, misollar, interaktiv 2D/3D model, tipik xatolar, test, savollar, atamalar kartochkalari, o‘qituvchi uchun 45 daqiqalik reja), masalalar yechish, laboratoriya va amaliy ishlar, BSB/ChSB nazoratlari | `mavzu1.html` … `mavzu70.html` |
| Laboratoriya ishlariga kirish: o‘lchash, xatoliklar, xavfsizlik, hisobot | `laboratoriya.html` |
| Chorak kirish (diagnostik) testlari, har biri 30 savol | `chorak1.html` … `chorak4.html` |
| Interaktiv 3D modellar (Umumiy fizika darsligidan) | `*-modellari.html` |

Boblar: I. Molekulyar-kinetik nazariya asoslari (1–15) · II. Termodinamika asoslari (16–29) · III. Issiqlik dvigatellari (30–35) · IV. Suyuqlik va qattiq jismlarning xossalari. Agregat holatlar (36–50) · V. Optika (51–66) · VI. Fizika va zamonaviy dunyo (67–70).

## Sahifalarni yaratish

HTML sahifalar generatordan olinadi — ularni qo‘lda tahrirlamang:

```
python3 gen/build.py .          # sahifalarni yaratish
python3 tools/check_pages.py .  # havolalarni tekshirish
```

- `gen/bob1.py` … `gen/bob5.py` — darslar mazmuni (nazariya, misollar, testlar, laboratoriya ishlari)
- `gen/testlar.py` — nazorat va chorak testlari banki; `gen/kartochka.py` — atamalar kartochkalari
- `gen/modellar.py` — 2D/3D interaktiv modellar sozlamalari
- `gen/build.py` — sahifa shablonlari
- `gen/alifbo.py` — matnni yangi o‘zbek lotin alifbosiga o‘tkazish (Ö, Ğ, Ş, Ç)

Litsenziya: matn — CC BY-NC-SA 4.0 (`LICENSE`), kod — MIT (`LICENSE-CODE`).
