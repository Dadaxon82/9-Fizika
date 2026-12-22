# Sinov natijalari

Sana: 2026-12-22. Tizim: Linux, Chromium (headless), GPU yo‘q (3D dasturiy chizildi). Faqat amalda bajarilgan sinovlar yozilgan.

## Natija

| Sinov | Usul | Natija |
|---|---|---|
| Ichki havola, langar, resurs | `python3 tools/check_pages.py .` | 183 sahifa, 8596 havola, xato 0 |
| Ekran, til, ko‘rinish | 183 sahifa: 1280 px yorug‘ (UZ), 320 px qorong‘i (RU), 390 px yorug‘ (EN) | JS xatosi, yo‘q resurs, takror ID, formula xatosi va gorizontal chiqib ketish yo‘q |
| WCAG 2.0–2.2 A va AA qoidalari, axe-core | xuddi shu 183 sahifa va uch ko‘rinish | topilma qolmadi |
| Javob tekshirgich | 82 yangi sahifadagi sonli maydonlarga kalitdagi javob, masalalarda esa 1,4 marta katta son ham yozildi | to‘g‘ri javoblarning hammasi qabul qilindi, noto‘g‘risi rad etildi |
| Kitob va daftardagi javob bilan solishtirish | kalitdagi son va sahifada yozilgan javob | kitob yoki daftardagi yaxlitlangan javob ruxsat etilgan farq ichida |
| Modellar | 33 mavzu, 33 mashq, laboratoriyalar, 15 ta avvalgi 3D sahifa va 74 ta avvalgi dars: surgich va ro‘yxatlarning chekka qiymatlari | JS xatosi va NaN yo‘q |
| Tarjima qamrovi | yangi sahifalardagi har bir `data-i` kodi | hammasida RU va EN bor |

## Shu tekshiruvda tuzatilgan nuqsonlar

| Nuqson | Tuzatish |
|---|---|
| 3.6-mashq, 2-savol, b: savol bir yil haqida, kalit esa bir oylik (55,2 kg) edi | kalit va yechim bir yilga keltirildi: 662 kg |
| 7 masalada kitobdagi yaxlitlangan javob ±1 % ga sig‘masdi va rad etilardi | farq ±2 % qilindi |
| 22 mashq sahifasida «Mashqning asosiy g‘oyasi: −50 cm» kabi ma’nosiz jumla | olib tashlandi |
| Metan «Ç₄» deb, sahifa yuzi «ρŞ» deb yozilgan (yozuv o‘tkazish xatosi) | CH₄ va ρSh |
| Quvvat N, bug‘lanish issiqligi L deb ham belgilangan | hamma joyda P va r |
| Birliklar aralash: sm va cm, mkm va µm, kWh va kW·h, XBS va SI | SI yozuvi; tekshirgich mkm va kWh ni ham qabul qiladi |
| RU va EN yordam matnlarida 80 ga yaqin o‘zbekcha bo‘lak qolgan | tarjima qilindi |
| Suriladigan formula va jadval klaviatura fokusini olmasdi, `mavzu12.html` 320 px da chiqib ketardi | tuzatildi |
| RU da «Слушать» tugmasining nomi ko‘rinadigan yozuvga mos emasdi | moslandi |

## Tekshirilmagan va cheklovlar

- **Ovoz.** Bu muhitda qurilma ovozi yo‘q: uch tilda ham o‘qish eshitib tekshirilmagan. Tayyor ovoz yozuvi yo‘q.
- Ekran o‘qiydigan dastur (NVDA, VoiceOver), haqiqiy telefon, Safari, Firefox va sinf sinovi o‘tkazilmagan.
- Ruscha va inglizcha matnni til mutaxassisi o‘qib chiqmagan.
- 1.1 va 4.3-mashqdagi model sifat kuzatuvi uchun: unda yashirin son yo‘q.
- Linza kattalashtirishi K musbat olingan (|f|/d), tasvir turi alohida yoziladi.
- Avvalgi 70 darslik sahifalarning tarjimasi internet orqali ishlaydi va tekshirilmagan.
- Avtomatik tekshiruv WCAG ning bir qismini qamraydi; bu natija rasmiy muvofiqlik xulosasi emas.
