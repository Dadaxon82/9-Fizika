"""O‘qituvchi va manbalar sahifalari, qamrov jadvali, sinov bayonnomasi."""
import json, os
from pathlib import Path
from common import table, ul
import fotolar, m1_1 as M
MF = "mavzu-1-1.html"
NOMLAR = dict(kirish="1-bo‘lim", nazariya="2-bo‘lim", texno="3-bo‘lim", model3d="4-bo‘lim", reja="5-bo‘lim", xatolar="8-bo‘lim", masalalar="11-bo‘lim", refleksiya="12-bo‘lim")
QAMROV = (["Sinf", "Bob va mavzu", "Zamonaviy yutuq", "Fizik qonuniyat", "Manba va sana", "Dalil maqomi", "Amaliy topshiriq", "Kompetensiya"],
 [["9", "1-bob, 1.1. Moddiy nuqta va sanoq sistemasi. Yo‘l va ko‘chish", "Perseverance marsoxodi hodometri 45,22 km ni ko‘rsatdi (2026-yil 11-oktabr)", "Yo‘l trayektoriya uzunligi; koordinata sanoq sistemasiga bog‘liq", '<a href="https://www.jpl.nasa.gov/news/nasas-perseverance-sets-off-world-record-for-total-distance-driven/" rel="noopener">NASA/JPL, 2026-yil 12-oktabr</a>; 2026-yil 25-dekabrda tekshirilgan', "Ishlab turgan qurilma, rasmiy tashkilot xabari", "Hodometr sonidan nimani bilish mumkinligini aytish, bir kunlik o‘rtacha yo‘lni hisoblash", "Ma’lumotni talqin qilish, dalil bilan xulosa chiqarish"]])


def dars():
    r = [("0–5", "Qiziqish", "Navigator surati. O‘quvchilar taxminini yozadi, javob aytilmaydi."), ("5–8", "Oldingi bilim", "Ikki tashxis savoli. Pifagor teoremasi esga olinadi."), ("8–15", "Tushuncha", "Moddiy nuqta, sanoq sistemasi, trayektoriya. Har rasmga bitta kuzatish savoli."), ("15–20", "Tizim ko‘rsatadi", "Laboratoriya namoyishi katta ekranda, ovozi bilan. 8-qadamda to‘xtatib, ruletka ko‘rsatishini o‘quvchilardan so‘rang."), ("20–33", "O‘quvchi bajaradi", "Juftlikda kamida uchta yo‘l: burchakli, borib qaytish, aylana. Natija jadvalga yoziladi."), ("33–40", "Muhokama va qo‘llash", "Nega aylanada ko‘chish nol? Mashq daftaridan 3-mashq, test savollaridan uchtasi."), ("40–45", "Refleksiya", "Taxmin bilan natija solishtiriladi, uy ishi beriladi.")]
    return "<h3>45 daqiqalik dars rejasi</h3>" + table(["Daqiqa", "Bosqich", "Faoliyat"], r) + '<h3>Uy vazifasi</h3><p>«Uyda va mahallada» topshirig‘i va <a href="masala-1-1.html#M2">Masalalar sahifasidagi 2-masala</a>. Uy manzili so‘ralmaydi.</p>'


def _l(uz, ru, en): import sahifa as Sh; return Sh.L(uz, ru, en)


def umumiy():
    """Hamma mavzuga yaraydigan dars rejasi va mavzular bo‘yicha jihoz, xavfsizlik, topshiriqlar jadvali."""
    import mundarija, sahifa as Sh, yadro
    r = [("0–5", _l("Qiziqish", "Интерес", "Curiosity"), _l("Mavzu boshidagi savol va surat. O‘quvchi taxminini yozadi, javob aytilmaydi.", "Вопрос и снимок в начале темы. Ученик записывает догадку, ответ не сообщается.", "The question and picture at the start. Pupils write a guess; the answer is not given.")),
         ("5–15", _l("Tushuncha", "Понятие", "Concept"), _l("Ikki tashxis savoli, so‘ng nazariyaning asosiy rasmi va formulasi.", "Два диагностических вопроса, затем главный рисунок и формула теории.", "Two check questions, then the main picture and formula.")),
         ("15–20", _l("Tizim ko‘rsatadi", "Показывает система", "The system shows"), _l("Laboratoriya namoyishi katta ekranda, ovozi bilan. Oxirgi qadamdan oldin to‘xtatib, natijani bashorat qildiring.", "Показ лаборатории на большом экране со звуком. Остановите перед последним шагом и попросите предсказать результат.", "Play the lab demonstration on a big screen with sound. Stop before the last step and ask for a prediction.")),
         ("20–33", _l("O‘quvchi bajaradi", "Работает ученик", "The pupil works"), _l("Juftlikda kamida uch o‘lchov. Bir marta faqat bitta kattalik o‘zgartiriladi.", "В парах не менее трёх измерений. За раз меняется только одна величина.", "In pairs, at least three measurements, changing one thing at a time.")),
         ("33–40", _l("Qo‘llash", "Применение", "Applying"), _l("Mashq daftaridan 1–3-mashq, kuchli o‘quvchiga murakkab masala.", "Упражнения 1–3 из тетради, сильным ученикам сложная задача.", "Exercises 1–3 from the workbook; a hard problem for strong pupils.")),
         ("40–45", _l("Refleksiya", "Рефлексия", "Reflection"), _l("Taxmin natija bilan solishtiriladi, uy ishi tanlanadi.", "Догадку сравнивают с результатом, выбирают домашнее задание.", "The guess is compared with the result and homework is chosen."))]
    S = [("umumiy", _l("Har mavzu uchun dars rejasi", "План урока для любой темы", "A lesson plan for any topic"), table([_l("Daqiqa", "Минуты", "Minutes"), _l("Bosqich", "Этап", "Stage"), _l("Faoliyat", "Деятельность", "Activity")], r)
          + "<p>" + _l("Sodda takrorlash uchun mashq daftarining 1–3-mashqi, o‘rta daraja uchun 4–6-mashqi, chuqurlashtirish uchun masalalar sahifasi ishlatiladi. Har mavzuning oxirida o‘qituvchi uchun alohida bo‘lim ham bor.", "Для повторения берите упражнения 1–3, для среднего уровня 4–6, для углубления страницу задач. В конце каждой темы есть отдельный раздел для учителя.", "Use exercises 1–3 for revision, 4–6 for the middle level and the problems page to go deeper. Each topic also ends with its own section for teachers.") + "</p>")]
    Ts = {T.n: T for T in yadro.oqi()}
    for b in mundarija.BOBLAR:
        q = []
        for m in b["mavzular"]:
            T = Ts.get(m["n"])
            if not T: continue
            H = [Sh.L(*u) for u in T.hamma("tajriba")]; f = "mavzu-" + T.n.replace(".", "-") + ".html"; lt = [x[:1].upper() + x[1:] for x in T.bir("labnom")]; lab = Sh.L(*lt); Sh.LUG[f"[{lab}]"] = tuple(f"[{x}]" for x in lt[1:])
            q.append([f'<a href="{f}">{T.n}</a>', f'<a href="{f}#model3d">{lab}</a>', H[0], H[1]])
        if q: S.append((f"bob{b['n']}", _l(f"{b['n']}-bob: tajriba jihozi va xavfsizlik", f"Глава {b['n']}: оборудование и безопасность", f"Chapter {b['n']}: equipment and safety"), table([_l("Mavzu", "Тема", "Topic"), _l("Virtual laboratoriya", "Виртуальная лаборатория", "Virtual lab"), _l("Haqiqiy tajriba", "Реальный опыт", "Real experiment"), _l("Xavfsizlik", "Безопасность", "Safety")], q)))
    return S


def oqituvchi():
    S = umumiy() + [("reja45", _l("1.1-mavzu namunasi: dars rejasi", "Образец темы 1.1: план урока", "Topic 1.1 as an example: lesson plan"), dars())]
    S.append(("bosqich", _l("1.1-mavzu namunasi: 20 bosqich qayerda", "Образец темы 1.1: где 20 этапов", "Topic 1.1 as an example: where the 20 stages are"), table(["№", "Bosqich", "Joyi", "Mazmuni"], [[str(i), a, f'<a href="{MF}#{b}">{NOMLAR[b]}</a>', c] for i, (a, b, c) in enumerate(M.BOSQICH20, 1)])))
    S.append(("tabaqa", _l("1.1-mavzu namunasi: tabaqalashtirish", "Образец темы 1.1: уровни заданий", "Topic 1.1 as an example: levels of difficulty"), table(["Daraja", "Topshiriq", "Yordam"], [["Tayanch", "1 va 2-mashq, 1-masala, «Burchakli» yo‘l", "Uch pog‘onali yordam tugmasi, uch urinishdan keyin namuna yechim"], ["O‘rta", "3 va 4-mashq, 2, 3 va 4-masala, «Oldinga va orqaga» yo‘li", "Faqat yordamchi savol"], ["Murakkab", "5 va 6-mashq, 5–8-masalalar, o‘z yo‘lini loyihalash", "Yechimni sinfga dalil bilan tushuntiradi"]])))
    S.append(("baho", "Baholash mezonlari", table(["Mezon", "0 ball", "1 ball", "2 ball"], M.RUBRIKA) + "<p>Jami 8 ball. Bu qayta aloqa uchun ichki mezon, davlat bahosi o‘rnini bosmaydi. Past ball olgan mezon bo‘yicha o‘quvchi bitta ishni qayta bajaradi.</p>"))
    S.append(("diagnostika", "Yechim daftari xatoni qanday topadi", ul(["O‘quvchi to‘qqiz bosqichni yozadi. Tizim formulani matn sifatida emas, bog‘lanish sifatida tekshiradi: masalaga mos boshqa ko‘rinishlar ham qabul qilinadi.", "Faqat birinchi muhim xato ko‘rsatiladi. Undan kelib chiqqan keyingi farqlar alohida xato deb sanalmaydi.", "To‘g‘ri bosqichlar saqlanadi, qayta yozish shart emas.", "Mavzuga xos tipik xatolar, masalan yo‘l va ko‘chishni almashtirish, alohida izoh oladi.", "Yozma xulosaning mazmunini tizim baholamaydi, uni o‘qituvchi o‘qiydi.", "Natijalar faqat o‘quvchining qurilmasida turadi. Ularni ko‘rish uchun o‘quvchining ekraniga qarash kerak."])))
    S.append(("xavfsizlik", _l("1.1-mavzu namunasi: haqiqiy tajriba va xavfsizlik", "Образец темы 1.1: реальный опыт и безопасность", "Topic 1.1 as an example: real experiment and safety"), ul(["Jihoz: ruletka, yopishqoq qog‘oz tasma, telefon sekundomeri, o‘yinchoq mashina yoki aravacha.", "Polga x va y o‘qlarini tasma bilan belgilang, 0,80 m va 0,60 m bo‘laklarni o‘lchang.", "Yo‘lakni bo‘shating, ruletka tasmasini asta yig‘ing: u tez qaytib, barmoqni kesishi mumkin.", "Ko‘chada o‘lchash faqat kattalar nazoratida, avtomobil yo‘lidan tashqarida bajariladi."])))
    S.append(("model", _l("1.1-mavzu namunasi: laboratoriya chegaralari", "Образец темы 1.1: границы лаборатории", "Topic 1.1 as an example: limits of the lab"), ul(["Aravacha moddiy nuqta deb olingan, o‘lchov marker uchidan boshlanadi.", "Tezlik moduli o‘zgarmaydi, burilishda to‘xtash hisobga olinmagan.", "G‘ildirak sirpanmaydi. Haqiqiy aravachada hodometr va ruletka orasida qo‘shimcha farq bo‘ladi.", "Jihozlar tipik o‘quv jihozlariga o‘xshatib yaratilgan, ma’lum zavod mahsulotining nusxasi emas."])))
    S.append(("obyekt", _l("1.1-mavzu namunasi: laboratoriya obyektlari", "Образец темы 1.1: объекты лаборатории", "Topic 1.1 as an example: objects in the lab"), table(["Obyekt nomi", "Foydalanuvchi amali", "Fizik kattalik", "Birlik", "Kutiladigan javob"], M.OBYEKT)))
    S.append(("ekspert", "Ko‘rib chiqish savollari", "<p>Quyidagi savollar mutaxassislarga beriladi. Hozircha hech kimning fikri olinmagan, shuning uchun ekspertizadan o‘tgan deb hisoblanmaydi.</p>" + table(["Kimga", "Nimaga e’tibor beradi"], [["Fizik", "Ta’riflar aniqmi? Moddiy nuqta sharti to‘liqmi? Sonlar va birliklar to‘g‘rimi?"], ["Metodist", "Vazifalar 9-sinf yoshiga mosmi? Bosqichlar ketma-ketligi tushunarlimi?"], ["O‘qituvchi", "45 daqiqaga sig‘adimi? Sinfdagi kompyuterlarda laboratoriya tez ochiladimi?"], ["O‘quvchi", "Qaysi gap tushunarsiz? Laboratoriyada qayerda to‘xtab qoldingiz?"]])))
    return S


def sinov():
    f = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sinovlar.json"); return json.loads(Path(f).read_text(encoding="utf-8")) if os.path.exists(f) else []


def qamrov():
    """Qamrov jadvali: 1.1 qatori qo‘lda, qolganlari mavzu fayllaridan."""
    import sahifa as Sh, yadro
    H = lambda T, k: [Sh.L(*u) for u in T.hamma(k)]
    return QAMROV[0], QAMROV[1] + [["9", f"{T.n}. {H(T, 'nom')[0]}", H(T, "texno")[0], ul(H(T, "formula")), ul(H(T, "manba")), "Nashr etilgan manba, sahifasi o‘qilgan", Sh.L(*(x[:1].upper() + x[1:] for x in T.bir("labnom"))), H(T, "natija")[-1]] for T in yadro.oqi()]


def manbalar():
    import sahifa as Sh, yadro
    S = [("qamrov", "Qamrov jadvali", table(*qamrov()))]
    S.append(("dars", "Darslik manbalari", ul(["Mavzular ro‘yxati: «Fizika. Hayot simfoniyasi» 6–11-sinf mundarijasi (loyiha), 13–15-betlar. Nomlar va tartib o‘zgartirilmagan.", "Sahifa tuzilmasi va dizayni: 7-Fizika elektron darsligi, 1.1-mavzu sahifasi."] + M.ADABIYOT[:4])))
    S.append(("qiyos", "Xorijiy materiallar bilan solishtirish", table(["Manba", "Unda qanday berilgan", "Bizdagi qaror"], [
        ["OpenStax Physics, 2.1-bo‘lim (AQSH)", "«Narsa harakatlanayotganini qanday bilasiz?» savolidan boshlanadi. Yo‘l va ko‘chish uydan maktabga borib qaytish misolida ajratiladi.", "Biz ham savoldan boshladik, lekin misol sifatida o‘quvchi qo‘lidagi navigatorni oldik."],
        ["NCERT Science, 9-sinf, «Motion» bobi (Hindiston)", "Avval to‘g‘ri chiziqdagi harakat sonlar bilan ko‘riladi. Ko‘chish nol bo‘lgan holat alohida savol, basketbol maydonida amaliy ish beriladi.", "Nol ko‘chish holatini laboratoriyaning alohida qadamiga aylantirdik. Amaliy ishni sinf xonasi va hovliga ko‘chirdik."]]) + '<p class="muted">Matn, rasm va masalalar bu manbalardan ko‘chirilmagan. NCERT bobining EduRev saytidagi nusxasi o‘qilgan.</p>'))
    a = lambda u, t: f'<a href="{u}" rel="noopener">{t}</a>'; t = lambda x: Sh.L(*(x if isinstance(x, tuple) else (x,) * 3))
    S.append(("rasmlar", "Fotosuratlar", "<p>Hamma fotosurat haqiqiy va ochiq litsenziyali. Ustidagi sariq va yashil belgilar biz qo‘shgan o‘lchov belgilaridir. NASA bu darslikni ma’qullamagan.</p>" + table(["Mazmuni", "Muallif", "Sana", "Litsenziya", "O‘zgartirish", "Manba"], [[z[3], z[4], z[5], a(z[6][1], z[6][0]), z[8], a(z[7], "Manba")] for z in fotolar.FOTO.values()] + [[Sh.L(*yadro.uch(f["alt"])), t(f["mu"]), t(f["sana"]), a(f["lu"], t(f["li"])), "kadr kesildi va kichraytirildi", a(f["manba"], "Manba")] for f in Sh.FR.FOTO.values()]) + "<p>CC BY-SA litsenziyali suratlarning o‘zgartirilgan nusxalari ham shu litsenziya bilan tarqatiladi.</p>"))
    sk = "https://sketchfab.com/3d-models/"; by = a("https://creativecommons.org/licenses/by/4.0/", "CC BY 4.0"); c0 = a("https://creativecommons.org/publicdomain/zero/1.0/", "CC0")
    MD = [("80s Generic midsize sedan", "Daniel Zhabotinsky", "e2678da920cc4be68dbc193727919ffb", by, "soddalashtirildi"), ("Bike Ardis Verona 28", "oksana_grym", "99d6dce2e49e4ba185ac108ab044524d", by, "soddalashtirildi"), ("DJI Mavic 2 Pro", "MattMaksymowicz", "3e5b8566dbe24f4ba65473179650abd1", by, "soddalashtirildi"), ("Locomotive", "yanix", "d89f7d5a37ef43119e7b6c37b41c69cb", by, "soddalashtirildi"), ("Delivery Robot", "ismagl", "01e17872b82141de90e4eca08647a40f", by, "soddalashtirildi"), ("Metro/Subway Station Interior", "ETBENO", "14f5a6534607450d82583e0aa0ed345b", by, "plakat va yozuvlar olib tashlandi, soddalashtirildi"), ("Modern City Block", "akselmot", "c80dba249d9547cbb48d00828d23cfa7", by, "soddalashtirildi"), ("Russian panel house (asset)", "Yury Misiyuk", "d537595db4bf4a60b955b31cde198432", by, "ortiqcha qismlar olib tashlandi"), ("CC0 - Wall Clock 3", "plaggy", "8c95c5e879f24f8294d9c8c25804ab95", c0, "millar aylanadigan qilindi"),
        ('Generic Town Bus', 'own.guest', "14fe03d792914d51b6c6250b393c44fd", by, "soddalashtirildi"),
        ("Light Commercial Truck '07- Low poly model", 'Daniel Zhabotinsky', "3be03b6a43aa41898c9ca806b8787052", by, "soddalashtirildi"),
        ('Motorcycle - Custom Bike "JAWA"', 'kreems', "13771fe558604aedae09b5157029e790", by, "soddalashtirildi"),
        ('Pool Table [Low Poly]', 'Arasnia Arts', "625c012402074e91a1a534b771920a17", by, "soddalashtirildi"),
        ('Day 19 - Sled', 'Lilly!', "9914be12d3a24db8abc6f6a621403045", by, "soddalashtirildi"),
        ('CC0 - Bucket 3', 'plaggy', "cb484683659d465796ed5af8664cf58f", c0, "soddalashtirildi"),
        ('Yürüyen Merdiven (Escalator)', 'Sahra Studios', "93fbc863638144e182946c4472c40230", by, "soddalashtirildi"),
        ('ISS', 'uperesito', "813f5b296e584c26bf386ca39de6c3d4", by, "soddalashtirildi"),
        ('JWST (james webb space telescope)', 'Paul (Sketchfab)', "6c92c08a672640afb58ee44d248fd0fe", by, "soddalashtirildi"),
        ('DSLR Camera', 'John Dinwiddie', "4b0f32666d1c4fabbb26aa3ced6b36f4", by, "soddalashtirildi"),
        ('Realistic human eye', 'MisterH', "f2370371544c4b029123da0b7d7e2457", by, "soddalashtirildi"),
        ('Eyeglasses', 'ethan_garden', "47cda110b8cc4a88a8fee36fcb620f58", by, "soddalashtirildi"),
        ('simple Industry Crane 1', 'ribot02', "5d20917b925d4d0dae63e56058af1d11", by, "soddalashtirildi"),
        ('Realistic Magnifying Glass', 'rikugo.studio', "c601cb15bf794fcc920ddd3b24342dfb", by, "soddalashtirildi"),
        ('PBR Vintage Microscope', 'Christina Lauridsen', "20f74d0ddc3b458ea4bc3bd05fb1cf43", by, "soddalashtirildi"),
        ('fridge', 'Dmytryo Susidko', "77e19e91f00e40a983d4d41ccb524ec7", by, "soddalashtirildi"),
        ('Solar Panel', 'AERO3D', "8f094196d83e43fb9865df4c7501a930", by, "soddalashtirildi"),
        ('Parachute', 'Nik Ladoukakis', "f5c4359a43a74095986199e10c973c2f", by, "soddalashtirildi"),
        ('Rowing boat', 'MZandi', "dca2758ef53e424c976a6854e06b2ebd", by, "qayta bo‘yaldi, soddalashtirildi"),
        ('Apple iPhone 13 Pro Max', 'DatSketch', "4328dea00e47497dbeac73c556121bc9", by, "soddalashtirildi"),
        ('Telescope', 'sieminskaola', "fd6863dd22874707b99b00af620fdfcc", by, "soddalashtirildi"),
        ('Kettlebell', 'Ya', "33d7aecfa8504b52b4740e684eb0eaca", by, "soddalashtirildi"),
        ('Animated Wind Turbine', 'Glowbox 3D', "e0678e6615a74ed29c1376a591262159", by, "soddalashtirildi"),
        ('Sailboat 1', 'masterjack20', "048ca9ab42b0453ab344a0691fbd5058", by, "soddalashtirildi"),
        ('Air Conditioner (Outdoor)', 'AyunFat', "42b6af4e34274fc18f54ca2bc9ce366c", by, "soddalashtirildi")]
    for n, m, *_ in MD:
        for x in (m, f"[{n}]"): Sh.LUG.setdefault(x, (x, x))
    S.append(("modellar", "3D modellar", table(["Model", "Muallif", "Litsenziya", "O‘zgartirish"], [[a(sk + u, n), m, l, o] for n, m, u, l, o in MD] + [[a("https://github.com/nasa/NASA-3D-Resources", "NASA 3D Resources: Perseverance"), "NASA/JPL-Caltech", "jamoat mulki (NASA)", "soddalashtirildi"], [a("https://github.com/mrdoob/three.js/tree/dev/examples/textures/planets", "Yer va Oy sirti tasviri"), "NASA (three.js namunalari orqali)", "jamoat mulki (NASA)", "kichraytirildi"], ["Laboratoriya jihozlari, gilam, sinfxona va shahar rasmi", "Shu darslik", "Loyiha litsenziyasi", "Blender dasturida yaratilgan"]]) + ul(["Osmon va yoritish tasvirlari (HDRI): Poly Haven, CC0.", "Dastur kutubxonasi: three.js, MIT litsenziyasi.", "3D sahnalar haqiqiy suratlar emas, ular o‘lchamlari hisobga moslangan modellar."])))
    S.append(("ovozlar", "Ovozlar", "<p>Hamma ovoz sun’iy: ochiq modellar bilan yozilgan, diktor o‘qimagan. Yozuvlar sahifa bilan birga keladi, internet kerak emas. Yozuv ochilmasa, qurilmaning o‘z ovozi ishlatiladi va bu ekranda aytiladi.</p>" + table(["Til", "Model", "Litsenziya"], [["O‘zbekcha", a("https://huggingface.co/facebook/mms-tts-uzb-script_cyrillic", "Meta MMS, mms-tts-uzb-script_cyrillic"), "CC BY-NC 4.0: faqat notijorat maqsadda"], ["Ruscha", a("https://huggingface.co/rhasspy/piper-voices", "Piper, ru_RU-dmitri-medium"), "Ovoz ma’lumotlari CC0"], ["Inglizcha", a("https://huggingface.co/rhasspy/piper-voices", "Piper, en_US-ljspeech-high"), "Ovoz ma’lumotlari jamoat mulki"]]) + "<p>O‘zbekcha ovoz litsenziyasi pullik nashrga ruxsat bermaydi. Darslik sotiladigan bo‘lsa, bu yozuvlarni diktor yoki boshqa litsenziyali ovoz bilan almashtirish kerak.</p>"))
    S.append(("talab", "3.0.0 talablari qayerda bajarilgan", table(["Talab", "Joyi", "Holat"], [
        ["Uchta bog‘langan sahifa", '<a href="mavzu-1-1.html">Mavzu bayoni</a>, <a href="mashq-1-1.html">Mashq daftari</a>, <a href="masala-1-1.html">Masalalar</a>', "Bajarildi"], ["Masalalar mashqlarni takrorlamaydi, daraja oshib boradi", _l("Har mavzuda 8 ta masala, yetti tur: sifat, son, grafik, eksperimental, hayotiy, tadqiqot, ijodiy", "В каждой теме 8 задач семи видов: качественные, расчётные, графические, экспериментальные, жизненные, исследовательские, творческие", "8 problems in every topic, of seven kinds: qualitative, numerical, graphical, experimental, real-life, research and creative"), "Bajarildi"],
        ["Har topshiriqda o‘z 3D sahnasi va ovozli shart", _l("Har mavzuda 14 ta sahna, ovoz va subtitr uch tilda, javob aytilmaydi", "В каждой теме 14 сцен, голос и субтитры на трёх языках, ответ не звучит", "14 scenes in every topic, with voice and subtitles in three languages; the answer is not given"), "Bajarildi"], ["Bosqichli yechim, «Bajardim, tekshir», birinchi muhim xato", "Har topshiriqdagi yechim daftari", "Bajarildi"], ["Uch pog‘onali yordam, o‘xshash yangi vaziyat, mulohaza", "Har topshiriq oxirida", "Bajarildi"],
        ["Haqiqiy, litsenziyasi ma’lum suratlar", '<a href="#rasmlar">Fotosuratlar jadvali</a>', "Bajarildi"], ["Ovozli laboratoriya namoyishi, keyin mustaqil ish", '<a href="mavzu-1-1.html#model3d">3D laboratoriya</a>', "Bajarildi"], ["Internetsiz va 3D siz ishlash", "Hamma fayl papka ichida, 3D ochilmasa 2D sxema", "Bajarildi"],
        ["Diktor ovozi", "Sun’iy ovoz ishlatilgan", "Diktor bilan yozilmagan"], ["Mutaxassis ko‘rigi", "Fizik, metodist, til muharriri", "O‘tkazilmagan"], ["Haqiqiy telefon va planshetlarda sinash", "Faqat kompyuterdagi brauzerda telefon o‘lchami sinalgan", "O‘tkazilmagan"]])))
    T = sinov()
    S.append(("sinov", "Sinov bayonnomasi", '<p>Faqat haqiqatda bajarilgan tekshiruvlar «O‘tdi» deb yozilgan.</p>' + table(["Tekshiruv", "Muhit", "Kutilgan", "Amaldagi", "Dalil", "Holat"], T)))
    return S
