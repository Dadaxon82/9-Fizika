"""1.1 dan boshqa mavzularning haqiqiy fotosuratlari. Fayllarni tools/fotolar2.py tayyorlaydi (KES – kesim ulushlari va eni). Mavzu matnida `@nom` bilan qo‘yiladi."""
from pathlib import Path
from PIL import Image
PAP = Path(__file__).resolve().parents[2] / "img/foto"
SA = lambda v: (f"CC BY-SA {v}", f"https://creativecommons.org/licenses/by-sa/{v}/")
BY = lambda v: (f"CC BY {v}", f"https://creativecommons.org/licenses/by/{v}/")
CC0 = ("CC0 1.0", "https://creativecommons.org/publicdomain/zero/1.0/")
PDW = ("jamoat mulki // общественное достояние // public domain", "https://creativecommons.org/publicdomain/mark/1.0/")
NASA = ("jamoat mulki (NASA) // общественное достояние (NASA) // public domain (NASA)", "https://www.nasa.gov/nasa-brand-center/images-and-media/")
N = "https://images.nasa.gov/details/"
W = "https://commons.wikimedia.org/wiki/File:"
FOTO, KES = {}, {}
OY = [x.split() for x in ("yanvar января January", "fevral февраля February", "mart марта March", "aprel апреля April", "may мая May", "iyun июня June", "iyul июля July", "avgust августа August", "sentabr сентября September", "oktabr октября October", "noyabr ноября November", "dekabr декабря December")]


def kun(s):
    """2008-11-30 → uch tildagi sana; «a» bilan boshlansa, arxivga qo‘yilgan sana."""
    a = s[0] == "a"; y, o, k = (s.lstrip("a").split("-") + ["", ""])[:3]
    if not o: z = (f"{y}-yil", f"{y} год", y)
    elif not k: u = OY[int(o) - 1]; z = (f"{y}-yil {u[0]}", f"{u[0 + 1]} {y} года", f"{u[2]} {y}")
    else: u = OY[int(o) - 1]; k = int(k); z = (f"{y}-yil {k}-{u[0]}", f"{k} {u[1]} {y} года", f"{k} {u[2]} {y}")
    return " // ".join(("arxivda " + z[0], "в архиве: " + z[1], "archived " + z[2]) if a else z)


U = lambda s: tuple(x.strip() for x in s.split("//")) if " // " in s else s


def foto(n, kesim, sana, mu, lit, manba, alt, izoh):
    """kesim – (x0, y0, x1, y1) ulushlari, nisbat 16:9 ga yaqin."""
    KES[n] = kesim; p = PAP / f"{n}.webp"; w, b = Image.open(p).size if p.exists() else (0, 0); FOTO[n] = dict(w=w, b=b, alt=alt, izoh=izoh, mu=U(mu), sana=U(kun(sana)), li=U(lit[0]), lu=lit[1], manba=manba, svg="", uzg=None)


# ——— NASA arxivi (images.nasa.gov)
foto("f_parashyut", (0, .12, 1, .84), "2008-11-30", "NASA/Tony Landis", NASA, N + "ED08-0306-09",
     "Uchish yo‘lagida kosmik kema, orqasida ochilgan tormoz parashyuti // Космический корабль на посадочной полосе, позади раскрыт тормозной парашют // A space shuttle on the runway with its drag chute open behind it",
     "Kosmik kema qo‘ngandan keyin parashyut bilan sekinlashadi. Tormoz yo‘li s = v₀²/(2a) bo‘yicha qo‘nish tezligining kvadratiga bog‘liq. // После посадки корабль тормозит парашютом. Тормозной путь s = v₀²/(2a) зависит от квадрата посадочной скорости. // After landing the shuttle brakes with a parachute. The braking distance s = v₀²/(2a) depends on the square of the landing speed.")
foto("f_quduq", (0, .06, 1, .81), "1969-03-23", "NASA, Glenn Research Center", NASA, N + "GRC-1969-C-00855",
     "Oq-qora surat: chuqur quduq ustida osilgan to‘rtburchak sinov qutisi, yonida ikki ishchi // Чёрно-белое фото: прямоугольный контейнер висит над глубокой шахтой, рядом двое рабочих // Black-and-white photo: a rectangular test box hangs over a deep shaft with two workers beside it",
     "NASA ning erkin tushirish qudug‘i, 1969-yil. Quti qo‘yib yuborilgach, 5 s erkin tushadi: h = g·t²/2 ≈ 120 m. // Шахта NASA для свободного падения, 1969 год. Отпущенный контейнер падает свободно 5 с: h = g·t²/2 ≈ 120 м. // A NASA free-fall shaft in 1969. Once released, the box falls freely for 5 s: h = g·t²/2 ≈ 120 m.")
foto("f_datchik", (0, .08, 1, .93), "2004-10-12", "NASA, Kennedy Space Center", NASA, N + "KSC-04pd2127",
     "Qo‘lqopdagi kaftda ikki mayda metall datchik va chizg‘ich // На ладони в перчатке два маленьких металлических датчика и линейка // Two tiny metal sensors and a ruler on a gloved palm",
     "Haqiqiy tezlanish datchigi, ya’ni akselerometr (chapda). Bunday datchiklar kosmik kema qanotiga o‘rnatilgan, telefondagisi esa bundan ham kichik. // Настоящий датчик ускорения, акселерометр (слева). Такие ставили на крыло космического корабля, а в телефоне датчик ещё меньше. // A real acceleration sensor, an accelerometer (left). These were fitted to a space shuttle wing; the one in a phone is even smaller.")
foto("f_dragon", (0, .08, 1, .92), "2021-08-30", "NASA, Johnson Space Center", NASA, N + "iss065e327939",
     "Yer va bulutlar ustida uchayotgan oq yuk kemasi, old tomondan // Белый грузовой корабль над Землёй и облаками, вид спереди // A white cargo spacecraft over the Earth and clouds, seen from the front",
     "Yuk kemasi kosmik stansiyaga yaqinlashyapti. Ikkalasi Yerga nisbatan taxminan 7,7 km/s, bir-biriga nisbatan esa juda sekin harakatlanadi. // Грузовой корабль подходит к станции. Относительно Земли оба летят примерно 7,7 км/с, а друг относительно друга движутся очень медленно. // A cargo ship approaches the station. Relative to the Earth both move at about 7.7 km/s, yet relative to each other they move very slowly.")
foto("f_voyager", (0, .24, 1, .68), "1977-08-27", "NASA, Kennedy Space Center", NASA, N + "101-KSC-77P-229",
     "Oq-qora surat: yig‘ish binosida katta likopsimon antennali zond // Чёрно-белое фото: зонд с большой тарелкой-антенной в сборочном цехе // Black-and-white photo: a probe with a large dish antenna in the assembly building",
     "Voyager 1 uchirilishidan to‘qqiz kun oldin. Hozir u shu katta antenna bilan bizga signal yuborib, inersiya bo‘yicha uchmoqda. // Voyager 1 за девять дней до запуска. Сейчас он летит по инерции и шлёт сигналы этой большой антенной. // Voyager 1 nine days before launch. Today it coasts by inertia and sends signals with this large antenna.")
foto("f_sls", (0, 0, 1, .92), "2022-11-16", "NASA/Joel Kowsky", NASA, N + "NHQ202211160002",
     "Tungi start: baland raketa yorqin alanga va tutun ustida ko‘tarilyapti // Ночной старт: высокая ракета поднимается над ярким пламенем и дымом // Night launch: a tall rocket rises above bright flame and smoke",
     "Artemis I starti. Raketa ko‘tarilishi uchun dvigatellar kuchi og‘irlik kuchidan katta bo‘lishi kerak: a = (F − mg)/m. // Старт Artemis I. Чтобы ракета поднялась, тяга двигателей должна быть больше силы тяжести: a = (F − mg)/m. // The Artemis I launch. To lift off, engine thrust must exceed the force of gravity: a = (F − mg)/m.")
foto("f_robot", (0, .12, 1, .82), "2004-03-01", "NASA, Johnson Space Center", NASA, N + "jsc2004e03468",
     "Robot qo‘li metall ilgakni barmoqlari bilan ushlab turibdi // Рука робота держит пальцами металлический карабин // A robotic hand grips a metal hook with its fingers",
     "Robonaut robotining qo‘li. Buyumni tushirmaslik va ezib qo‘ymaslik uchun barmoqlar kuchni o‘lchab turishi kerak. // Рука робота Robonaut. Чтобы не уронить и не раздавить предмет, пальцы должны измерять силу. // The hand of the Robonaut robot. To avoid dropping or crushing an object, the fingers must measure force.")
foto("f_yuk", (0, .14, 1, .98), "2010-02-10", "NASA/Dominic Hart", NASA, N + "ARC-2010-ACD10-0020-034",
     "Ulkan shamol tunnelida turgan qizil yuk mashinasi // Красный грузовик с прицепом в огромной аэродинамической трубе // A red semi-trailer truck in a huge wind tunnel",
     "Yuk mashinasi NASA ning shamol tunnelida. Bu yerda havo qarshiligi o‘lchanadi: u ham kuchlar tenglamasiga kiradi. // Грузовик в аэродинамической трубе NASA. Здесь измеряют сопротивление воздуха: оно тоже входит в уравнение сил. // A truck in a NASA wind tunnel. Air resistance is measured here: it is part of the force equation too.")
foto("f_top", (0, .07, 1, .92), "2017-01-21", "NASA, Johnson Space Center", NASA, N + "iss050e033912",
     "Kosmik stansiya derazasi oldida havoda muallaq turgan futbol to‘pi, tashqarida Yer // Футбольный мяч парит у окна космической станции, за окном Земля // A football floats at a space station window with the Earth outside",
     "Vaznsizlikda to‘p muallaq turadi. Og‘irlik kuchi yo‘qolgan emas: to‘p, stansiya va odamlar birga erkin tushyapti. // В невесомости мяч парит. Сила тяжести не исчезла: мяч, станция и люди вместе свободно падают. // In weightlessness the ball floats. Gravity has not vanished: the ball, the station and the crew are in free fall together.")
foto("f_yerbotishi", (0, .1, 1, .94), "2026-04-06", "NASA, Artemis II ekipaji // NASA, экипаж Artemis II // NASA, Artemis II crew", NASA, N + "art002e021278",
     "Oyning kulrang ufqi ortida yarmi ko‘ringan ko‘k Yer // Голубая Земля наполовину скрыта за серым горизонтом Луны // The blue Earth half hidden behind the grey horizon of the Moon",
     "Artemis II ekipaji 2026-yil 6-aprelda olgan surat: Yer Oy ufqi ortiga botyapti. Yer va Oyni tortishish kuchi bir-biriga bog‘lab turadi. // Снимок экипажа Artemis II 6 апреля 2026 года: Земля заходит за горизонт Луны. Землю и Луну связывает сила тяготения. // Taken by the Artemis II crew on 6 April 2026: the Earth sets behind the Moon’s horizon. Gravity binds the Earth and the Moon.")
foto("f_oy", (0, .2, 1, .7625), "2015-08-05", "NASA/NOAA", NASA, N + "from-a-million-miles-away-nasa-camera-shows-moon-crossing-face-of-earth_20129140980_o",
     "Yorug‘ Yer diski oldidan o‘tayotgan kulrang Oy // Серая Луна проходит перед освещённым диском Земли // The grey Moon passes in front of the sunlit Earth",
     "DSCOVR apparati 1,5 million km dan olgan surat: Oy Yer oldidan o‘tyapti. Oyni aylana bo‘ylab Yerning tortishish kuchi ushlab turadi. // Снимок аппарата DSCOVR с 1,5 млн км: Луна проходит перед Землёй. На орбите её удерживает притяжение Земли. // Taken by DSCOVR from 1.5 million km: the Moon crosses the Earth. The Earth’s gravity keeps it in orbit.")
foto("f_orion", (0, .1, 1, .94), "2016-04-06", "NASA/David C. Bowman", NASA, N + "jsc2022e044939",
     "Konussimon kapsula suvga urilib, atrofga suv sachratyapti // Конусная капсула ударяется о воду, летят брызги // A cone-shaped capsule hits the water and throws up spray",
     "Orion kapsulasining suvga urilish sinovi, ichida manekenlar bor. Suv kapsulani uzoqroq vaqtda to‘xtatadi, shuning uchun o‘rtacha kuch kichrayadi. // Испытание капсулы Orion ударом о воду, внутри манекены. Вода останавливает её дольше, поэтому средняя сила меньше. // A water impact test of the Orion capsule with crash dummies inside. Water stops it over a longer time, so the average force is smaller.")
foto("f_dart", (0, .05, 1, .89), "2021-10-04", "USSF 30th Space Wing", NASA, N + "KSC-20211004-PH-ANT01_0044",
     "Oltinrang folga bilan o‘ralgan kosmik apparat, yonida ikki yig‘ilgan quyosh paneli // Космический аппарат в золотистой фольге, по бокам две свёрнутые солнечные панели // A spacecraft wrapped in golden foil with two rolled-up solar arrays",
     "DART apparati uchirilishidan oldin. 2022-yilda u Dimorfos asteroidiga urilib, o‘z impulsini unga berdi. // Аппарат DART перед запуском. В 2022 году он врезался в астероид Диморф и передал ему свой импульс. // The DART spacecraft before launch. In 2022 it struck the asteroid Dimorphos and transferred its momentum to it.")
foto("f_poyezd", (0, .1, 1, .94), "2008-03-05", "NASA, Kennedy Space Center", NASA, N + "KSC-08pd0637",
     "Temir yo‘lda bir-biriga ulangan oq yuk vagonlari // Сцепленные белые грузовые вагоны на рельсах // White freight wagons coupled together on a railway",
     "Raketa qismlarini tashiydigan poyezd. Vagonlar ulanganda birga harakatlanadi, umumiy tezlik impuls saqlanishidan topiladi. // Поезд, перевозящий части ракеты. После сцепки вагоны движутся вместе, общую скорость находят из сохранения импульса. // A train carrying rocket segments. Coupled wagons move together, and momentum conservation gives their common speed.")
foto("f_falcon", (0, .1, 1, .94), "2024-09-28", "NASA/Kim Shiflett", NASA, N + "KSC-20240928-PH-KLS03_0159",
     "Raketa bosqichi alanga chiqarib, daraxtlar ortidagi maydonga tik qo‘nyapti // Ступень ракеты с пламенем вертикально садится за деревьями // A rocket stage with a flame lands upright behind the trees",
     "Falcon 9 raketasining birinchi bosqichi qaytib qo‘nyapti. Dvigatel gazni pastga otadi, reaktiv kuch bosqichni sekinlashtiradi. // Первая ступень Falcon 9 возвращается. Двигатель выбрасывает газ вниз, и реактивная сила тормозит ступень. // The first stage of a Falcon 9 returns. The engine throws gas downward and the reaction force slows the stage.")
foto("f_shamol", (0, .05, 1, .8), "1979-06-23", "NASA, Glenn Research Center", NASA, N + "GRC-1979-C-02503",
     "Tog‘ yonbag‘ridagi ikki parrakli baland shamol turbinasi // Высокая ветряная турбина с двумя лопастями на горном склоне // A tall two-bladed wind turbine on a mountainside",
     "2000 kW li sinov turbinasi, 1979-yil. Parraklar harakatlanayotgan havoning kinetik energiyasini oladi: Eₖ = mv²/2. // Опытная турбина на 2000 кВт, 1979 год. Лопасти забирают кинетическую энергию движущегося воздуха: Eₖ = mv²/2. // A 2000 kW test turbine in 1979. Its blades take kinetic energy from moving air: Eₖ = mv²/2.")
foto("f_sham", (.055, .12, .93, .84), "a2004-05-01", "NASA, Glenn Research Center", NASA, N + "GRC-1998-C-00486",
     "Chapda uzun sariq sham alangasi, o‘ngda kichik ko‘k yarim shar shaklidagi alanga // Слева вытянутое жёлтое пламя свечи, справа маленькое голубое полукруглое // Left: a long yellow candle flame; right: a small blue dome-shaped flame",
     "Sham alangasi: chapda Yerda, o‘ngda vaznsizlikda. Yerda issiq gaz yuqoriga ko‘tarilib, alangani cho‘zadi: issiqlikning bir qismi gazni harakatlantiradi. // Пламя свечи: слева на Земле, справа в невесомости. На Земле горячий газ поднимается и вытягивает пламя: часть тепла приводит газ в движение. // A candle flame: on Earth (left) and in weightlessness (right). On Earth hot gas rises and stretches the flame: part of the heat sets the gas in motion.")
foto("f_turboreaktiv", (0, .08, 1, .83), "2015-09-14", "NASA, Glenn Research Center", NASA, N + "GRC-2015-C-04208",
     "Shamol tunnelida turgan samolyot dvigateli modeli, oldida parraklar ko‘rinadi // Модель авиационного двигателя в аэродинамической трубе, спереди видны лопатки // A model aircraft engine in a wind tunnel with fan blades visible at the front",
     "Samolyot dvigateli modeli sinovda. U ham issiqlik mashinasi: gaz qiziydi, kengayadi va turbinani aylantiradi. // Испытание модели авиадвигателя. Это тоже тепловая машина: газ нагревается, расширяется и вращает турбину. // Testing a model aircraft engine. It is a heat engine too: gas is heated, expands and spins a turbine.")
foto("f_ferma", (0, 0, .498, .65), "2015-03-12", "NASA/METI/ASTER", NASA, N + "PIA19268",
     "Kosmosdan ko‘rinish: och rangli cho‘lda to‘q rangli quyosh panellari maydoni // Вид из космоса: тёмное поле солнечных панелей в светлой пустыне // View from space: a dark field of solar panels in a pale desert",
     "Kaliforniyadagi 550 MW li quyosh stansiyasi kosmosdan. Panellar 16 km² maydonni egallagan. // Солнечная станция мощностью 550 МВт в Калифорнии из космоса. Панели занимают 16 км². // A 550 MW solar plant in California from space. Its panels cover 16 km².")
foto("f_muz", (0, .12, 1, .96), "2010-07-03", "NASA/Kathryn Hansen", NASA, N + "201007040006HQ",
     "Arktika dengiz muzida erigan suv ko‘lmaklari, uzoqda odamlar // Лужи талой воды на морском льду Арктики, вдали люди // Pools of meltwater on Arctic sea ice with people in the distance",
     "Arktikada muz ustidagi erigan suv. Oq muz quyosh nurini qaytaradi, to‘q suv esa yutadi, shuning uchun isish tezlashadi. // Талая вода на льду Арктики. Белый лёд отражает солнечный свет, а тёмная вода поглощает, поэтому потепление ускоряется. // Meltwater on Arctic ice. White ice reflects sunlight while dark water absorbs it, so warming speeds up.")
foto("f_avtobus", (0, .1, 1, .95), "1999-10-25", "NASA, Kennedy Space Center", NASA, N + "KSC-99pp1252",
     "Ustiga «Zero emission» deb yozilgan yashil-oq avtobus yo‘lda // Бело-зелёный автобус с надписью «Zero emission» на дороге // A green and white bus marked “Zero emission” on the road",
     "Vodorodli yoqilg‘i elementida yuradigan avtobus, 1999-yil. Uning quvuridan karbonat angidrid emas, suv bug‘i chiqadi. // Автобус на водородных топливных элементах, 1999 год. Из его трубы выходит не углекислый газ, а водяной пар. // A hydrogen fuel-cell bus in 1999. Its exhaust is water vapour, not carbon dioxide.")
foto("f_aerogel", (0, .1, 1, .88), "a1997-03-05", "NASA, Marshall Space Flight Center", NASA, N + "9701879",
     "Ikki barmoq orasida ushlangan tiniq ko‘kish aerogel bo‘lagi // Прозрачный голубоватый кусочек аэрогеля между двумя пальцами // A clear bluish piece of aerogel held between two fingers",
     "Aerogel deyarli havodan iborat qattiq modda. U issiqlikni juda yomon o‘tkazadi, shuning uchun yaxshi izolyatsiya bo‘ladi. // Аэрогель это твёрдое вещество, почти целиком состоящее из воздуха. Он очень плохо проводит тепло и служит хорошей изоляцией. // Aerogel is a solid made almost entirely of air. It conducts heat very poorly, so it is a good insulator.")
foto("f_seys", (0, .43, 1, 1), "2019-04-23", "NASA/JPL-Caltech", NASA, N + "PIA23177",
     "Mars tuprog‘ida turgan kumushrang gumbaz, ustida robot qo‘li // Серебристый купол на грунте Марса, над ним рука робота // A silvery dome on Martian soil under a robotic arm",
     "Marsdagi seysmometr shu gumbaz ostida. U Mars ichidan keladigan bo‘ylama va ko‘ndalang to‘lqinlarni yozib oldi. // Под этим куполом сейсмометр на Марсе. Он записывал продольные и поперечные волны из недр планеты. // A seismometer on Mars sits under this dome. It recorded longitudinal and transverse waves from inside the planet.")
foto("f_oydagi", (0, .05, 1, .62), "1969-07-20", "NASA, Apollo 11 ekipaji // NASA, экипаж Apollo 11 // NASA, Apollo 11 crew", NASA, N + "6900957",
     "Oq-qora surat: Oy yuzasida ikki asbob ko‘tarib ketayotgan kosmonavt // Чёрно-белое фото: астронавт несёт два прибора по поверхности Луны // Black-and-white photo: an astronaut carries two instruments on the Moon",
     "Kosmonavt Oyga asboblarni olib ketyapti, ulardan biri lazer qaytargichi. Yerdan yuborilgan nur undan 2,5 s da qaytadi: s = c·t/2. // Астронавт несёт приборы, один из них лазерный отражатель. Луч с Земли возвращается от него за 2,5 с: s = c·t/2. // The astronaut carries instruments, one of them a laser reflector. A beam from Earth returns from it in 2.5 s: s = c·t/2.")
foto("f_kamalak", (0, .1, 1, .94), "2022-06-12", "NASA/Ben Smegelsky", NASA, N + "KSC-20220612-PH-JBS01_0008",
     "Yashil dala va yo‘l ustida kamalak // Радуга над зелёным полем и дорогой // A rainbow over a green field and a road",
     "Kamalak yomg‘ir tomchilarida nur sinishidan hosil bo‘ladi. Har rang suvda o‘z ko‘rsatkichi bilan sinadi. // Радуга возникает из-за преломления света в каплях дождя. У каждого цвета в воде свой показатель преломления. // A rainbow forms when light refracts in raindrops. Each colour has its own refractive index in water.")
foto("f_tolachiroq", (0, .1, 1, .94), "2024-04-01", "NASA/Steve Freeman", NASA, N + "AFRC2024-0047-03",
     "Soch tolasidek ingichka shisha tola uchida qizil nuqta porlayapti, yonida qo‘l // На конце тонкого стекловолокна светится красная точка, рядом рука // A red dot glows at the tip of a hair-thin glass fibre beside a hand",
     "Qizil nur tola ichida qamalib, uning uchidan chiqyapti. Muhandislar shunday tola bilan qanot egilishini o‘lchaydi. // Красный свет заперт внутри волокна и выходит с его конца. Таким волокном инженеры измеряют изгиб крыла. // Red light is trapped in the fibre and leaves at its end. Engineers use such fibres to measure how a wing bends.")
foto("f_galaktika", (.17, .28, .86, .67), "a2017-12-08", "NASA/ESA, Hubble", NASA, N + "GSFC_20171208_Archive_e000791",
     "Qora osmonda ikki sariq galaktika va ular atrofida yoysimon nurlar, kulib turgan yuzga o‘xshaydi // Две жёлтые галактики и световые дуги вокруг них похожи на улыбающееся лицо // Two yellow galaxies with arcs of light around them look like a smiling face",
     "Tabiatdagi «linza»: galaktikalar to‘dasi tortishishi bilan orqadagi yorug‘likni buradi, tasvir yoy bo‘lib cho‘ziladi. Shisha linza nurni sinish hisobiga buradi. // Природная «линза»: скопление галактик притяжением изгибает свет, и изображение вытягивается в дугу. Стеклянная линза поворачивает лучи за счёт преломления. // A natural “lens”: a galaxy cluster bends light by gravity and the image is stretched into an arc. A glass lens bends rays by refraction.")
foto("f_costar", (0, .1, 1, .95), "2009-05-16", "NASA, Johnson Space Center", NASA, N + "s125e008116",
     "Ochiq kosmosda kosmonavt katta metall qutini ushlab turibdi // Астронавт в открытом космосе держит большой металлический ящик // A spacewalking astronaut holds a large metal box",
     "Hubble teleskopining «ko‘zoynagi». Bosh ko‘zgu noto‘g‘ri silliqlangani uchun tasvir xira edi, shu qutidagi tuzatuvchi ko‘zgular uni tiniqlashtirgan. // «Очки» телескопа Hubble. Из-за ошибки шлифовки зеркала изображение было размытым, корректирующие зеркала из этого ящика сделали его чётким. // The “spectacles” of the Hubble telescope. Its main mirror was ground wrongly and images were blurred; corrective mirrors in this box sharpened them.")
foto("f_stol", (0, .07, 1, 1), "2022-09", "NASA/JPL-Caltech", NASA, N + "PIA25439",
     "Toza xonada oq kiyimli muhandis va ustida linza hamda ko‘zgular terilgan stol // Инженер в белом костюме в чистой комнате у стола с линзами и зеркалами // An engineer in a white suit in a clean room beside a table of lenses and mirrors",
     "Kosmik teleskop asbobining optik stoli. Linza va ko‘zgular aniq joyga qo‘yiladi: maktab skameykasidagi ish ham shu tartibda bajariladi. // Оптический стол прибора космического телескопа. Линзы и зеркала ставят точно на места, как и на школьной скамье. // The optical bench of a space telescope instrument. Lenses and mirrors are placed precisely, just as on a school bench.")
foto("f_torparda", (0, .1, 1, .94), "2021-05-12", "NASA, Johnson Space Center", NASA, N + "iss065e045357",
     "Qizil ko‘ylakli kosmonavt ko‘z tekshiradigan asbobga qarayapti // Астронавт в красной рубашке смотрит в прибор для осмотра глаз // An astronaut in a red shirt looks into an eye-scanning device",
     "Kosmonavt to‘r pardasini tekshirtiryapti. Uzoq vaznsizlikda ko‘z shakli o‘zgarishi va ko‘rish yomonlashishi mumkin. // Астронавт проверяет сетчатку. В долгой невесомости форма глаза может измениться, и зрение ухудшается. // An astronaut has the retina scanned. In long weightlessness the eye can change shape and vision may get worse.")
foto("f_kozgu", (0, .06, 1, .94), "a2017-12-08", "NASA, Goddard Space Flight Center", NASA, N + "GSFC_20171208_Archive_e001822",
     "Oq kiyimli ishchilar yaltiroq ko‘zgu detalini tekshiryapti // Специалисты в белых костюмах проверяют деталь зеркала // Technicians in white suits inspect a mirror part",
     "Webb teleskopining ikkilamchi ko‘zgusi ustida ish. U millionda bir duymdan ham aniqroq silliqlangan. // Работа над вторичным зеркалом телескопа Webb. Его отшлифовали точнее одной миллионной дюйма. // Work on the secondary mirror of the Webb telescope. It was polished to better than a millionth of an inch.")
foto("f_vizor", (0, .02, 1, .84), "2001-04-22", "NASA, Johnson Space Center", NASA, N + "iss002e5904",
     "Skafandr dubulg‘asining oltin tusli oynasi, unda deraza aksi ko‘rinadi // Золотистое стекло шлема скафандра, в нём отражается окно // The golden visor of a spacesuit helmet with a window reflected in it",
     "Dubulg‘a oynasiga yupqa oltin qatlam surtilgan. U yorug‘likning bir qismini o‘tkazadi, ko‘p qismini va issiqlik nurini qaytaradi. // На стекло шлема нанесён тонкий слой золота. Он пропускает часть света, а большую часть и тепловое излучение отражает. // The visor carries a thin gold layer. It lets some light through and reflects most of it, including heat radiation.")
foto("f_antenna", (0, .1, 1, .85), "2022-03-16", "NASA/JPL-Caltech", NASA, N + "PIA25136",
     "Tepalik oldida turgan ulkan oq likopsimon antenna // Огромная белая параболическая антенна на фоне холма // A huge white dish antenna in front of a hill",
     "Madrid yaqinidagi 34 metrli antenna uzoq kosmik apparatlar bilan radioto‘lqinda gaplashadi. Likop kuchsiz signalni bitta nuqtaga yig‘adi. // Антенна диаметром 34 м под Мадридом связывается с далёкими аппаратами по радио. Тарелка собирает слабый сигнал в одну точку. // A 34 m antenna near Madrid talks to distant spacecraft by radio. The dish gathers a weak signal to a single point.")
foto("f_qutb", (0, .02, 1, .84), "2010-05-29", "NASA, Johnson Space Center", NASA, N + "iss023e058455",
     "Kosmosdan ko‘ringan yashil qutb yog‘dusi // Зелёное полярное сияние, вид из космоса // A green aurora seen from space",
     "Qutb yog‘dusi. Zarralar kislorod atomini uyg‘otadi, elektron pastroq sathga qaytganda atom aynan yashil nur chiqaradi. // Полярное сияние. Частицы возбуждают атом кислорода, и при возврате электрона на нижний уровень он излучает именно зелёный свет. // An aurora. Particles excite oxygen atoms, and when an electron drops to a lower level the atom emits exactly this green light.")
foto("f_dozimetr", (0, .08, 1, .93), "a2015-07-10", "NASA, Johnson Space Center", NASA, N + "jsc2002e20491",
     "Kichik oq nurlanish o‘lchagichi, yonida 10 mm li masshtab // Маленький белый датчик излучения и масштаб 10 мм // A small white radiation monitor with a 10 mm scale",
     "Kosmik stansiyadagi nurlanish o‘lchagichi. Uning ichidagi kristall dozani yig‘ib boradi, keyin Yerda o‘qiladi. // Датчик излучения с космической станции. Кристалл внутри накапливает дозу, её считывают на Земле. // A radiation monitor from the space station. A crystal inside accumulates the dose, which is read back on Earth.")
foto("f_reaktor", (0, .08, 1, .83), "a2016-11-09", "NASA, Glenn Research Center", NASA, N + "GRC-2015-C-06315",
     "Laboratoriyada texnik katta metall energiya qurilmasi ustida ishlayapti // Техник работает с большой металлической энергетической установкой // A technician works on a large metal power unit in a laboratory",
     "Oy yoki Marsdagi kichik reaktor uchun sinov qurilmasi. Bu yerda issiqlikni tokka aylantiradigan qism tekshirilgan, reaktorning o‘zi yo‘q. // Испытательная установка для малого реактора на Луне или Марсе. Здесь проверяли часть, превращающую тепло в ток, самого реактора нет. // A test unit for a small reactor on the Moon or Mars. It tested the part that turns heat into electricity; there is no reactor here.")
foto("f_koinot", (0, .2, 1, .75), "1996-01-15", "NASA/JPL/STScI, Hubble Deep Field Team", NASA, N + "PIA12110",
     "Qora fonda yuzlab rang-barang galaktikalar // Сотни разноцветных галактик на чёрном фоне // Hundreds of colourful galaxies on a black background",
     "Hubble olgan osmonning mitti bo‘lagi: deyarli har bir dog‘ alohida galaktika. Ularda ham biz bilgan fizika qonunlari ishlaydi. // Крошечный участок неба, снятый Hubble: почти каждое пятно отдельная галактика. Там действуют те же законы физики. // A tiny patch of sky taken by Hubble: nearly every spot is a separate galaxy. The same laws of physics work there.")
foto("f_mmu", (0, .04, 1, .6025), "1984-02-07", "NASA, Johnson Space Center", NASA, N + "S84-27031",
     "Yer ustida, qora kosmosda yolg‘iz suzayotgan kosmonavt // Одинокий астронавт парит в чёрном космосе над Землёй // A lone astronaut floats in black space above the Earth",
     "Kosmonavt arqonsiz uchyapti. Orqasidagi qurilma gazni bir tomonga otadi, gaz esa kosmonavtni teskari tomonga itaradi. // Астронавт летит без троса. Ранец за спиной выбрасывает газ в одну сторону, а газ толкает астронавта в другую. // The astronaut flies without a tether. The backpack throws gas one way and the gas pushes the astronaut the other way.")
foto("f_togon", (0, .06, 1, .92), "2005-05-24", "NASA, Johnson Space Center", NASA, N + "iss011e09913",
     "Kosmosdan ko‘rinish: shahar yonida keng suv ombori ingichka to‘g‘onda tugab, daryo davom etgan // Вид из космоса: широкое водохранилище у города заканчивается тонкой плотиной, дальше течёт река // View from space: a wide reservoir beside a city ends at a thin dam and the river continues",
     "Irkutsk shahridagi Angara daryosi. Keng suv ombori to‘g‘on bilan ushlab turiladi: ko‘tarilgan suvning potensial energiyasi Eₚ = mgh. // Река Ангара в Иркутске. Широкое водохранилище удерживает плотина: у поднятой воды есть потенциальная энергия Eₚ = mgh. // The Angara river in Irkutsk. A dam holds back the wide reservoir: the raised water has potential energy Eₚ = mgh.")
foto("f_osma", (0, .1, 1, .94), "2016-04-06", "NASA/David C. Bowman", NASA, N + "jsc2022e044942",
     "Suv havzasi ustiga osilgan oq konussimon kapsula // Белая конусная капсула висит над бассейном // A white cone-shaped capsule hangs above a water basin",
     "Orion kapsulasi sinovdan oldin. Qo‘yib yuborilsa, potensial energiyasi kinetik energiyaga aylanadi: mgh = mv²/2. // Капсула Orion перед испытанием. Когда её отпустят, потенциальная энергия перейдёт в кинетическую: mgh = mv²/2. // The Orion capsule before a test. Once released, its potential energy turns into kinetic energy: mgh = mv²/2.")
foto("f_minora", (0, .29, 1, .665), "2016-04-06", "NASA/David C. Bowman", NASA, N + "jsc2022e044943",
     "Baland po‘lat ustunlar orasida arqonda osilgan sinov kapsulasi va suv havzasi // Испытательная капсула на тросах между высокими стальными опорами и бассейн // A test capsule hangs on cables between tall steel towers above a basin",
     "Muhandislar tajribasi ham siznikiga o‘xshaydi: tushish balandligi oldindan tanlanadi, tezlik esa kamera va datchik bilan o‘lchanadi. // Опыт инженеров похож на ваш: высоту падения выбирают заранее, а скорость измеряют камерой и датчиками. // The engineers’ experiment resembles yours: the drop height is chosen in advance and speed is measured with cameras and sensors.")
foto("f_olov", (0, .06, 1, .9), "2021-01-16", "NASA/Danny Nowlin", NASA, N + "SSC20210116_GR8423",
     "Sinov minorasidan otilib chiqayotgan ulkan oq bug‘ buluti, oldida suv // Огромное белое облако пара вырывается из испытательного стенда, впереди вода // A huge white steam cloud bursts from a test stand with water in front",
     "Raketa dvigatellari joyida sinalyapti. Yoqilg‘i energiyasining bir qismi gazning kinetik energiyasiga aylanadi, qolgani issiqlik bo‘lib ketadi. // Испытание ракетных двигателей на стенде. Часть энергии топлива переходит в кинетическую энергию газа, остальное уходит теплом. // Rocket engines tested on a stand. Part of the fuel energy becomes kinetic energy of the gas; the rest leaves as heat.")
foto("f_dvigatel", (0, .12, 1, .87), "1974-10-23", "NASA, Glenn Research Center", NASA, N + "GRC-1974-C-03151",
     "Laboratoriyadagi katta samolyot dvigateli, oldida chizma ushlagan ikki muhandis // Большой авиационный двигатель в лаборатории, перед ним два инженера с чертежом // A large aircraft engine in a laboratory with two engineers holding a drawing",
     "Turboreaktiv dvigatel sinov xonasida. Muhandislar yoqilg‘i sarfini va foydali ishni o‘lchaydi, FIK shu ikki sondan topiladi. // Турбореактивный двигатель в испытательной камере. Инженеры измеряют расход топлива и полезную работу: из них находят КПД. // A turbofan engine in a test chamber. Engineers measure fuel use and useful work, and efficiency follows from the two.")
foto("f_panel", (0, .1, 1, .94), "2021-05-27", "NASA/Frank Michaux", NASA, N + "KSC-20210527-PH-FMX01_0100",
     "Ko‘k osmon ostida qator quyosh panellari yaltirab turibdi // Ряд солнечных панелей блестит под голубым небом // A row of solar panels gleams under a blue sky",
     "74,5 MW li quyosh stansiyasining panellari. Ular Quyoshga qaratib qiya qo‘yiladi, shunda nur yuzaga tikroq tushadi. // Панели солнечной станции мощностью 74,5 МВт. Их наклоняют к Солнцу, чтобы лучи падали отвеснее. // Panels of a 74.5 MW solar plant. They are tilted towards the Sun so that light falls on them more directly.")
foto("f_suvkozgu", (0, .1, 1, .945), "2007-01-27", "NASA, Kennedy Space Center", NASA, N + "KSC-07PD-0181",
     "Tinch suvda yodgorlik va daraxtlarning teskari aksi ko‘rinadi // В спокойной воде видно перевёрнутое отражение памятника и деревьев // Still water shows an upside-down reflection of a monument and trees",
     "Tinch suv yassi ko‘zgu kabi ishlaydi: tushish burchagi qaytish burchagiga teng, tasvir teskari ko‘rinadi. // Спокойная вода работает как плоское зеркало: угол падения равен углу отражения, изображение перевёрнуто. // Still water works like a plane mirror: the angle of incidence equals the angle of reflection and the image is upside down.")
foto("f_periskop", (.545, .33, 1, .712), "2016-12-12", "NASA/Kim Shiflett", NASA, N + "KSC-20161212-PH_KLS02_0212",
     "Devordagi periskopning okulyari va uni burab turgan qo‘l // Окуляр перископа и рука, которая его поворачивает // The eyepiece of a periscope and a hand turning it",
     "Raketa uchirish maydonidagi eski periskop. Ikki ko‘zgu yoki prizma nurni ikki marta buradi, odam boshpanadan chiqmay tashqarini ko‘radi. // Старый перископ на стартовой площадке. Два зеркала или призмы дважды поворачивают луч, и человек видит, что снаружи, не выходя из укрытия. // An old periscope at a launch site. Two mirrors or prisms turn the light twice, so a person sees outside without leaving the shelter.")
foto("f_ekran", (.18, .03, .93, .66), "2009-04-19", "NASA, Stennis Space Center", NASA, N + "SSC-20090419-S00576",
     "Muzeyda sharsimon ekranga tushirilgan Yerning yorqin tasviri // Яркое изображение Земли на шарообразном экране в музее // A bright image of the Earth on a spherical screen in a museum",
     "To‘rtta proyektor Yer tasvirini shar shaklidagi ekranga tushiryapti. Proyektor linzasi kichik kadrning haqiqiy, kattalashgan tasvirini hosil qiladi. // Четыре проектора дают изображение Земли на шарообразном экране. Линза проектора создаёт действительное увеличенное изображение маленького кадра. // Four projectors cast an image of the Earth onto a spherical screen. A projector lens forms a real, enlarged image of a small frame.")
# ——— Wikimedia Commons
foto("f_start", (0, .27, 1, .97), "2019-02-23", "Muzigumede", SA("4.0"), W + "Get_set.jpg",
     "Yugurish yo‘lagida start holatida turgan sportchilar // Бегуны в стартовой позиции на дорожке стадиона // Runners in the starting position on a track",
     "Start oldidan tezlik nol. Bir-ikki soniyada yuguruvchi 8–9 m/s ga chiqadi, tezlanish eng katta payt shu. // Перед стартом скорость равна нулю. За пару секунд бегун набирает 8–9 м/с, и ускорение в это время наибольшее. // Before the start the speed is zero. Within a couple of seconds the runner reaches 8–9 m/s, and acceleration is greatest then.")
foto("f_tezlikolchagich", (0, .06, 1, .9), "2016-06-03", "Biser Todorov", SA("4.0"), W + "Bike_speedometer.jpg",
     "Mototsiklning dumaloq tezlik o‘lchagichi, qizil strelka nol yaqinida // Круглый спидометр мотоцикла, красная стрелка около нуля // A round motorcycle speedometer with its red needle near zero",
     "Spidometr shu lahzadagi tezlikni ko‘rsatadi. Ko‘rsatkichni har soniyada yozib borsangiz, tezlik–vaqt grafigi chiqadi. // Спидометр показывает скорость в данный момент. Если записывать показания каждую секунду, получится график скорости. // A speedometer shows the speed at this moment. Record it every second and you get a speed–time graph.")
foto("f_metro", (0, .13, 1, .88), "2024-04-15", "Alpasli", CC0, W + "Milliy_bog%CA%BB_metro_bekati_13.jpg",
     "Toshkent metrosining «Milliy bog‘» bekati, ustunlar orasidagi uzun platforma // Станция «Миллий бог» ташкентского метро, длинная платформа между колоннами // Milliy Bog station of the Tashkent metro: a long platform between columns",
     "Toshkent metrosining «Milliy bog‘» bekati. Poyezd bekatlar orasida tezlashadi, tekis yuradi va tormozlanadi: grafigi trapetsiya. // Станция «Миллий бог» в Ташкенте. Между станциями поезд разгоняется, едет равномерно и тормозит: график похож на трапецию. // Milliy Bog station in Tashkent. Between stations a train speeds up, moves steadily and brakes, so its graph is a trapezium.")
foto("f_bremen", (0, .1, 1, .95), "2013-01-12", "Dirk Duckhorn", SA("2.0"), W + "Fallturm_Bremen_(2013)-02.jpg",
     "Tunda yoritilgan baland oq minora // Высокая белая башня с подсветкой ночью // A tall white tower lit up at night",
     "Bremendagi erkin tushirish minorasi. Kapsula ichkaridagi havosi so‘rilgan naydan tushadi, tashqaridan bu oddiy minora. // Башня свободного падения в Бремене. Капсула падает внутри, в трубе с откачанным воздухом. // The free-fall tower in Bremen. The capsule drops inside, in a tube with the air pumped out.")
foto("f_shinaizi", (0, 0, 1, 1), "2017-05-15", "Santeri Viinamäki", SA("4.0"), W + "Skidmarks_on_asphalt_20170515.jpg",
     "Asfaltda egri-bugri qora shina izlari // Изогнутые чёрные следы шин на асфальте // Curved black tyre marks on asphalt",
     "Asfaltdagi iz sirpanish ishqalanishidan qolgan: g‘ildirak dumalamay sirpangan va rezina yeyilgan. // Следы оставило трение скольжения: колесо не катилось, а скользило, и резина стиралась. // These marks were left by sliding friction: the wheel slid instead of rolling and the rubber wore off.")
foto("f_vantli", (0, .08, 1, .92), "2020-12-23", "Guilhem Vellut", BY("2.0"), W + "Pont_Aval_@_Bonneville_(51029538812).jpg",
     "Baland ustundan tortilgan po‘lat arqonlarda osilgan ko‘prik va piyodalar yo‘lagi // Мост на стальных тросах, натянутых от высокой опоры, и пешеходная дорожка // A bridge held by steel cables from a tall pylon, with a footpath",
     "Vantli ko‘prik. Har bir qiya arqon kuchining tik tashkil etuvchisi yo‘lakni ko‘taradi, yotiq tashkil etuvchilar esa ikki tomonda muvozanatlashadi. // Вантовый мост. Вертикальная составляющая силы каждого троса держит дорогу, а горизонтальные уравновешиваются с двух сторон. // A cable-stayed bridge. The vertical component of each cable force holds up the deck while the horizontal ones balance on both sides.")
