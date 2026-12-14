# 9-sinf Fizika — interaktiv ovozli elektron darslik

Umumiy o‘rta ta’lim maktablarining 9-sinf o‘quvchilari uchun xalqaro talablar (Cambridge IGCSE Physics 0625, PISA) asosidagi elektron darslik. Dizayn va tuzilma «[Umumiy fizika](https://github.com/Dadaxon82/Umumiy-fizika)» darsligi asosida.

## Tarkibi

| Bo‘lim | Fayllar |
|---|---|
| Bosh sahifa: modullar, mavzular, laboratoriya ishlari, o‘quv modeli, muallif | `index.html` |
| Annotatsiya, darslik tuzilmasi, xalqaro talablarga muvofiqlik, tematik reja | `annotatsiya.html` |
| 35 ta mavzu (7 modul): maqsad va natijalar, tayanch tushunchalar, nazariya, misollar, interaktiv model, tipik xatolar, test, savollar, adabiyotlar, o‘qituvchi uchun dars rejasi | `mavzu1.html` … `mavzu35.html` |
| Laboratoriya ishlariga kirish: o‘lchash, xatoliklar, grafik, xavfsizlik, hisobot | `laboratoriya.html` |
| 10 ta laboratoriya ishi | `lab1.html` … `lab10.html` |

Modullar: I. Kirish: fizika va o‘lchashlar · II. Kinematika asoslari · III. Dinamika asoslari · IV. Saqlanish qonunlari · V. Mexanik tebranishlar va to‘lqinlar · VI. Atom va yadro fizikasi · VII. Koinot fizikasi.

Hozircha sahifalar tuzilma (shablon) holatida: maqsad, natijalar, tushunchalar, jihozlar va xalqaro moslik to‘ldirilgan; nazariy matn, misollar, testlar «Tayyorlanmoqda» belgisi bilan turibdi.

## Sahifalarni yaratish

HTML sahifalar generatordan olinadi — ularni qo‘lda tahrirlamang:

```
python3 gen/build.py .          # sahifalarni yaratish
python3 tools/check_pages.py .  # havolalarni tekshirish
```

- `gen/mavzular.py` — modullar va mavzular ma’lumotlari
- `gen/labs.py` — laboratoriya ishlari
- `gen/build.py` — sahifa shablonlari
- `gen/alifbo.py` — matnni yangi o‘zbek lotin alifbosiga o‘tkazish (Ö, Ğ, Ş, Ç)

Litsenziya: matn — CC BY-NC-SA 4.0 (`LICENSE`), kod — MIT (`LICENSE-CODE`).
