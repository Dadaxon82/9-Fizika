# Sinov natijalari

Sana: 2026-12-22. Tizim: Ubuntu 24.04, GPU yo‘q (3D dasturiy chizildi). Faqat amalda bajarilgan sinovlar yozilgan.

## Natija

| Sinov | Buyruq yoki usul | Natija |
|---|---|---|
| Yig‘ish | `python3 -W error gen/build.py .` | 6 bob, 33 mavzu, 108 reja bandi (yana 3 tasi laboratoriya bo‘limida), 7 laboratoriya, 255 kitob topshirig‘i, 330 test savoli |
| Ketma-ket ikki yig‘ish | barcha fayl xeshi | bir xil |
| Ichki havola, langar, resurs | `python3 tools/check_pages.py .` | 183 sahifa, 8596 havola, xato 0 |
| Fizika, javob tekshirgich, tuzilma | `node tools/sinov.js` | 340 tekshiruv, xato 0; 33/33 sahna va 8/8 zichlik sahnasida nazorat misoli bor |
| Kutilgan javoblarni o‘z tekshirgichidan o‘tkazish | barcha avtomatik maydonlarga to‘g‘ri javobni yozish | 733 javob qabul qilindi, JS va KaTeX xatosi 0 |
| Ekran, til, klaviatura, saqlash | `node tools/ekran.js` | 2728 tekshiruv, xato 0 |
| Tarjima qamrovi | yig‘ish hisoboti | yangi sahifalardagi 30 989 birlikning hammasida RU va EN bor |
| Rasm yozuvlari, uch til | har bir SVG yozuvi rasm chegarasi va qo‘shnisi bilan solishtirildi | kesilgan yoki ustma-ust tushgan yozuv qolmadi |
| WCAG 2.0–2.2 A va AA qoidalari, axe-core | 183 sahifa, yorug‘ 1100 px va qorong‘i 390 px | yangi 93 sahifada topilma 0. Avvalgi nashrning 4 sahifasida bitta A darajali kamchilik turi qoldi: suriladigan formula yoki jadval klaviatura fokusini olmaydi |

## Brauzerlar

| Brauzer | Nima tekshirildi | Natija |
|---|---|---|
| Google Chrome | yuqoridagi barcha sinov | o‘tdi |
| Firefox 162 | bosh sahifa, 66 mavzu va mashq, javob, til, yangilash, linza | 72 tekshiruv, xato 0. Bu muhitda WebGL ishlamadi: sonlar, jadval va boshqaruv tekshirildi, 3D tasvir **tekshirilmadi** |
| WebKitGTK 2.52 (Safari dvigateli) | xuddi shu yo‘l, 3D bilan | 72 tekshiruv, xato 0. Haqiqiy Safari va iPhone **tekshirilmadi** |

## `tools/ekran.js` nimani tekshiradi

- 93 yangi sahifa, 320, 360, 390, 768, 1024 va 1440 px: yorug‘ ko‘rinishda uch til, qorong‘ida ingliz tili. Gorizontal chiqib ketish, takror ID, JS xatosi, yo‘q resurs.
- Klaviatura: 7 sahifada fokus ko‘rinishi va to‘silib qolmasligi.
- Linza: 30 cm da haqiqiy tasvir (15 cm), 5 cm da mavhum (−10 cm), fokusda parallel nurlar, cheksiz son chiqmaydi. Til almashganda sahna holati saqlanadi.
- Zichlik ssenariysi: 75 g, 40 ml, 70 ml. 70 ml hajm deb olinsa, ayirma eslatiladi; 2,5 g/cm³ qabul qilinadi; RU, EN va yangilashdan keyin topshiriq bankda bitta yozuv bo‘lib qoladi.
- Saqlash bloklanganda 7 sahifa, WebGL yo‘qda 4 sahifa ishlaydi.

## Topilgan va tuzatilgan nuqsonlar

| Nuqson | Tuzatish |
|---|---|
| 5.2 va 5.7-mashqda «?» kattalik ko‘rsatkichlar orasida yo‘q edi | to‘g‘ri kattalik yashirildi |
| Mashqqa yozilgan sonli javob yangilangandan keyin yo‘qolardi | javob matni ham saqlanadi |
| «24 1/s» javobi 241 deb o‘qilardi | minglik oraliq faqat uch xonali guruhda tan olinadi |
| Tanlov va harfli javoblarda ruscha shakl qabul qilinmasdi | shakllar va kirill harflari qo‘shildi |
| Rasmlarda birlik va o‘nli kasr tarjima qilinmasdi, uzun ruscha yozuv kesilardi | birliklar (18 г, 58.5 g) va yozuv o‘lchami moslashadi |
| Gaz, ko‘zgu, plyonka va termodinamika modelida ta’siri yo‘q surgich ko‘rinardi | tanlangan rejimga kerakligi qoladi |
| Rasmlarda takror ID, avvalgi 8 darsda buzilgan langar | tuzatildi |
| CSV jadvallarda bo‘sh katak o‘rnida apostrof, takror ID | bo‘sh katak va yagona ID |

## Tekshirilmagan va cheklovlar

- **Ovoz.** Bu muhitda qurilma ovozi yo‘q, shuning uchun uch tilda ham haqiqiy o‘qish eshitib tekshirilmagan. Ovoz topilmaganda xabar chiqishi va boshqa til ovozi yoqilmasligi kodda belgilangan. Tayyor ovoz yozuvi yo‘q.
- Ekran o‘qiydigan dastur (NVDA, VoiceOver), haqiqiy telefon va sinf sinovi o‘tkazilmagan.
- Ruscha va inglizcha matnni til mutaxassisi o‘qib chiqmagan.
- 1.1 va 4.3-mashqdagi model sifat kuzatuvi uchun: unda yashirin son yo‘q.
- Linza kattalashtirishi K musbat olingan (|f|/d), tasvir turi alohida yoziladi.
- Avvalgi 70 darslik sahifalarning tarjimasi internet orqali ishlaydi va qayta tekshirilmagan. axe topgan qolgan kamchiliklar shu sahifalarda, `mavzu12.html` esa 320 px kenglikda 22 px chiqib ketadi.
- PDF manbalar mos nom bo‘yicha emas, mazmun bo‘yicha tanlangan (`MANBALAR.md`).
