"""Interaktiv modellar ma'lumotlari: «Umumiy fizika» darsligidan (github.com/Dadaxon82/Umumiy-fizika) olingan.
SIM3D — ma'ruza 3D modellari (sahna turi), LAB3D — laboratoriya 3D modellari, TOURS — 2D simulyatorlarning ovozli namoyishi."""

SIM3D = {'molekula': {'app': 'molekula-modellari.html',
              'tour': 'molekula',
              'hint': 'Model o‘zi parametrlarni o‘zgartirib, Maksvell taqsimoti, gaz bosimi, Broun harakati va diffuziyani namoyish qiladi; so‘ng boshqaruv '
                      'sizga o‘tadi.',
              'title': 'Interaktiv model: molekulalar harakati va Maksvell taqsimoti (3D)',
              'text': 'Three.js asosidagi 3D model, to‘rt sahna. «Maksvell taqsimoti»: idishdagi yuzlab molekulalar o‘zaro va devorlar bilan elastik '
                      'to‘qnashadi; tezliklar gistogrammasini Maksvell egri chizig‘i hamda eng ehtimolli, o‘rtacha va o‘rtacha kvadratik tezliklar bilan '
                      'solishtiring, temperatura va gaz turini o‘zgartiring, ikki gaz aralashmasini va to‘qnashuvlarsiz gazni kuzating. «Bosim»: '
                      'molekulalarning devorga zarbalaridan o‘lchangan bosim p = nkT = ⅓nm₀⟨v²⟩ bilan solishtiriladi; molekulalar soni, temperatura va hajmni '
                      'o‘zgartiring. «Broun harakati»: katta zarra molekulalar zarbalari ostida tartibsiz siljiydi, siljish kvadratining o‘rtacha qiymati '
                      'vaqtga proporsional — ⟨r²⟩ = 6Dt. «Diffuziya»: to‘siq olingach ikki gaz aralashadi va yengil gaz tezroq tarqaladi; issiq va sovuq gaz '
                      'issiqlik muvozanatiga keladi.',
              'note': 'Sahnalarni chap yuqoridagi tugmalar (klaviaturada 1–4) bilan almashtiring; parametrlar, natijalar jadvali va grafiklar o‘ng panelda. '
                      'Probel — pauza, R — tajribani boshidan boshlash, F — to‘liq ekran. Sahnani sichqoncha bilan aylantiring, g‘ildirak bilan '
                      'yaqinlashtiring. Koordinatalar nanometrlarda, vaqt 4·10¹⁰ marta sekinlashtirilgan: ekrandagi bir soniyada 25 pikosekund o‘tadi. Model '
                      'Three.js (WebGL) kutubxonasi bilan ishlaydi va internetsiz ham ochiladi.',
              'steps': [({'s': 'maksvell', 'gas': 'N2', 'mix': False, 'T': 300, 'N': 400, 'coll': True, 'slow': 1, 'reset': True},
                         'Molekulyar-kinetik nazariyaning asosiy g‘oyasi: har qanday modda to‘xtovsiz va betartib harakatlanuvchi molekulalardan iborat. '
                         'Idishda uch yuz kelvin temperaturadagi to‘rt yuzta azot molekulasi bor. Rang tezlikni bildiradi: ko‘k molekulalar sekin, qizillari '
                         'tez harakatlanadi, vaqt esa qirq milliard marta sekinlashtirilgan.'),
                        ({'uni': True, 'slow': 0.25},
                         'Endi barcha molekulalarga bir xil tezlik berdik — sekundiga besh yuz o‘n yetti metr, faqat yo‘nalishlari turlicha, vaqt oqimini esa '
                         'yana to‘rt marta sekinlashtirdik. Gistogrammada bitta ingichka ustun ko‘rinadi. Ammo molekulalar bir-biri bilan to‘qnashib, energiya '
                         'almashadi va tezliklar asta-sekin Maksvell taqsimotiga keladi.'),
                        ({'rec': True, 'slow': 1},
                         'Taqsimot qaror topdi. Egri chiziqda uchta xarakterli tezlik belgilangan: eng ehtimolli tezlik sekundiga to‘rt yuz yigirma ikki metr, '
                         'o‘rtacha tezlik to‘rt yuz yetmish olti metr, o‘rtacha kvadratik tezlik besh yuz o‘n yetti metr. Molekulaning o‘rtacha kinetik '
                         'energiyasi olti butun o‘ndan ikki karra o‘nning minus yigirma birinchi darajasi joulga teng — ma’ruzadagi misol natijasi.'),
                        ({'T': 1200},
                         'Temperaturani to‘rt marta oshirib, bir ming ikki yuz kelvinga yetkazdik. Barcha xarakterli tezliklar ikki marta ortdi: o‘rtacha '
                         'kvadratik tezlik endi sekundiga qariyb bir ming o‘ttiz to‘rt metr. Egri chiziq o‘ngga siljib, kengaydi va pasaydi, chunki uning '
                         'ostidagi yuza doim birga teng.'),
                        ({'rec': True, 'T': 300, 'gas': 'N2', 'gas2': 'H2', 'mix': True},
                         'Endi uch yuz kelvinda azot va vodorod aralashmasini olamiz: yashil sharlar — azot, ko‘k sharlar — vodorod. Bir xil temperaturada '
                         'ikkala gaz molekulalarining o‘rtacha kinetik energiyasi bir xil. Vodorod molekulasi esa azotnikidan o‘n to‘rt marta yengil, shuning '
                         'uchun uning o‘rtacha kvadratik tezligi qariyb uch butun o‘ndan yetti marta katta: nazariy qiymati sekundiga bir ming to‘qqiz yuz '
                         'o‘ttiz to‘rt metr.'),
                        ({'mix': False, 'coll': False, 'uni': True},
                         'Endi molekulalararo to‘qnashuvlarni o‘chirib, yana bir xil tezlikdan boshlaymiz. Molekulalar faqat devorlarga elastik urilib, tezlik '
                         'modulini saqlaydi, shuning uchun ingichka ustun o‘zgarmay qoladi. Demak, Maksvell taqsimoti molekulalarning o‘zaro to‘qnashuvlari '
                         'tufayli qaror topadi.'),
                        ({'s': 'bosim', 'gas': 'N2', 'N': 100, 'T': 300, 'Lx': 10, 'slow': 1, 'reset': True},
                         'Gaz bosimi qayerdan paydo bo‘ladi? Idishda yuzta azot molekulasi bor, bu sahnada ular o‘zaro to‘qnashmaydi — ideal gaz. Oltin rangli '
                         'molekula o‘ng devorga — porshenga urilib qaytganda, devor molekula impulsining devorga tik tashkil etuvchisidan ikki baravar katta '
                         'impuls oladi — to‘q sariq strelka.'),
                        ({},
                         'Son-sanoqsiz zarbalar devorga o‘rtacha kuch bilan ta’sir qiladi — bu bosim. Gaz konsentratsiyasi bir kub metrda ikki butun o‘ndan '
                         'besh karra o‘nning yigirma beshinchi darajasi molekula, temperatura uch yuz kelvin. Nazariya bo‘yicha bosim qariyb yuz uch yarim '
                         'kilopaskal — atmosfera bosimiga yaqin; o‘lchangan bosim ham shu qiymat atrofida.'),
                        ({'rec': True, 'Lx': 5},
                         'Porshenni surib, hajmni ikki marta kamaytirdik. Endi devorning har bir kvadrat metriga urilishlar soni ikki marta ko‘paydi va bosim '
                         'ham ikki marta ortib, qariyb ikki yuz yetti kilopaskal bo‘ldi. O‘zgarmas temperaturada bosim hajmga teskari proporsional — '
                         'Boyl-Mariott qonuni.'),
                        ({'rec': True, 'Lx': 10, 'T': 600},
                         'Hajmni avvalgi holiga qaytarib, temperaturani ikki marta oshirdik — olti yuz kelvin. Molekulalar tezroq harakatlanib, devorga '
                         'tez-tez va kuchliroq uriladi, shuning uchun bosim yana qariyb ikki yuz yetti kilopaskalga yetdi. Bosim gaz konsentratsiyasi va '
                         'absolyut temperaturaga to‘g‘ri proporsional.'),
                        ({'s': 'broun', 'T': 300, 'R': 2, 'show': True, 'slow': 1, 'reset': True},
                         'Molekulyar-kinetik nazariyaning muhim tajribaviy dalili — Broun harakati. Radiusi ikki nanometr bo‘lgan katta zarraga azot '
                         'molekulalari har tomondan uriladi. Zarbalar bir-birini to‘la muvozanatlashtirmaydi, shuning uchun zarra tartibsiz siljiydi; sariq '
                         'chiziq — uning izi.'),
                        ({'show': False},
                         'Molekulalarni yashirsak, mikroskopdagi manzara qoladi: zarraning siniq chiziqli harakati. Grafikda siljish kvadratining o‘rtacha '
                         'qiymati vaqtga proporsional o‘smoqda — bu Eynshteyn va Smoluxovskiy nazariyasi. Perren shu qonunni tajribada tekshirib, Avogadro '
                         'doimiysini o‘lchagan.'),
                        ({'T': 1200},
                         'Temperaturani bir ming ikki yuz kelvinga oshirdik: molekulalar zarbalari kuchaydi, zarra tezroq tarqaladi va diffuziya '
                         'koeffitsiyenti ortadi. Zarra radiusini o‘zgartirib ko‘ring: kichik zarra tezroq, katta zarra sekinroq siljiydi.'),
                        ({'s': 'diffuziya', 'mode': 'gaz', 'gasL': 'He', 'gasR': 'CO2', 'T': 300, 'slow': 0.25, 'reset': True},
                         'Diffuziya. Idishning chap yarmida geliy, o‘ng yarmida karbonat angidrid, ular to‘siq bilan ajratilgan: sariq sharlar — geliy '
                         'atomlari, binafsha sharlar — karbonat angidrid molekulalari. Vaqt oqimini to‘rt marta sekinlashtirdik.'),
                        ({'open': True},
                         'To‘siqni oldik: molekulalar issiqlik harakati tufayli butun idish bo‘ylab tarqalmoqda. Yengil geliy atomlarining o‘rtacha tezligi '
                         'karbonat angidrid molekulalarinikidan uch martadan ham ko‘proq katta, shuning uchun geliy ancha tez tarqaladi va grafikdagi sariq '
                         'chiziq tezroq tekislanmoqda. Temperatura oshsa, diffuziya yanada tezlashadi.'),
                        ({'mode': 'issiq', 'TL': 600, 'TR': 150, 'slow': 0.5, 'open': True},
                         'Oxirgi tajriba — issiqlik muvozanati: chapda olti yuz kelvinli issiq azot, o‘ngda yuz ellik kelvinli sovuq azot edi. To‘siq '
                         'olingach, molekulalar to‘qnashuvlarda energiya almashadi va ikkala guruh temperaturasi tenglashib, uch yuz yetmish besh kelvinga '
                         'yaqinlashadi. Termodinamik muvozanatda temperatura butun gaz uchun bir xil.')]},
 'gaz': {'app': 'gaz-qonunlari-modellari.html',
         'tour': 'gaz',
         'hint': 'Model o‘zi holat tenglamasi, izojarayonlar, Dalton qonuni va havo namligini namoyish qiladi; so‘ng boshqaruv sizga o‘tadi.',
         'title': 'Interaktiv model: ideal gaz qonunlari va izojarayonlar (3D)',
         'text': 'Three.js asosidagi 3D model, to‘rt sahna. «Holat tenglamasi»: gaz turi, modda miqdori, hajm va temperaturani o‘zgartirib, bosimni '
                 'Mendeleyev–Klapeyron tenglamasi pV = νRT bo‘yicha kuzating; normal sharoit va 1-misol — kislorod ballon. «Izojarayonlar»: izotermik, '
                 'izobarik, izoxorik va adiabatik jarayonlar, p–V, p–T va V–T diagrammalar, gaz ishi A = ∫p dV va birinchi qonun Q = ΔU + A. «Dalton qonuni»: '
                 'azot va kislorod uchinchi idishga haydaladi — aralashma bosimi parsial bosimlar yig‘indisiga teng, p = p₁ + p₂. «Havo namligi»: nisbiy '
                 'namlik φ = p/pₜ, kondensatsion gigrometrda shudring nuqtasi, psixrometr va havo soviganda tuman hosil bo‘lishi; 2-misol.',
         'note': 'Sahnalarni chap yuqoridagi tugmalar (klaviaturada 1–4) bilan almashtiring; parametrlar, natijalar jadvali va grafiklar o‘ng panelda. Probel '
                 '— izojarayonni boshlash, gazlarni 3-idishga haydash yoki gigrometr ko‘zgusini sovitish; F — to‘liq ekran. Sahnani sichqoncha bilan '
                 'aylantiring, g‘ildirak bilan yaqinlashtiring. Gaz zarralari shartli: bitta sharcha juda ko‘p molekulani bildiradi, harakat '
                 'sekinlashtirilgan. Model Three.js (WebGL) kutubxonasi bilan ishlaydi va internetsiz ham ochiladi.',
         'steps': [({'s': 'holat', 'preset': 'normal', 'slow': 1},
                    'Birinchi sahna — Mendeleyev-Klapeyron tenglamasi. Porshenli silindrda bir mol azot normal sharoitda turibdi: temperatura nol gradus '
                    'Selsiy, ya’ni ikki yuz yetmish uch kelvin, hajm yigirma ikki butun o‘ndan to‘rt litr. Manometr bir yuz bir kilopaskalga yaqin bosimni '
                    'ko‘rsatmoqda. Bu bosimni gaz molekulalarining idish devorlariga urilishi hosil qiladi.'),
                   ({'gas': 'He'},
                    'Azotni geliyga almashtiramiz. Modda miqdori, hajm va temperatura o‘zgarmadi, shuning uchun bosim ham o‘zgarmadi. Yengil geliy '
                    'molekulalari tezroq uchadi, lekin har biri devorga kamroq impuls beradi: holat tenglamasiga gaz turi kirmaydi.'),
                   ({'preset': 'ballon'},
                    'Birinchi misol: qirq litrli ballonda yigirma yetti gradus Selsiyda kislorod bor, manometr o‘n besh megapaskalni ko‘rsatadi. Holat '
                    'tenglamasidan modda miqdori ikki yuz qirq molga yaqin, kislorod massasi esa taxminan yetti butun o‘ndan yetti kilogramm chiqadi.'),
                   ({'T': 280.15},
                    'Ballonni yetti gradus Selsiygacha sovitamiz. Hajm o‘zgarmaydi, shuning uchun bosim absolyut temperaturaga proporsional kamayadi va o‘n '
                    'to‘rt megapaskal bo‘ladi.'),
                   ({'s': 'izo', 'pr': 'T', 'i': 5, 'reset': 1, 'slow': 1},
                    'Ikkinchi sahna — izojarayonlar. Silindrda yarim mol ikki atomli gaz: hajmi o‘n litr, temperaturasi uch yuz kelvin, bosimi bir yuz yigirma '
                    'besh kilopaskalga yaqin. Silindr suv vannasiga tushirilgan, shuning uchun gaz temperaturasi o‘zgarmaydi.'),
                   ({'x': 2, 'go': 1},
                    'Gaz hajmi ikki barobar ortdi, bosim esa ikki barobar kamayib, oltmish ikki kilopaskalga tushdi. Bosim va hajm ko‘paytmasi o‘zgarmaydi: bu '
                    'Boyl-Mariott qonuni. Gaz sakkiz yuz oltmish to‘rt joul ish bajaradi va xuddi shuncha issiqlikni vannadan oladi.'),
                   ({'pr': 'p', 'x': 2, 'go': 1},
                    'Izobarik jarayon: porshen ustidagi yuk bosimni o‘zgarmas ushlab turadi, gaz esa qizdiriladi. Hajm absolyut temperaturaga proporsional '
                    'ortadi — bu Gey-Lyussak qonuni. Hajm ikki barobar ortishi uchun temperatura uch yuzdan olti yuz kelvingacha ko‘tarildi. Gaz bir ming ikki '
                    'yuz qirq yetti joul ish bajardi, olgan issiqligining qolgan qismi ichki energiyani oshirdi.'),
                   ({'pr': 'V', 'x': 2, 'go': 1},
                    'Izoxorik jarayon: porshen mahkamlangan, hajm o‘zgarmaydi. Temperatura ikki barobar ortganda bosim ham ikki barobar ortib, ikki yuz qirq '
                    'to‘qqiz kilopaskalga yetdi — bu Sharl qonuni. Gaz ish bajarmaydi: berilgan uch ming bir yuz o‘n sakkiz joul issiqlik to‘liq ichki '
                    'energiyaga aylanadi.'),
                   ({'pr': 'Q', 'x': 2, 'go': 1},
                    'Adiabatik jarayon: silindr issiqlik o‘tkazmaydigan qobiq bilan o‘ralgan. Gaz kengayib ish bajaradi va buning uchun o‘z ichki energiyasini '
                    'sarflaydi, shuning uchun soviydi: temperatura ikki yuz yigirma yetti kelvingacha tushdi. Bosim izotermik jarayondagidan tezroq kamayib, '
                    'qirq yetti kilopaskalga yaqinlashdi.'),
                   ({'pr': 'Q', 'i': 3, 'x': 2, 'go': 1},
                    'Bir atomli gazda adiabata yanada tikroq: o‘sha kengayishda bosim o‘ttiz to‘qqiz kilopaskalga, temperatura bir yuz sakson to‘qqiz '
                    'kelvingacha tushadi. Bir atomli gazning issiqlik sig‘imi kichikroq, shuning uchun ish bajarganda uning temperaturasi tezroq pasayadi.'),
                   ({'s': 'dalton', 'preset': 'havo', 'show': 'all', 'slow': 1},
                    'Uchinchi sahna — Dalton qonuni. Uchta bir xil idish, temperatura hamma joyda yigirma gradus Selsiy. Birinchi idishda yetmish to‘qqiz '
                    'kilopaskal bosimli azot, ikkinchisida yigirma bir kilopaskal bosimli kislorod bor, uchinchisi bo‘sh.'),
                   ({'mix': 1},
                    'Nasos ikkala gazni uchinchi idishga haydaydi. Gazlar aralashdi, aralashma bosimi yuz kilopaskal bo‘ldi — parsial bosimlar yig‘indisiga '
                    'teng. Bu Dalton qonuni: har bir gaz boshqasi yo‘qdek butun hajmni egallaydi. Havodagi kislorodning parsial bosimi ham xuddi shunday '
                    'yigirma bir kilopaskalga yaqin, molyar ulushi nol butun yuzdan yigirma bir.'),
                   ({'s': 'namlik', 'preset': 'misol', 'look': 'xona', 'slow': 1},
                    'To‘rtinchi sahna — havo namligi. Xona havosi yigirma besh gradus, undagi suv bug‘ining parsial bosimi bir butun yuzdan yetmish bir '
                    'kilopaskal. Shu temperaturada to‘yingan bug‘ bosimi uch butun yuzdan o‘n yetti kilopaskal, demak nisbiy namlik taxminan ellik to‘rt '
                    'foiz.'),
                   ({'look': 'kozgu', 'cool': 1},
                    'Kondensatsion gigrometr ko‘zgusini sovitamiz. Ko‘zgu o‘n besh gradusgacha soviganda unda shudring tomchilari paydo bo‘ldi: bu shudring '
                    'nuqtasi. Shu temperaturada havodagi bug‘ to‘yinadi.'),
                   ({'look': 'psy'},
                    'Psixrometrda ho‘l termometr bug‘lanish hisobiga soviydi va o‘n sakkiz butun o‘ndan olti gradusni ko‘rsatadi. Quruq va ho‘l termometrlar '
                    'farqi qancha katta bo‘lsa, havo shuncha quruq: nisbiy namlik shu farq bo‘yicha jadvaldan topiladi.'),
                   ({'look': 'xona', 't': 12},
                    'Xona havosini o‘n ikki gradusgacha sovitamiz. Bu shudring nuqtasidan past: ortiqcha bug‘ kondensatsiyalanib, tuman hosil bo‘ladi, nisbiy '
                    'namlik esa yuz foizga yetadi.')]},
 'termodinamika': {'app': 'termodinamika-modellari.html',
                   'tour': 'termodinamika',
                   'hint': 'Model o‘zi gazni isitib, siqib va kengaytirib, birinchi qonun va issiqlik balansini namoyish qiladi; so‘ng boshqaruv sizga o‘tadi.',
                   'title': 'Interaktiv model: termodinamikaning birinchi qonuni (3D)',
                   'text': 'Three.js asosidagi 3D model, to‘rt sahna. «Ichki energiya»: bir, ikki va ko‘p atomli gaz molekulalari idishlarda harakatlanadi va '
                           'aylanadi; erkinlik darajalari i = 3, 5, 6, ichki energiya U = (i/2)νRT, molyar issiqlik sig‘imlari va bir xil issiqlik berilganda '
                           'gazlarning turlicha isishi. «Birinchi qonun»: porshenli silindrda izoxorik, izobarik, izotermik va adiabatik jarayonlar; p–V '
                           'diagrammadagi ish yuzasi va Q = ΔU + A balansi. «Adiabatik jarayon»: havo chaqmog‘i — tez siqishda havo qizib, paxta alangalanadi, '
                           'sekin siqishda esa alangalanmaydi; Puasson tenglamasi TV<sup>γ−1</sup> = const, kengayishda sovish va tuman. «Issiqlik balansi»: '
                           'qizdirilgan jism suvli kalorimetrga tushiriladi; temperaturalar muvozanat temperaturasiga intiladi, jism bergan va suv olgan '
                           'issiqlik tenglashadi.',
                   'note': 'Sahnalarni chap yuqoridagi tugmalar (klaviaturada 1–4) bilan almashtiring; parametrlar, natijalar jadvali va grafiklar o‘ng '
                           'panelda. Probel — jarayonni boshlash yoki pauza, R — qaytadan, F — to‘liq ekran. Sahnani sichqoncha bilan aylantiring, g‘ildirak '
                           'bilan yaqinlashtiring. Asboblar ko‘rgazma uchun kattalashtirilgan, kalorimetrda vaqt shartli ravishda tezlashtirilgan. Model '
                           'Three.js (WebGL) kutubxonasi bilan ishlaydi va internetsiz ham ochiladi.',
                   'steps': [({'s': 'erkinlik', 'T': 300, 'nu': 1, 'i': 3, 'reset': True, 'slow': 1},
                              'Uchta yopiq idishning har birida bir mol gaz bor, temperaturasi uch yuz kelvin. Chapdagi bir atomli gaz molekulalari faqat '
                              'ilgarilanma harakat qiladi: ularning erkinlik darajalari uchta, gazning ichki energiyasi uch ming yetti yuz qirq bir joul.'),
                             ({'i': 5},
                              'Ikki atomli molekula ilgarilanma harakatdan tashqari ikki o‘q atrofida aylanadi, shuning uchun uning erkinlik darajalari '
                              'beshta. Har bir erkinlik darajasiga bir xil o‘rtacha energiya to‘g‘ri keladi, shu sababli bu gazning ichki energiyasi kattaroq: '
                              'olti ming ikki yuz o‘ttiz olti joul.'),
                             ({'i': 6},
                              'Burchakli uch atomli molekula uchta o‘q atrofida aylanadi: erkinlik darajalari oltita, ichki energiya yetti ming to‘rt yuz '
                              'sakson uch joul. Bunday temperaturada atomlarning tebranishi deyarli qo‘zg‘almaydi, shuning uchun u hisobga olinmaydi.'),
                             ({'heat': True},
                              'Endi har bir idishga hajmni o‘zgartirmasdan besh yuz joul issiqlik beramiz. Bu issiqlik to‘liq ichki energiyaga aylanadi: bir '
                              'atomli gaz taxminan qirq kelvinga, ikki atomli yigirma to‘rt kelvinga, ko‘p atomli esa yigirma kelvinga isiydi. Erkinlik '
                              'darajalari qancha ko‘p bo‘lsa, gazning issiqlik sig‘imi shuncha katta.'),
                             ({'s': 'porshen', 'proc': 'izobarik', 'pi': 5, 'pnu': 0.5, 'T2': 400, 'go': True},
                              'Ikkinchi sahnada porshenli silindrda yarim mol azot bor, porshen ustidagi yuklar bosimni yuz kilopaskalda o‘zgarmas saqlaydi. '
                              'Gaz uch yuz kelvindan to‘rt yuz kelvingacha isitilmoqda: u kengayib, porshenni yuklar bilan birga ko‘taradi.'),
                             ({'rec': True},
                              'Gaz bir ming to‘rt yuz ellik besh joul issiqlik oldi. Shundan bir ming o‘ttiz to‘qqiz joul ichki energiyani oshirdi, to‘rt yuz '
                              'o‘n olti joul esa kengayishda bajarilgan ishga sarflandi. Bu termodinamikaning birinchi qonuni: berilgan issiqlik ichki '
                              'energiya o‘zgarishi bilan gaz bajargan ishning yig‘indisiga teng. Ish bosim va hajm diagrammasidagi yashil yuzaga teng.'),
                             ({'proc': 'izoxorik', 'T2': 400, 'go': True},
                              'Endi porshen qotirilgan: hajm o‘zgarmaydi va gaz ish bajarmaydi. Gazni xuddi shunday yuz kelvinga isitish uchun bor-yo‘g‘i bir '
                              'ming o‘ttiz to‘qqiz joul issiqlik kerak, hammasi ichki energiyaga ketadi. O‘zgarmas bosimda issiqlikning bir qismi ishga '
                              'sarflanadi, shuning uchun o‘zgarmas bosimdagi molyar issiqlik sig‘imi o‘zgarmas hajmdagidan gaz doimiysi qadar katta: bu Mayer '
                              'tenglamasi.'),
                             ({'proc': 'izotermik', 'r': 2, 'go': True},
                              'Izotermik jarayonda silindr suvli termostatga botirilgan, temperatura uch yuz kelvinligicha qoladi. Gaz hajmi ikki marta '
                              'ortadi, ichki energiya esa o‘zgarmaydi: olingan sakkiz yuz oltmish to‘rt joul issiqlik to‘liq ishga aylanadi.'),
                             ({'proc': 'adiabatik', 'r': 2, 'go': True},
                              'Endi silindr issiqlik o‘tkazmaydigan qobiq bilan o‘ralgan, bu adiabatik jarayon. Gaz yana ikki marta kengayib, yetti yuz ellik '
                              'besh joul ishni o‘z ichki energiyasi hisobiga bajaradi va taxminan ikki yuz yigirma yetti kelvingacha soviydi. Diagrammada '
                              'adiabata izotermadan tikroq pasayadi.'),
                             ({'s': 'adiabata', 'gas': 'havo', 'k': 10, 'wet': False, 'fast': True},
                              'Uchinchi sahna havo chaqmog‘i. Porshen naychadagi havoni bir zumda o‘n marta siqadi: issiqlik devor orqali chiqib ketishga '
                              'ulgurmaydi va tashqi kuch bajargan ish to‘liq ichki energiyaga aylanadi. Havo taxminan yetti yuz o‘ttiz olti kelvingacha '
                              'qiziydi va paxta alangalanadi.'),
                             ({'slowc': True},
                              'Endi havoni xuddi shuncha, lekin sekin siqamiz. Issiqlik devor orqali chiqib turadi, temperatura ikki yuz to‘qson uch '
                              'kelvinligicha qoladi va paxta yonmaydi. Bosim taxminan bir megapaskalgacha ortadi, tez siqishda esa u ikki yarim megapaskaldan '
                              'oshgan edi: adiabata izotermadan tikroq.'),
                             ({'wet': True, 'expand': True},
                              'Naychadagi havo nam bo‘lsin. Porshenni keskin tortib, siqilgan havoni tez kengaytiramiz: havo ish bajaradi va uning ichki '
                              'energiyasi kamayadi. Ideal hisobda u bir yuz o‘n yetti kelvingacha soviydi va naychada tuman paydo bo‘ladi. Ko‘tarilayotgan nam '
                              'havo adiabatik kengayganda bulutlar ham shunday hosil bo‘ladi.'),
                             ({'k': 20, 'wet': False, 'fast': True},
                              'Dizel dvigatelida havo taxminan yigirma marta siqiladi. Shunda u taxminan to‘qqiz yuz yetmish bir kelvingacha qiziydi va '
                              'silindrga purkalgan yoqilg‘i uchqunsiz o‘z-o‘zidan alangalanadi.'),
                             ({'s': 'kalorimetr', 'mat': 'al', 'mb': 100, 'tb': 100, 'mw': 200, 'tw': 20, 'ck': 40, 'leak': False, 'drop': True},
                              'To‘rtinchi sahna kalorimetr. Unda yigirma gradusli ikki yuz gramm suv bor, kalorimetrning issiqlik sig‘imi qirq joul taqsim '
                              'kelvin. Yuz gradusgacha qizdirilgan yuz grammli alyuminiy silindrni suvga tushiramiz: jism soviydi, suv isiydi va ikkala '
                              'temperatura egri chizig‘i bir-biriga yaqinlashadi.'),
                             ({'rec': True},
                              'Issiqlik muvozanati qaror topdi: umumiy temperatura taxminan yigirma yetti butun o‘ndan to‘rt gradus. Alyuminiy bergan olti '
                              'ming besh yuz o‘ttiz joul issiqlikni suv va kalorimetr to‘liq oldi, ya’ni issiqlik balansi tenglamasi bajariladi.'),
                             ({'mat': 'cu', 'drop': True},
                              'Endi xuddi shunday misdan yasalgan jismni tushiramiz. Misning solishtirma issiqlik sig‘imi alyuminiynikidan ikki martadan ham '
                              'ko‘proq kichik, shuning uchun suv kamroq isiydi: muvozanat temperaturasi taxminan yigirma uch butun o‘ndan to‘rt gradus. Endi '
                              'parametrlarni o‘zingiz o‘zgartirib, natijalarni jadvalga yozib boring.')]},
 'dispersiya': {'app': 'dispersiya-modellari.html',
                'tour': 'dispersiya',
                'hint': 'Model o‘zi prizmada spektr hosil bo‘lishini, eng kichik og‘ish burchagi bo‘yicha sindirish ko‘rsatkichini o‘lchashni, kamalakning '
                        'paydo bo‘lishini va spektral tahlilni namoyish qiladi; so‘ng boshqaruv sizga o‘tadi.',
                'title': 'Interaktiv model: yorug‘lik dispersiyasi va prizma (3D)',
                'text': 'Three.js asosidagi 3D model, to‘rt sahna. «Prizmada spektr»: tirqishdan chiqqan oq yorug‘lik kron shisha, flint shisha, suv yoki '
                        'olmos prizmada ranglarga ajraladi — sindirish ko‘rsatkichi Koshi formulasi n = A + B/λ² bilan hisoblanadi; qizil (656 nm) va binafsha '
                        '(404 nm) nurlarning og‘ish burchaklari δ, spektr kengligi, n(λ) grafigi, bir rangli nur, ranglarni teskari prizma bilan qayta '
                        'qo‘shish va Nyutonning hal qiluvchi tajribasi (tirqish ajratgan bitta rang ikkinchi prizmada boshqa ranglarga ajralmaydi). «Eng '
                        'kichik og‘ish»: goniometr — kollimator, aylanuvchi prizma stoli va ko‘rish trubasi; δ = i + e − A, δ(i) grafigi, kichik tushish '
                        'burchaklarida to‘la ichki qaytish, eng kichik og‘ishga sozlash va n = sin((A + δ<sub>min</sub>)/2)/sin(A/2). «Kamalak»: yomg‘ir '
                        'tomchisidagi nurlar to‘plami va Dekart nuri, birlamchi (≈ 42°) va ikkilamchi (≈ 51°, ranglar tartibi teskari) kamalak, θ(b) grafigi; '
                        'manzarada Quyosh kuzatuvchining orqasida, kamalak quyoshga qarama-qarshi nuqta atrofidagi konus, ikki kamalak orasida Aleksandr '
                        'qorong‘i polosasi. «Spektral tahlil»: spektroskop — Quyosh (Fraungofer chiziqlari), cho‘g‘lanma lampa, vodorod, geliy, natriy, simob '
                        'va neon spektrlari, natriy bug‘idagi yutilish chiziqlari, nanometr shkalasi va «Noma’lum gaz» topshirig‘i.',
                'note': 'Sahnalarni chap yuqoridagi tugmalar (klaviaturada 1–4) bilan almashtiring; parametrlar, natijalar jadvali va grafiklar o‘ng panelda. '
                        'Probel — oq yoki bir rangli nur («Prizmada spektr»), stolni burash («Eng kichik og‘ish»), tomchi yoki manzara («Kamalak»), noma’lum '
                        'gaz («Spektral tahlil»); R — qaytadan boshlash, F — to‘liq ekran. Sahnani sichqoncha bilan aylantiring, g‘ildirak bilan '
                        'yaqinlashtiring. Sindirish ko‘rsatkichlari C va F chiziqlari bo‘yicha moslangan Koshi formulasi bilan hisoblanadi: kron shisha A = '
                        '1,5045, B = 4240 nm²; flint shisha 1,5942 va 8951 nm²; suv 1,3238 va 3141 nm²; olmos 2,3791 va 13 296 nm². Model Three.js (WebGL) '
                        'kutubxonasi bilan ishlaydi va internetsiz ham ochiladi.',
                'steps': [({'s': 'prizma',
                            'reset': True,
                            'mat': 'kron',
                            'A': 60,
                            'i': 50,
                            'mono': False,
                            'rev': False,
                            'cru': False,
                            'cam': 'umumiy',
                            'slow': 1},
                           'Birinchi sahna — prizmada spektr. Yoritgich tirqishidan chiqqan oq yorug‘lik kron shishadan yasalgan uchburchak prizmaga '
                           'tushmoqda: prizmaning sindiruvchi burchagi oltmish gradus, tushish burchagi ellik gradus. Nur prizmaning ikki yog‘ida sinib, asosi '
                           'tomon og‘adi va rangli tasmaga — spektrga yoyiladi.'),
                          ({'cam': 'ekran'},
                           'Ekranga yaqinlashamiz. Spektrning bir chetida qizil, ikkinchi chetida binafsha rang: to‘lqin uzunligi olti yuz ellik olti nanometr '
                           'bo‘lgan qizil nur o‘ttiz sakkiz butun o‘ndan to‘rt gradusga, to‘rt yuz to‘rt nanometrli binafsha nur esa o‘ttiz to‘qqiz butun '
                           'o‘ndan to‘qqiz gradusga og‘adi. Binafsha nur kuchliroq sinadi: kron shishaning sindirish ko‘rsatkichi binafsha nur uchun bir butun '
                           'yuzdan ellik uch, qizil nur uchun esa bir butun yuzdan ellik bir. Sindirish ko‘rsatkichining to‘lqin uzunligiga bog‘liqligi — '
                           'yorug‘lik dispersiyasi.'),
                          ({'cam': 'umumiy', 'mat': 'flint'},
                           'Kron shishani flint shisha bilan almashtiramiz. Flintning sindirish ko‘rsatkichi kattaroq va to‘lqin uzunligiga kuchliroq bog‘liq: '
                           'qizil nur qirq sakkiz gradusga, binafsha nur ellik bir butun o‘ndan sakkiz gradusga og‘adi. Spektr kengligi bir butun o‘ndan to‘rt '
                           'gradusdan uch butun o‘ndan sakkiz gradusgacha ortdi.'),
                          ({'mat': 'kron', 'rev': True},
                           'Yana kron shishaga qaytib, birinchi prizmadan keyin xuddi shunday, lekin teskari qo‘yilgan ikkinchi prizmani joylaymiz. Bu prizma '
                           'har bir rangni teskari tomonga xuddi shuncha og‘diradi: ranglar qayta qo‘shilib, ekranda oq dog‘ hosil bo‘ladi. Demak, prizma rang '
                           'yaratmaydi — oq yorug‘lik turli rangdagi nurlar aralashmasi.'),
                          ({'rev': False, 'cru': True, 'lam': 530},
                           'Nyutonning hal qiluvchi tajribasi. Spektr tushgan ekrandagi ingichka tirqish faqat bitta rangni — to‘lqin uzunligi besh yuz o‘ttiz '
                           'nanometr bo‘lgan yashil nurni o‘tkazadi. Ikkinchi prizma bu nurni yana o‘ttiz sakkiz butun o‘ndan to‘qqiz gradusga og‘diradi, '
                           'lekin boshqa ranglarga ajratmaydi: bir rangli nur boshqa ranglarga yoyilmaydi.'),
                          ({'s': 'ogish', 'reset': True, 'mat': 'kron', 'A': 60, 'lam': 589, 'i': 40, 'slow': 1},
                           'Ikkinchi sahna — goniometr. Kollimator natriy lampasining to‘lqin uzunligi besh yuz sakson to‘qqiz nanometr bo‘lgan sariq nurini '
                           'prizmaga parallel dasta qilib yuboradi, ko‘rish trubasi esa chiqqan nurni kuzatadi. Tushish burchagi qirq gradus bo‘lganda og‘ish '
                           'burchagi qirq butun o‘ndan uch gradus.'),
                          ({'i': 25},
                           'Prizma stolini burab, tushish burchagini yigirma besh gradusgacha kamaytiramiz. Endi nur prizmaning ikkinchi yog‘iga chegaraviy '
                           'burchakdan kattaroq burchak ostida tushadi va to‘la ichki qaytadi — ko‘rish trubasiga yorug‘lik kelmaydi. Bu prizmadan nur faqat '
                           'tushish burchagi yigirma to‘qqiz butun o‘ndan ikki gradusdan katta bo‘lgandagina chiqadi.'),
                          ({'go': True},
                           'Endi stolni bir tekis buraymiz. Tushish burchagi ortgan sari og‘ish burchagi avval kamayadi, so‘ng yana ortadi: o‘ng paneldagi '
                           'grafikda egri chiziq aniq minimumga ega. Minimum yaqinida og‘ish juda sekin o‘zgaradi, shuning uchun eng kichik og‘ishni aniq '
                           'o‘lchash qulay.'),
                          ({'min': True, 'rec': True},
                           'Eng kichik og‘ish holatiga sozladik: tushish burchagi qirq to‘qqiz butun o‘ndan uch gradus, nur prizma ichida asosga parallel '
                           'o‘tadi va og‘ish burchagi o‘ttiz sakkiz butun o‘ndan olti gradus. Prizma burchagi va eng kichik og‘ish burchagi yig‘indisi '
                           'yarmining sinusini prizma burchagi yarmining sinusiga bo‘lib, sindirish ko‘rsatkichini topamiz: bir butun mingdan besh yuz o‘n '
                           'yetti — kron shisha uchun aynan shu qiymat.'),
                          ({'s': 'kamalak', 'reset': True, 'view': 'tomchi', 'k': 1, 'white': False, 'lam': 656},
                           'Uchinchi sahna — kamalak. Yomg‘ir tomchisiga parallel qizil nurlar tushmoqda. Har bir nur tomchiga kirishda sinadi, orqa sirtidan '
                           'bir marta qaytadi va chiqishda yana sinadi. Chiqish burchagi nurning tomchiga qayerdan tushganiga bog‘liq, lekin eng ko‘p nurlar '
                           'quyoshga qarama-qarshi yo‘nalishdan qirq ikki butun o‘ndan to‘rt gradus atrofida to‘planadi — bu yo‘nalishdagi nur Dekart nuri '
                           'deyiladi.'),
                          ({'white': True, 'k': 1},
                           'Oq yorug‘likda har bir rang o‘z burchagida to‘planadi: qizil — qirq ikki butun o‘ndan to‘rt gradusda, binafsha — qirq butun o‘ndan '
                           'olti gradusda. Shuning uchun birlamchi kamalakning tashqi cheti qizil, ichki cheti esa binafsha.'),
                          ({'k': 2},
                           'Tomchi ichida ikki marta qaytgan nurlar ikkilamchi kamalakni hosil qiladi: qizil — ellik butun o‘ndan to‘rt gradusda, binafsha — '
                           'ellik uch butun o‘ndan besh gradusda. Ranglar tartibi teskari, ikki marta qaytishda esa yorug‘lik ko‘proq yo‘qotiladi, shuning '
                           'uchun ikkilamchi kamalak xiraroq.'),
                          ({'view': 'manzara', 'k': 0, 'hs': 15},
                           'Endi manzarani ko‘ramiz. Quyosh kuzatuvchining orqasida, o‘n besh gradus balandlikda. Kamalak — quyoshga qarama-qarshi nuqta '
                           'atrofidagi aylana yoyi: birlamchi kamalak qirq ikki gradus atrofida, ikkilamchisi ellik gradusdan ellik uch gradusgacha bo‘lgan '
                           'burchak ostida ko‘rinadi, ular orasida esa qorong‘iroq soha — Aleksandr polosasi. Birlamchi kamalak cho‘qqisi ufqdan yigirma yetti '
                           'butun o‘ndan to‘rt gradus balandda.'),
                          ({'s': 'spektr', 'reset': True, 'src': 'h'},
                           'To‘rtinchi sahna — spektral tahlil. Vodorod to‘ldirilgan naycha nuri spektroskopdagi flint prizmada spektrga ajraladi. Okulyarda '
                           'tutash spektr o‘rniga to‘rtta yorug‘ chiziq ko‘rinadi: qizil — olti yuz ellik olti, havorang — to‘rt yuz sakson olti, ko‘k — to‘rt '
                           'yuz o‘ttiz to‘rt va binafsha — to‘rt yuz o‘n nanometr atrofida. Bunday chiziqli spektr har bir element uchun o‘ziga xos.'),
                          ({'src': 'na', 'abs': True},
                           'Endi cho‘g‘lanma lampaning oq nurini natriy bug‘i orqali o‘tkazamiz. Tutash spektrning sariq qismida, besh yuz sakson to‘qqiz va '
                           'besh yuz sakson to‘qqiz butun o‘ndan olti nanometrda, qorong‘i chiziq paydo bo‘ldi: bu natriyning qo‘sh chizig‘i, uning ikki '
                           'chizig‘i shunchalik yaqinki, okulyarda bitta bo‘lib ko‘rinadi. Gaz aynan o‘zi chiqaradigan to‘lqin uzunliklarini yutadi — bu '
                           'Kirxgof qonuni.'),
                          ({'src': 'quyosh'},
                           'Quyosh spektrida ham tutash fonda ko‘plab qorong‘i chiziqlar bor — Fraungofer chiziqlari. Ular asosan Quyosh atmosferasidagi '
                           'gazlar yutgan to‘lqin uzunliklari: vodorod, natriy, kalsiy, magniy va boshqalar. Geliy ham dastlab Quyosh spektrida — '
                           'protuberanslardagi besh yuz sakson yetti butun o‘ndan olti nanometrli sariq chiziq orqali topilgan, Yerda esa faqat yigirma yetti '
                           'yildan keyin ajratib olingan.')]},
 'optika': [{'app': 'optika-modellari.html',
             'tour': 'optika',
             'title': 'Interaktiv model: Yupqa linzada tasvir yasash (3D)',
             'text': 'Three.js asosidagi 3D ilmiy sahna. Kirish parvozi (~43 s): kamera tabiat bo‘ylab uchadi, Quyosh nuri yomg‘ir tomchisiga tushib sinadi, '
                     'ichki qaytadi va kamalak hosil qiladi. So‘ng 7 ta sahna: kamalak (tomchida sinish va dispersiya), yupqa linzada tasvir yasash (PhET '
                     '«Geometric Optics: Basics» g‘oyasida — buyumni sichqoncha bilan suring), linzaning optik kuchi D = (n₂/n₁ − 1)(1/R₁ + 1/R₂), optik '
                     'skam’ya (aniq tasvirni topib fokus masofasini o‘lchash), ko‘z va ko‘zoynak (miopiya, gipermetropiya, astigmatizm), to‘la ichki qaytish '
                     '(suv oqimi va optik tola) va qutblanish. Oxirgi sahnadan so‘ng yakuniy parvoz: nur suv sirtiga 45° da tushadi (Frenel formulasi bo‘yicha '
                     '≈ 2,8 % i qaytadi, qolgani sinib ko‘l tubiga ketadi), ko‘zguga 45° da tushib to‘liq qaytadi, so‘ng suv sirtiga 15° da tushib, qaytgan '
                     'nur bilan kosmosga chiqadi.'},
            {'app': 'kozgu-linza-modellari.html',
             'tour': 'kozgu',
             'hint': 'Model o‘zi yassi ko‘zguda qaytish qonuni va ikki ko‘zgudagi tasvirlarni, botiq va qavariq ko‘zgularda hamda yig‘uvchi va sochuvchi '
                     'linzalarda tasvir yasashni, lupa va mikroskopning kattalashtirishini namoyish qiladi; so‘ng boshqaruv sizga o‘tadi.',
             'title': 'Interaktiv model: linzalar va ko‘zgularda tasvir yasash (3D)',
             'text': 'Three.js asosidagi 3D model, to‘rt sahna. «Yassi ko‘zgu»: lazer nuri transportir markazidagi ko‘zguga tushadi, tushish va qaytish '
                     'burchaklari normaldan o‘lchanadi (β = α); shamning mavhum tasviri ko‘zgu ortida xuddi shunday masofada hosil bo‘ladi va kuzatuvchi '
                     'ko‘ziga tushgan nurlarning davomlari shu nuqtada kesishadi; ikki ko‘zgu orasidagi burchak φ bo‘lganda tasvirlar soni N = 360°/φ − 1. '
                     '«Sferik ko‘zgular»: botiq va qavariq ko‘zgu, F = R/2, to‘rtta qulay nur, ko‘zgu formulasi 1/d + 1/d′ = 1/F; botiq ko‘zgu fokusidagi '
                     'lampa (fara) va avtomobilning qavariq ko‘zgusidagi keng ko‘rish maydoni. «Yupqa linzalar»: yig‘uvchi va sochuvchi linza, uchta qulay '
                     'nur, D = 1/F, tasvir turlari jadvali; suriladigan ekranda tasvir faqat d′ masofada aniq bo‘ladi. «Lupa va mikroskop»: lupa (Γ ≈ 25 '
                     'sm/F), obyektiv va okulyardan iborat mikroskop (Γ ≈ δ·25 sm/(F₁F₂)) va Kepler teleskopi (Γ = F₁/F₂).',
             'note': 'Sahnalarni chap yuqoridagi tugmalar (klaviaturada 1–4) bilan almashtiring; parametrlar, formula va natijalar jadvali o‘ng panelda. '
                     'Probel — nurlarni to‘xtatish yoki davom ettirish, F — to‘liq ekran. Sahnani sichqoncha bilan aylantiring, g‘ildirak bilan '
                     'yaqinlashtiring. Ko‘zgu va linza sahnalarida masofalar o‘z masshtabida (1 katak — 10 sm), balandliklar esa nurlar yaqqol ko‘rinishi '
                     'uchun 3 marta cho‘zilgan; mikroskop va teleskop — masshtabsiz sxema, jadvaldagi qiymatlar esa haqiqiy parametrlar bo‘yicha. Model '
                     'Three.js (WebGL) kutubxonasi bilan ishlaydi va internetsiz ham ochiladi.',
             'steps': [({'s': 'yassi', 'two': False, 'ang': 40, 'a': 30, 'reset': True, 'go': True, 'slow': 1},
                        'Birinchi sahna — yassi ko‘zgu. Lazer nuri ko‘zguga normal bilan qirq gradus burchak hosil qilib tushmoqda. Qaytgan nur ham normal '
                        'bilan qirq gradus burchak hosil qiladi: qaytish burchagi tushish burchagiga teng, tushgan nur, qaytgan nur va normal esa bir '
                        'tekislikda yotadi.'),
                       ({'a': 30, 'go': True},
                        'Ko‘zgu oldida, undan o‘ttiz santimetr uzoqlikda sham turibdi. Sham nurlari ko‘zgudan qaytib kuzatuvchi ko‘ziga tushadi, ularning '
                        'ko‘zgu ortidagi davomlari esa bitta nuqtada kesishadi. Ko‘z shamning tasvirini shu yerda — ko‘zgudan xuddi shunday, o‘ttiz santimetr '
                        'ortda ko‘radi; bu tasvir mavhum, to‘g‘ri va buyumga teng.'),
                       ({'two': True, 'mang': 90, 'go': True},
                        'Endi ikkita yassi ko‘zguni to‘g‘ri burchak ostida qo‘yamiz. Sham nurlari ko‘zgulardan ketma-ket qaytadi va uchta tasvir hosil '
                        'bo‘ladi: tasvirlar soni uch yuz oltmish gradusni ko‘zgular orasidagi burchakka bo‘lib, birni ayirganga teng.'),
                       ({'mang': 60, 'go': True},
                        'Burchakni oltmish gradusga kamaytiramiz — tasvirlar soni beshtaga yetdi. Toq sondagi qaytishdan hosil bo‘lgan tasvirlarda bayroqcha '
                        'teskari tomonda: o‘ng va chap almashadi. Kaleydoskop shu hodisaga asoslangan.'),
                       ({'s': 'kozgu', 'typ': 'botiq', 'app': 'tasvir', 'R': 40, 'd': 30, 'h': 3, 'reset': True, 'go': True},
                        'Ikkinchi sahna — sferik ko‘zgular. Egrilik radiusi qirq santimetr bo‘lgan botiq ko‘zguning fokus masofasi radiusning yarmiga, ya’ni '
                        'yigirma santimetrga teng. Ko‘zgudan o‘ttiz santimetr uzoqlikdagi buyum tasvirini to‘rtta qulay nur bilan yasaymiz: tasvir ko‘zgudan '
                        'oltmish santimetrda hosil bo‘ldi, u haqiqiy, teskari va ikki marta kattalashgan.'),
                       ({'d': 60, 'go': True},
                        'Buyumni oltmish santimetrga, ya’ni egrilik markazidan nariga uzoqlashtiramiz. Endi tasvir ko‘zgudan o‘ttiz santimetrda — fokus va '
                        'egrilik markazi orasida hosil bo‘ladi: u haqiqiy, teskari va ikki marta kichraygan.'),
                       ({'d': 10, 'go': True},
                        'Buyumni fokus ichiga — ko‘zgudan o‘n santimetrga yaqinlashtiramiz. Qaytgan nurlar tarqalib ketadi, ularning davomlari esa ko‘zgu '
                        'ortida, yigirma santimetr uzoqlikda kesishadi. Tasvir mavhum, to‘g‘ri va ikki marta kattalashgan — kattalashtiruvchi kosmetik '
                        'ko‘zgular shunday ishlaydi.'),
                       ({'app': 'fara', 'go': True},
                        'Botiq ko‘zguning fokusiga lampa qo‘yamiz. Ko‘zgudan qaytgan nurlar optik o‘qqa parallel dasta bo‘lib chiqadi — avtomobil faralari va '
                        'projektorlar shunday ishlaydi.'),
                       ({'typ': 'qavariq', 'app': 'tasvir', 'd': 30, 'go': True},
                        'Endi qavariq ko‘zgu. Uning fokusi ko‘zgu ortida, shuning uchun fokus masofasi manfiy — minus yigirma santimetr. O‘ttiz santimetr '
                        'uzoqlikdagi buyumning tasviri ko‘zgu ortida, o‘n ikki santimetrda hosil bo‘ldi: u mavhum, to‘g‘ri va kichraygan, kattalashtirish nol '
                        'butun o‘ndan to‘rt.'),
                       ({'app': 'avto', 'go': True},
                        'Qavariq ko‘zgu tasvirni kichraytiradi, lekin ko‘rish maydonini kengaytiradi. Ko‘z ko‘zgudan ellik santimetr uzoqlikda turganda '
                        'diametri yigirma santimetrli qavariq ko‘zgu taxminan sakson gradusli sohani ko‘rsatadi, xuddi shunday yassi ko‘zgu esa atigi yigirma '
                        'uch gradusni. Shuning uchun avtomobillarning yon ko‘zgulari ko‘pincha qavariq qilinadi.'),
                       ({'s': 'linza', 'lens': 'yig', 'F': 15, 'd': 40, 'h': 3, 'screen': True, 'scr': 40, 'reset': True, 'go': True},
                        'Uchinchi sahna — yupqa linzalar. Fokus masofasi o‘n besh santimetr bo‘lgan yig‘uvchi linzadan qirq santimetr uzoqlikda balandligi uch '
                        'santimetrli sham turibdi. Linza ortidagi ekran hozir qirq santimetrda: unda faqat xira yorug‘ dog‘ ko‘rinmoqda, chunki nurlar '
                        'ekrandan oldinroq kesishadi.'),
                       ({'focus': True},
                        'Ekranni linzaga yaqinlashtirib, aniq tasvirni topamiz. Tasvir linzadan yigirma to‘rt santimetrda hosil bo‘ldi: u haqiqiy, teskari va '
                        'kichraygan, kattalashtirish minus nol butun o‘ndan olti, tasvir balandligi esa minus bir butun o‘ndan sakkiz santimetr. Linzaning '
                        'optik kuchi taxminan olti butun o‘ndan yetti dioptriya.'),
                       ({'d': 20, 'focus': True},
                        'Shamni fokus va ikki fokus masofasi orasiga — linzadan yigirma santimetrga yaqinlashtiramiz. Aniq tasvir endi oltmish santimetrda '
                        'hosil bo‘ladi: u haqiqiy, teskari va uch marta kattalashgan. Proyektorlar shu tartibda ishlaydi.'),
                       ({'lens': 'soch', 'F': 20, 'd': 20, 'go': True},
                        'Endi fokus masofasi yigirma santimetr bo‘lgan sochuvchi linza; uning optik kuchi manfiy — minus besh dioptriya. Yigirma santimetr '
                        'uzoqlikdagi buyumning tasviri buyum tomonida, linzadan o‘n santimetrda hosil bo‘ldi: u mavhum, to‘g‘ri va ikki marta kichraygan. '
                        'Sochuvchi linza buyum qayerda bo‘lmasin faqat shunday tasvir beradi, uni ekranda tutib bo‘lmaydi.'),
                       ({'s': 'asbob', 'mode': 'lupa', 'Fl': 5, 'dl': 4, 'go': True},
                        'To‘rtinchi sahna — optik asboblar. Fokus masofasi besh santimetr bo‘lgan lupaning fokusi ichiga, linzadan to‘rt santimetrga buyum '
                        'qo‘yilgan: ko‘z linza orqali uning yigirma santimetr uzoqlikdagi mavhum, to‘g‘ri va kattalashgan tasvirini ko‘radi. Lupaning '
                        'kattalashtirishi eng yaxshi ko‘rish masofasi — yigirma besh santimetrni fokus masofasiga bo‘lganga, ya’ni beshga teng.'),
                       ({'mode': 'mikroskop', 'F1': 0.4, 'F2': 2.5, 'L': 16, 'go': True},
                        'Mikroskopda obyektiv buyumning haqiqiy, teskari va kattalashgan oraliq tasvirini beradi, okulyar esa uni lupa kabi yana '
                        'kattalashtiradi. Obyektivning fokus masofasi to‘rt millimetr, okulyarniki ikki butun o‘ndan besh santimetr, tubus uzunligi o‘n olti '
                        'santimetr bo‘lganda obyektiv qirq marta, okulyar o‘n marta kattalashtiradi, mikroskopning umumiy kattalashtirishi esa to‘rt yuz.')]}]}

LAB3D = {6: {'app': 'egilish-modellari.html',
     'text': '<b>1 · O‘lchamlar.</b> Sterjen qalinligi h mikrometr (0,01 mm), kengligi b shtangensirkul (nonius, 0,1 mm) bilan turli joylarda 5 martadan, '
             'tayanchlar orasidagi masofa l o‘lchov tasmasi (1 mm) bilan o‘lchanadi; o‘rtacha qiymat, Styudent koeffitsiyenti va asbob xatoligi bo‘yicha '
             'natija hisoblanadi. <b>2 · Yuklash.</b> Indikator nolga sozlanadi, ilmoqqa 0,5 kg li yuklar birma-bir osiladi (F = 4,91; 9,81; 14,72; 19,62 N), '
             'so‘ng olinadi va har safar egilish strelasi f yoziladi; egilishni ×20…×200 kattalashtirib, siqilgan va cho‘zilgan qatlamlar hamda neytral qatlam '
             'ko‘riladi. <b>3 · Natija.</b> f(F) grafigi, eng kichik kvadratlar usulida qiyalik k, E = l<sup>3</sup>/(4bh<sup>3</sup>k) va ε<sub>E</sub> = '
             '√((3ε<sub>l</sub>)<sup>2</sup> + ε<sub>b</sub><sup>2</sup> + (3ε<sub>h</sub>)<sup>2</sup> + ε<sub>k</sub><sup>2</sup>); po‘lat (1-mashg‘ulot) '
             'hamda latun yoki alyuminiy (2-mashg‘ulot) natijalari jadval qiymatlari bilan taqqoslanadi.',
     'note': 'Boshqaruv: 1–3 — sahnalar, probel — navbatdagi o‘lchash yoki yuklash qadami, R — qaytadan, F — to‘liq ekran; sichqoncha bilan aylantirish va '
             'yaqinlashtirish mumkin. Soddalashtirishlar: sterjen ideal elastik, tayanchlar prizma qirralarida nuqtaviy; sterjenning o‘z og‘irligi va '
             'indikator prujinasining kuchi nol holatga kiradi; kattalashtirilgan ko‘rinishda egilish ×20…×200, qalinlik ×6 chizilgan. Alyuminiy uchun E ≈ 70 '
             'GPa — ma’lumotnoma qiymati (CRC Handbook). Modeldagi o‘lchov natijalari virtual: ular haqiqiy qiymatga usulga xos tasodifiy tarqoqlik qo‘shib '
             'hosil qilinadi va asbob aniqligigacha yaxlitlanadi, hisobotga faqat o‘zingiz o‘lchagan qiymatlarni yozing. Model Three.js (WebGL) kutubxonasi '
             'bilan ishlaydi va internetsiz ham ochiladi.',
     'hint': 'Model o‘zi qurilmani, sterjen o‘lchamlarini o‘lchashni, indikator bilan yuklash siklini va Yung modulini hisoblashni ko‘rsatadi va tushuntiradi; '
             'so‘ng boshqaruv sizga o‘tadi.',
     'card': '3 sahna: o‘lchamlar (mikrometr, shtangensirkul, o‘lchov tasmasi), yuklash (soat tipidagi indikator, 0,5 kg li yuklar, neytral qatlam) va natija '
             '(f(F) grafigi, Yung moduli, taqqoslash). Asosiy formulalar: f = Fl<sup>3</sup>/(48EI), I = bh<sup>3</sup>/12, E = '
             'l<sup>3</sup>/(4bh<sup>3</sup>k).',
     'steps': [({'s': 'yuklash', 'seed': 306, 'ses': 1, 'mat2': 'latun', 'l': 500, 'show': False, 'reset': True, 'view': 'umumiy', 'vk': 50},
                'Bu modelda Yung moduli egilish usulida aniqlanadi. Po‘lat sterjen bir-biridan besh yuz millimetr uzoqlikdagi ikki prizmatik tayanchga erkin '
                'qo‘yilgan, o‘rtasidagi ilmoqqa yuk osgichi ilingan. Egilish strelasini soat tipidagi indikator o‘lchaydi: uning bitta bo‘limi nol butun '
                'yuzdan bir millimetr, katta strelkaning to‘liq aylanishi esa bir millimetr.'),
               ({'s': 'olchamlar', 'seed': 306, 'ses': 1, 'mat2': 'latun', 'l': 500, 'show': False, 'reset': True, 'mh': 5, 'view': 'h', 'focus': 'nat'},
                'Avval sterjen qalinligi mikrometr bilan turli joylarda besh marta o‘lchanadi: gilza shkalasidan butun va yarim millimetrlar, barabandan '
                'millimetrning yuzdan bir ulushlari o‘qiladi. Qalinlik formulada kub darajada qatnashgani uchun unga eng aniq asbob ishlatiladi. O‘rtacha '
                'qiymat besh butun mingdan to‘rt millimetr, absolyut xatolik nol butun mingdan o‘n ikki millimetr.'),
               ({'s': 'olchamlar', 'mb': 5, 'ml': True, 'view': 'b', 'focus': 'nat'},
                'Kenglik shtangensirkul bilan yana besh joyda o‘lchanadi, nonius millimetrning o‘ndan bir ulushigacha aniqlik beradi: natija yigirma butun '
                'yuzdan to‘rt plyus-minus nol butun yuzdan o‘n ikki millimetr. Tayanchlar orasidagi masofa o‘lchov tasmasi bilan bir marta o‘lchanadi: besh '
                'yuz plyus-minus bir millimetr, ya’ni nisbiy xatolik nol butun o‘ndan ikki foiz.'),
               ({'s': 'yuklash', 'seed': 306, 'ses': 1, 'mat2': 'latun', 'l': 500, 'show': False, 'reset': True, 'view': 'indikator', 'vk': 50, 'zero': True},
                'Endi sterjen tayanchlarda yotibdi, indikator shtoki ilmoq ustidagi tekislikka tiralgan. Indikator gardishini burab, shkala noli katta '
                'strelkaga keltiriladi: ko‘rsatish nol. Sterjen egilganda shtok pastga chiqadi va strelka soat miliga teskari buriladi, shuning uchun '
                'ko‘rsatish qizil raqamlar bo‘yicha o‘qiladi.'),
               ({'s': 'yuklash', 'n': 1, 'focus': 'jad'},
                'Ilmoqqa birinchi yuk osiladi: massasi nol butun o‘ndan besh kilogramm, og‘irlik kuchi to‘rt butun yuzdan to‘qson bir nyuton. Strelka o‘ttiz '
                'bo‘limga buriladi, demak egilish strelasi nol butun yuzdan o‘ttiz millimetr. Bu laboratoriya matnidagi qiymat bilan mos keladi va formula '
                'bo‘yicha hisobga ham to‘g‘ri keladi.'),
               ({'s': 'yuklash', 'n': 4, 'view': 'umumiy', 'focus': 'jad'},
                'Yuklar birma-bir qo‘shiladi, har safar ko‘rsatish jadvalga yoziladi. To‘rtinchi yukdan so‘ng kuch o‘n to‘qqiz butun yuzdan oltmish ikki '
                'nyuton, egilish esa bir butun yuzdan o‘n to‘qqiz millimetr: kichik shkaladagi strelka bitta to‘liq aylanishni sanadi. Kuch to‘rt marta '
                'ortganda egilish ham to‘rt marta ortdi.'),
               ({'s': 'yuklash', 'n': 0, 'view': 'indikator', 'focus': 'jad'},
                'Endi yuklar teskari tartibda birma-bir olinadi va bo‘shatishdagi ko‘rsatishlar ham yoziladi. Ayrimlari yuklashdagidan bitta bo‘limga katta '
                'chiqadi: bu indikator mexanizmidagi kichik gisterezis. Hamma yuk olingach strelka yana nolga qaytdi, demak deformatsiya elastik. Guk qonuni '
                'bajarilishini esa grafikdagi chiziqli bog‘lanish ko‘rsatadi.'),
               ({'s': 'natija', 'seed': 306, 'ses': 1, 'mat2': 'latun', 'l': 500, 'show': False, 'vk': 50, 'auto': True, 'focus': 'graf'},
                'Har bir yuk uchun yuklash va bo‘shatish ko‘rsatishlarining o‘rtachasi olinib, egilishning kuchga bog‘liqlik grafigi chiziladi. Nuqtalar '
                'koordinata boshidan o‘tuvchi to‘g‘ri chiziqda yotadi. Eng kichik kvadratlar usulida topilgan qiyalik nol butun o‘n mingdan olti yuz olti '
                'millimetr taqsim nyuton, uning nisbiy xatoligi nol butun o‘ndan to‘qqiz foiz.'),
               ({'s': 'natija', 'focus': 'E'},
                'Yung moduli tayanchlar orasidagi masofaning kubini kenglik, qalinlik kubi va qiyalik ko‘paytmasining to‘rt barobariga bo‘lib topiladi. '
                'Hisoblashda millimetrlarni metrga o‘tkazish kerak. Po‘lat sterjen uchun ikki yuz besh butun o‘ndan besh gigapaskal hosil bo‘ldi.'),
               ({'s': 'natija', 'focus': 'xato'},
                'Nisbiy xatolikka eng katta hissani qiyalik qo‘shadi: nol butun o‘ndan to‘qqiz foiz. Qalinlik va masofa kubda qatnashgani uchun ularning '
                'hissasi uch barobar: nol butun o‘ndan yetti va nol butun o‘ndan olti foiz, kenglikniki esa nol butun o‘ndan olti foiz. Umumiy nisbiy xatolik '
                'bir butun o‘ndan to‘rt foiz, natija ikki yuz besh butun o‘ndan besh plyus-minus ikki butun o‘ndan to‘qqiz gigapaskal, bu jadvaldagi bir yuz '
                'to‘qson beshdan ikki yuz o‘ngacha oraliqqa kiradi.'),
               ({'s': 'natija', 'ses': 2, 'mat2': 'latun', 'auto': True, 'focus': 'xato'},
                'Ikkinchi mashg‘ulotda xuddi shu o‘lchashlar latun sterjen bilan takrorlanadi. Bir xil yukda latun sterjen deyarli ikki barobar ko‘p egiladi: '
                'eng katta yukda ikki butun yuzdan qirq to‘rt millimetr. Natija bir yuz butun o‘ndan yetti plyus-minus bir butun o‘ndan uch gigapaskal, bu '
                'jadvaldagi to‘qson yettidan bir yuz beshgacha oraliqqa kiradi.'),
               ({'s': 'natija', 'ses': 2, 'focus': 'taq'},
                'Ikkala natija ham jadval qiymatlariga mos keladi. Po‘lat va latun modullarining nisbati ikki butun yuzdan to‘rt, egilishlar nisbati esa ikki '
                'butun yuzdan besh: bir xil sharoitda egilish Yung moduliga teskari proporsional. Kattalashtirilgan ko‘rinishda sterjenning yuqori qatlamlari '
                'siqiladi, pastki qatlamlari cho‘ziladi, o‘rtadagi neytral qatlam esa uzunligini saqlaydi.')],
     'simtask': ['1-sahnada sterjen qalinligini 5 marta o‘lchang va \\(\\bar h\\), \\(\\Delta h\\), \\(\\varepsilon_h\\) ni hisoblang. Nega '
                 '\\(\\varepsilon_E\\) ga qalinlik xatoligi uch baravar hissa qo‘shadi?',
                 '2-sahnada indikatorni nolga sozlab, 4 marta yuklang va 4 marta bo‘shating. Jadval bo‘yicha \\(f(F)\\) grafigini chizing, qiyalik \\(k\\) ni '
                 'toping va \\(E = l^3/(4bh^3k)\\) ni hisoblang.',
                 'Tayanchlar orasidagi masofani \\(l = 300\\) mm va \\(l = 600\\) mm qilib, eng katta yukdagi egilishni o‘lchang. \\(f \\sim l^3\\) bog‘lanish '
                 'bajarilishini tekshiring.',
                 '2-mashg‘ulot uchun latun va alyuminiy sterjenlarda \\(E\\) ni aniqlang. Bir xil yukda egilishlar nisbati Yung modullari nisbatiga teskari '
                 'ekanini ko‘rsating.',
                 'Kattalashtirilgan ko‘rinishda (×50, ×200) siqilgan, cho‘zilgan va neytral qatlamlarni kuzating: nega neytral qatlam uzunligi o‘zgarmaydi va '
                 'u kesimning qayerida joylashgan?']},
 11: {'app': 'namlik-modellari.html',
      'text': 'Three.js asosidagi 3D model, uch sahna. «Psixrometr»: Avgust psixrometrining quruq va ho‘l termometrlari (bo‘linma qiymati 0,2 °C); doka '
              'namlangach ho‘l termometr ko‘rsatishi pasayib barqarorlashadi, ko‘rsatishlar yaqindan o‘qiladi va uch marta yoziladi; bug‘ bosimi psixrometrik '
              'formula p = p<sub>t</sub>(t<sub>h</sub>) − A·p<sub>atm</sub>·(t − t<sub>h</sub>) bilan, nisbiy namlik φ = p/p<sub>t</sub>(t) va psixrometrik '
              'jadval bo‘yicha topiladi; aspiratsion psixrometr bilan solishtirish mumkin. «Kondensatsion gigrometr»: rezina nok bilan efir orqali havo '
              'puflanadi, yaltiroq sirtda shudring paydo bo‘lgan va yo‘qolgan temperaturalarning o‘rtachasi — shudring nuqtasi t<sub>sh</sub>, bug‘ bosimi p = '
              'p<sub>t</sub>(t<sub>sh</sub>). «Taqqoslash va natija»: ikki usul va elektron gigrometr natijalari (p, φ va absolyut namlik ρ = pM/(RT)) '
              'xatoliklari bilan, p–t diagrammasi, qishki xona va nam kun.',
      'note': 'Sahnalarni chap yuqoridagi tugmalar (klaviaturada 1–3) bilan almashtiring; xona, asbob turi, kamera ko‘rinishi, o‘lchovlar jadvali va hisoblar '
              'o‘ng panelda. Probel — tajribaning navbatdagi bosqichi (dokani namlash va kutish, ko‘rsatishni yozish, havo puflash va to‘xtatish, barcha '
              'o‘lchashlar), R — qaytadan, F — to‘liq ekran; sahnani sichqoncha bilan aylantiring, g‘ildirak bilan yaqinlashtiring. To‘yingan bug‘ bosimi '
              'IAPWS-IF97 tenglamasi bo‘yicha hisoblanadi (15 °C da 1,706 kPa; laboratoriya jadvalida 1,705 kPa). Soddalashtirishlar: xona havosi bir jinsli '
              'va o‘zgarmas; ho‘l termometr eksponensial qonun bilan sovib barqarorlashadi, kutish vaqti tezlashtirib ko‘rsatiladi («× tezlashtirilgan» yozuvi '
              'chiqadi); shudringning kechikib sezilishi va gigrometr kamerasining sovish tezligi modelda baholangan. Modeldagi o‘lchov natijalari virtual: '
              'ular modeldagi haqiqiy qiymatga tasodifiy chetlanish qo‘shib hosil qilinadi va termometr bo‘linmasigacha yaxlitlanadi, hisobotga faqat o‘zingiz '
              'o‘lchagan qiymatlarni yozing. Model Three.js (WebGL) kutubxonasi bilan ishlaydi va internetsiz ham ochiladi.',
      'hint': 'Model o‘zi psixrometr va kondensatsion gigrometr bilan havo namligini o‘lchashni, nisbiy va absolyut namlikni hisoblashni hamda natijalarni '
              'elektron gigrometr bilan taqqoslashni ko‘rsatadi va tushuntiradi; so‘ng boshqaruv sizga o‘tadi.',
      'card': 'Avgust (aspiratsion) psixrometr — quruq va ho‘l termometr, p = p<sub>t</sub>(t<sub>h</sub>) − A·p<sub>atm</sub>·(t − t<sub>h</sub>), '
              'psixrometrik jadval; kondensatsion gigrometr — shudring nuqtasi t<sub>sh</sub>, p = p<sub>t</sub>(t<sub>sh</sub>); elektron gigrometr bilan '
              'taqqoslash, φ = p/p<sub>t</sub>(t) va ρ = pM/(RT), xatoliklar.',
      'steps': [({'s': 'psixrometr', 'seed': 110, 'room': 'lab', 'type': 'avgust', 'look': 'umumiy', 'truth': False, 'reset': 1},
                 'Stolda Avgust psixrometri turibdi: ikkita bir xil termometr, shkalasining bo‘linma qiymati nol butun o‘ndan ikki gradus. Chapdagisi quruq '
                 'termometr, o‘ngdagisining rezervuari batist doka bilan o‘ralgan, dokaning uchi distillangan suvli idishchaga tushirilgan. Doka hali quruq, '
                 'shuning uchun ikkala termometr ham havo temperaturasini — yigirma ikki butun o‘ndan nol gradus Selsiyni ko‘rsatmoqda.'),
                ({'s': 'psixrometr', 'wait': 1, 'fast': 1},
                 'Dokani distillangan suv bilan namladik. Dokadan suv bug‘lanadi va bug‘lanish uchun kerak bo‘lgan issiqlikni termometr rezervuaridan oladi, '
                 'shuning uchun ho‘l termometr ko‘rsatishi pasayadi. Havo qancha quruq bo‘lsa, bug‘lanish shuncha tez va farq shuncha katta. Avgust '
                 'psixrometrida ko‘rsatish taxminan o‘n besh daqiqada barqarorlashadi; modelda bu vaqt tezlashtirib ko‘rsatildi.'),
                ({'s': 'psixrometr', 'look': 'shkala', 'read': 3},
                 'Ko‘rsatishlar barqarorlashdi. Shkalalarni yaqindan ko‘ramiz va uch marta yozamiz: quruq termometr har safar yigirma ikki butun o‘ndan nol, '
                 'ho‘l termometr o‘n besh butun o‘ndan nol gradus Selsiyni ko‘rsatdi, farq yetti gradus. O‘lchashlar bir xil, tasodifiy xatolik nolga teng, '
                 'shuning uchun absolyut xatolik asbob xatoligiga — nol butun o‘ndan ikki gradusga teng.'),
                ({'s': 'psixrometr', 'look': 'umumiy', 'card': 'c_formula'},
                 'Bug‘ bosimini psixrometrik formula bilan hisoblaymiz. Ho‘l termometr temperaturasida to‘yingan bug‘ bosimi bir butun mingdan yetti yuz olti '
                 'kilopaskal. Undan psixrometrik koeffitsiyent sakkiz karra o‘nning minus to‘rtinchi darajasi taqsim kelvin, barometr ko‘rsatgan to‘qson olti '
                 'butun o‘ndan besh kilopaskal va yetti gradus farq ko‘paytmasini ayiramiz: bir butun mingdan yuz oltmish besh kilopaskal.'),
                ({'s': 'psixrometr', 'card': 'c_jadval'},
                 'Yigirma ikki gradusda to‘yingan bug‘ bosimi ikki butun mingdan olti yuz qirq besh kilopaskal, demak nisbiy namlik qirq to‘rt butun o‘ndan '
                 'bir foiz, absolyut namlik sakkiz butun o‘ndan besh gramm taqsim metr kub. Psixrometrik jadvaldan ham shu chiqadi: quruq termometrning '
                 'yigirma ikki gradus satri va yetti gradus farq ustuni kesishgan katakda qirq to‘rt foiz.'),
                ({'s': 'gigrometr', 'seed': 110, 'room': 'lab', 'type': 'avgust', 'rate': 'asta', 'look': 'umumiy', 'cut': True, 'truth': False, 'reset': 1},
                 'Endi shudring nuqtasini kondensatsion gigrometr bilan aniqlaymiz. Kameraga efir quyilgan va termometr tushirilgan. Kameraning old devori '
                 'yaltiroq sirt, uning atrofidagi yaltiroq halqa esa issiqlik o‘tkazmaydigan qistirma bilan ajratilgan va taqqoslash uchun xizmat qiladi. '
                 'Rezina nok bilan efir orqali havo puflanadi. Hozir termometr yigirma ikki butun o‘ndan nol gradus Selsiyni ko‘rsatmoqda.'),
                ({'s': 'gigrometr', 'pump': 1, 'fast': 1, 'look': 'shkala'},
                 'Havo puflaymiz: efir tez bug‘lanib kamerani sovitadi, termometr ko‘rsatishi pasayadi, model vaqti tezlashtirilgan. Sirt shudring '
                 'nuqtasigacha soviganda unga tegib turgan havodagi bug‘ to‘yinadi va sirtga shudring tusha boshlaydi. Termometr sakkiz butun o‘ndan sakkiz '
                 'gradus Selsiyni ko‘rsatganda yaltiroq sirt xiralashdi, halqa esa toza qoldi. Shu zahoti puflashni to‘xtatamiz.'),
                ({'s': 'gigrometr', 'warm': 1, 'fast': 1},
                 'Puflash to‘xtagach kamera xona havosidan asta isiydi va shudring to‘qqiz butun o‘ndan sakkiz gradusda yo‘qoldi. Shudring ko‘zga sezilarli '
                 'qatlam bo‘lishi uchun vaqt kerak: u shudring nuqtasidan biroz pastda paydo bo‘lib, biroz yuqorida yo‘qoladi. Shuning uchun shudring nuqtasi '
                 'sifatida paydo bo‘lish va yo‘qolish temperaturalarining o‘rtachasi olinadi: to‘qqiz butun o‘ndan uch gradus Selsiy.'),
                ({'s': 'gigrometr', 'card': 'c_hisob'},
                 'Shudring nuqtasida bug‘ to‘yingan bo‘ladi, demak havodagi bug‘ bosimi to‘qqiz butun o‘ndan uch gradusdagi to‘yingan bug‘ bosimiga teng: bir '
                 'butun mingdan yuz yetmish ikki kilopaskal. Havo temperaturasi yigirma ikki gradus, shuning uchun nisbiy namlik qirq to‘rt butun o‘ndan uch '
                 'foiz, absolyut namlik sakkiz butun o‘ndan olti gramm taqsim metr kub.'),
                ({'s': 'natija', 'seed': 110, 'room': 'lab', 'type': 'avgust', 'rate': 'asta', 'cut': True, 'truth': False, 'auto': 1, 'card': 'c_natija'},
                 'Uchala asbob natijalarini umumiy jadvalga yig‘amiz. Elektron gigrometr tablosida qirq besh foiz: uning sig‘im datchigida yupqa polimer '
                 'qatlam havodagi namni yutadi va kondensator sig‘imi o‘zgaradi, pasport bo‘yicha xatoligi plyus-minus uch foiz. Psixrometr qirq to‘rt butun '
                 'o‘ndan bir, kondensatsion gigrometr qirq to‘rt butun o‘ndan uch foiz natija berdi.'),
                ({'s': 'natija', 'card': 'c_taqqos'},
                 'Natijalarni xatoliklari bilan taqqoslaymiz. Psixrometr: qirq to‘rt butun o‘ndan bir plyus-minus bir butun o‘ndan sakkiz foiz. Gigrometr: '
                 'qirq to‘rt butun o‘ndan uch plyus-minus nol butun o‘ndan sakkiz foiz. Elektron gigrometr: qirq besh plyus-minus uch foiz. Uchala oraliq '
                 'ustma-ust tushadi, demak usullar xatolik chegarasida mos keladi. Gigrometr bug‘ bosimini bevosita beradi, shuning uchun uning xatoligi '
                 'kichikroq.'),
                ({'s': 'natija', 'room': 'qish', 'auto': 1, 'card': 'c_natija'},
                 'Endi qishki isitiladigan xona. Quruq termometr yigirma butun o‘ndan nol, ho‘l termometr o‘rtacha o‘n bir butun o‘ndan besh gradus: farq '
                 'katta, havo quruq. Shudring nuqtasi bir butun o‘ndan to‘qqiz gradus. Nisbiy namlik psixrometr bo‘yicha o‘ttiz butun o‘ndan ikki, gigrometr '
                 'bo‘yicha o‘ttiz butun o‘ndan nol, elektron gigrometr bo‘yicha o‘ttiz bir foiz.'),
                ({'s': 'natija', 'room': 'nam', 'auto': 1, 'card': 'c_natija'},
                 'Nam issiq kunda quruq termometr yigirma olti butun o‘ndan nol, ho‘l termometr yigirma ikki butun o‘ndan yetti gradus: farq kichik, chunki '
                 'nam havoda bug‘lanish sekin. Shudring nuqtasi yigirma bir butun o‘ndan uch gradus. Nisbiy namlik yetmish to‘rt butun o‘ndan yetti, yetmish '
                 'besh butun o‘ndan uch va yetmish olti foiz, absolyut namlik o‘n sakkiz butun o‘ndan uch gramm taqsim metr kub.'),
                ({'s': 'natija', 'card': 'c_xato'},
                 'Asosiy xatolik manbalari: termometr shkalasining nol butun o‘ndan ikki gradus bo‘linmasi va parallaks; Avgust psixrometrida havo harakatiga '
                 'qarab o‘zgaradigan psixrometrik koeffitsiyent; iflos yoki quruq doka; gigrometrda shudringni kech sezish va sirtni juda tez sovitish, '
                 'kuzatuvchining nafasi. Aspiratsion psixrometrda havo oqimi barqaror, shuning uchun u aniqroq.')],
      'simtask': ['«Psixrometr» sahnasida dokani namlang va ho‘l termometr ko‘rsatishi qanday pasayishini grafikda kuzating; ko‘rsatish barqarorlashgach quruq '
                  'va ho‘l termometr ko‘rsatishlarini 3 marta yozing. \\(p = p_t(t_h) - A\\,p_\\text{atm}\\,(t - t_h)\\) va \\(\\varphi = p/p_t(t)\\) ni '
                  'hisoblang hamda psixrometrik jadvaldagi qiymat bilan solishtiring.',
                  'Bir xil xonada Avgust va aspiratsion psixrometrlar bilan o‘lchang. Termometrlar farqi \\(t - t_h\\) nima uchun turlicha chiqadi, nisbiy '
                  'namlik esa deyarli bir xil? Ikki asbobning psixrometrik koeffitsiyenti \\(A\\) ni solishtiring.',
                  '«Kondensatsion gigrometr» sahnasida asta va tez sovitish bilan 3 tadan tsikl bajaring. Shudring paydo bo‘lgan va yo‘qolgan temperaturalar '
                  'farqi qanday o‘zgaradi? \\(t_\\text{sh}\\) ning tasodifiy xatoligini Styudent koeffitsiyenti bilan hisoblang.',
                  '«Taqqoslash va natija» sahnasida laboratoriya xonasi, qishki xona va nam kun uchun \\(\\varphi\\) va \\(\\rho = pM/(RT)\\) ni yozing. Qaysi '
                  'holda psixrometr xatoligi \\(\\Delta\\varphi\\) eng katta va nima uchun?',
                  '«Modeldagi haqiqiy qiymat» belgisini yoqing va xona temperaturasi, namligi va atmosfera bosimini o‘zgartiring. O‘lchangan \\(\\varphi\\) '
                  'haqiqiy qiymatdan xatolik chegarasida farq qilishini tekshiring; atmosfera bosimi psixrometr natijasiga qanday ta’sir qiladi?']},
 12: {'app': 'kalorimetr-modellari.html',
      'text': '<p>Modelda 12-laboratoriya ishi boshidan oxirigacha bajariladi. <b>Tayyorlash</b> sahnasida kalorimetrning ichki alyuminiy stakani '
              'aralashtirgich bilan birga quruq holda va sovuq suv bilan elektron tarozida tortiladi (m<sub>1</sub> = W<sub>1</sub> − W<sub>0</sub>), sovuq va '
              'issiq suv temperaturalari t<sub>1</sub>, t<sub>2</sub> termometr shkalasining lupada kattalashtirilgan bo‘lagidan o‘qiladi. '
              '<b>Aralashtirish</b> sahnasida issiq suv quyiladi va aralashtiriladi, termometr ko‘rsatishi har 10 s da yozilib, θ(t) grafigi chiziladi; θ '
              'sifatida eng katta ko‘rsatish olinadi, so‘ng stakan qayta tortilib m<sub>2</sub> topiladi. <b>Natija</b> sahnasida θ ni C<sub>k</sub> = 0 dagi '
              'qiymat bilan solishtirish, issiqlik balansi, C<sub>k</sub> va uning xatoligi, bir necha tajribaning o‘rtacha qiymati hamda xatolik manbalari '
              'ko‘rsatiladi.</p>',
      'note': 'Boshqaruv: sichqoncha bilan sahnani aylantirish va yaqinlashtirish; 1–3 tugmalari — sahnalar, probel — keyingi bosqich (quyish, tortish), R — '
              'qaytadan, F — to‘liq ekran. Quyish usulini (tez yoki sekin, qopqoqsiz va aralashtirmasdan), model vaqtining tezligini va massalar nisbatini '
              'o‘zgartirib, natijaga ta’sirini ko‘rish mumkin. Soddalashtirishlar: ichki tuzilish ko‘rinsin deb kalorimetrning old qismi kesib ko‘rsatilgan; '
              'atrof bilan issiqlik almashinuvi Nyuton qonuni bo‘yicha taxminiy koeffitsiyentlar bilan hisoblanadi, aralashish va termometr inersiyasi '
              'soddalashtirilgan. Modeldagi o‘lchov natijalari virtual: ular asboblar aniqligi chegarasidagi tasodifiy xatoliklar bilan hosil qilinadi va '
              'haqiqiy tajriba natijasi emas, hisobotga faqat o‘zingiz o‘lchagan qiymatlarni yozing. Model Three.js (WebGL) kutubxonasi bilan ishlaydi va '
              'internetsiz ham ochiladi.',
      'hint': 'Model o‘zi tarozida tortish, termometrlarni o‘qish, issiq suvni quyish va kalorimetrning issiqlik sig‘imini hisoblashni ko‘rsatadi va '
              'tushuntiradi; so‘ng boshqaruv sizga o‘tadi.',
      'card': 'Kalorimetrda sovuq va issiq suvni aralashtirish: tortish (m<sub>1</sub>, m<sub>2</sub>), termometrlarni o‘qish va θ(t) kuzatuvi; issiqlik '
              'balansi (cm<sub>1</sub> + C<sub>k</sub>)(θ − t<sub>1</sub>) = cm<sub>2</sub>(t<sub>2</sub> − θ) va kalorimetrning issiqlik sig‘imi '
              'C<sub>k</sub>.',
      'steps': [({'s': 'tayyorlash',
                  'seed': 6,
                  'm1': 150,
                  't1': 18.5,
                  'm2': 100,
                  't2': 70,
                  'loss': 'tez',
                  'ts': 10,
                  'clear': True,
                  'tru': False,
                  'ph': 'jihoz',
                  'show': 'ph'},
                 'Bu kalorimetr: ichki alyuminiy stakan tashqi idish ichida izolyatsion tayanchda turadi, ular orasidagi havo qatlami issiqlikni yomon '
                 'o‘tkazadi. Qopqoqdagi teshiklardan termometr va aralashtirgich o‘tadi. Shu tufayli aralashma atrof bilan juda kam issiqlik almashadi va '
                 'issiqlik balansi deyarli faqat suv bilan kalorimetr orasida bo‘ladi.'),
                ({'ph': 'sovuq', 'show': 'm'},
                 'Avval ichki stakan aralashtirgich bilan birga quruq holda tortiladi: tarozi qirq to‘rt butun o‘ndan olti gramm ko‘rsatadi. Menzurkadan sovuq '
                 'suv quyilgach, tarozi yuz to‘qson to‘rt butun o‘ndan olti gramm ko‘rsatadi. Ko‘rsatishlar ayirmasi sovuq suv massasini beradi: yuz ellik '
                 'gramm. Tarozining aniqligi o‘ndan bir gramm.'),
                ({'ph': 't1', 'show': 'm'},
                 'Stakan kalorimetrga qaytariladi, qopqoq yopiladi va termometr sovuq suvga tushiriladi. Ko‘rsatish barqarorlashgach, lupada kattalashtirilgan '
                 'shkala bo‘lagidan o‘qiymiz: sovuq suvning boshlang‘ich temperaturasi o‘n sakkiz butun o‘ndan besh gradus Selsiy. Termometrning eng kichik '
                 'bo‘linmasi o‘ndan bir gradus.'),
                ({'ph': 't2', 'show': 'm'},
                 'Issiq suv elektr plitkadagi stakanda turibdi, unga ikkinchi termometr botirilgan. Uning ko‘rsatishi yetmish gradus Selsiy: bu issiq suvning '
                 'boshlang‘ich temperaturasi. Uni quyishdan bevosita oldin o‘lchash kerak, chunki ochiq stakandagi issiq suv xonada sezilarli tezlikda '
                 'soviydi.'),
                ({'s': 'aralashtirish',
                  'seed': 6,
                  'm1': 150,
                  't1': 18.5,
                  'm2': 100,
                  't2': 70,
                  'loss': 'tez',
                  'ts': 10,
                  'tru': False,
                  'pour': True,
                  'show': 'pl'},
                 'Endi issiq suv tezda kalorimetrga quyiladi, qopqoq darhol yopiladi va aralashma aralashtirib turiladi. Termometr ko‘rsatishi avval tez '
                 'ko‘tariladi. Jarayonni uch daqiqa kuzatamiz va ko‘rsatishni har o‘n sekundda yozib boramiz; vaqt o‘n marta tezlashtirilgan, buni ekrandagi '
                 'yozuv ko‘rsatib turibdi.'),
                ({'fin': True, 'show': 'res'},
                 'Ko‘rsatish o‘ttiz sekundda eng katta qiymatga yetdi: o‘ttiz sakkiz butun o‘ndan uch gradus Selsiy. Keyin atrof bilan issiqlik almashinuvi '
                 'tufayli u sekin pasayadi va uch daqiqa oxirida o‘ttiz sakkiz butun o‘ndan ikki gradus bo‘ladi. Shuning uchun aralashma temperaturasi '
                 'sifatida eng katta, barqaror ko‘rsatish olinadi.'),
                ({'weigh': True, 'show': 'res'},
                 'Kuzatishdan keyin ichki stakan aralashma bilan yana tortiladi: tarozi ikki yuz to‘qson to‘rt butun o‘ndan olti gramm ko‘rsatadi. Undan sovuq '
                 'suvli stakan massasini ayirib, quyilgan issiq suv massasini topamiz: yuz gramm. Barcha o‘lchov natijalari tajribalar jadvaliga yozildi.'),
                ({'s': 'natija',
                  'seed': 6,
                  'm1': 150,
                  't1': 18.5,
                  'm2': 100,
                  't2': 70,
                  'loss': 'tez',
                  'ts': 10,
                  'clear': True,
                  'tru': False,
                  'run': True,
                  'show': 't0'},
                 'Agar kalorimetr issiqlik olmaganida, aralashma temperaturasi o‘ttiz to‘qqiz butun o‘ndan bir gradus Selsiy bo‘lardi: bu massalar bo‘yicha '
                 'o‘rtacha temperatura. O‘lchangan qiymat esa o‘ttiz sakkiz butun o‘ndan uch gradus, ya’ni o‘ndan sakkiz gradus kam. Demak, issiq suv bergan '
                 'issiqlikning ma’lum qismi kalorimetrni isitishga sarflangan.'),
                ({'show': 'q'},
                 'Issiq suv o‘n uch ming ikki yuz yetmish joul issiqlik berdi, sovuq suv esa o‘n ikki ming to‘rt yuz o‘ttiz ikki joul oldi. Ayirma, ya’ni '
                 'sakkiz yuz o‘ttiz yetti joul, ichki stakan, aralashtirgich va termometrni isitgan. Issiqlik balansi tenglamasi aynan shuni ifodalaydi: '
                 'berilgan issiqlik olingan issiqliklar yig‘indisiga teng.'),
                ({'show': 'ck'},
                 'Kalorimetrning issiqlik sig‘imi shu issiqlikni uning isish temperaturasiga bo‘lib topiladi va qirq ikki joul taqsim kelvinga teng. '
                 'Termometrlar xatoligi plyus-minus o‘ndan bir gradus bo‘lgani uchun natijaning absolyut xatoligi taxminan yetti joul taqsim kelvin: aralashma '
                 'temperaturasidagi kichik xato natijaga kuchli ta’sir qiladi.'),
                ({'m1': 120, 't1': 18.6, 'm2': 130, 't2': 69.5, 'add': True, 'show': 'tab'},
                 'Tajribani boshqa massalar nisbati bilan takrorlaymiz: yuz yigirma gramm sovuq suvga yuz o‘ttiz gramm issiq suv quyiladi. Aralashma '
                 'temperaturasi qirq to‘rt gradus, kalorimetrsiz hisoblangan qiymat esa qirq besh butun o‘ndan bir gradus Selsiy chiqdi. Bu tajribada '
                 'kalorimetrning issiqlik sig‘imi qirq to‘rt, xatoligi besh joul taqsim kelvin.'),
                ({'show': 'mean'},
                 'Ikki tajriba natijasining o‘rtacha qiymati qirq uch butun o‘ndan bir joul taqsim kelvin. Termometrlar xatoligidan asbob xatoligi to‘rt butun '
                 'o‘ndan uch joul taqsim kelvin. Ikki tajriba uchun Styudent koeffitsiyenti o‘n ikki butun yuzdan yetmish bir, shuning uchun tasodifiy xatolik '
                 'o‘n butun o‘ndan to‘qqiz joul taqsim kelvin. Ularni kvadratik qo‘shamiz: yakuniy natija qirq uch plyus-minus o‘n ikki joul taqsim kelvin, '
                 'nisbiy xatolik yigirma yetti foiz. Tasodifiy xatolikni kamaytirish uchun tajribani kamida uch marta takrorlash kerak. Bu qiymat keyingi '
                 'kalorimetrik ishlarda ishlatiladi.'),
                ({'show': 'err'},
                 'Asosiy xatolik manbai atrof bilan issiqlik almashinuvi. Agar eng katta ko‘rsatish o‘rniga uch daqiqadan keyingisi olinsa, kalorimetrning '
                 'issiqlik sig‘imi qirq sakkiz, sekin quyib aralashtirmasak esa ellik uch joul taqsim kelvin chiqadi. Shuning uchun issiq suv tez quyiladi, '
                 'qopqoq yopiladi, aralashma doimo aralashtiriladi va temperaturalar farqi kattaroq olinadi.')],
      'simtask': ['Tayyorlash va aralashtirish sahnalarida tajribani o‘zingiz bajaring: W<sub>0</sub>, W<sub>1</sub>, t<sub>1</sub>, t<sub>2</sub>, θ va '
                  'W<sub>2</sub> ni yozib oling, \\(m_1\\), \\(m_2\\) va \\(C_k\\) ni hisoblang hamda natijani modeldagi jadval bilan solishtiring.',
                  'θ(t) grafigi va har 10 s dagi ko‘rsatishlar jadvalidan foydalanib, \\(C_k\\) ni eng katta ko‘rsatish bo‘yicha va 180 s dagi ko‘rsatish '
                  'bo‘yicha hisoblang. Natijalar nima uchun bunchalik farq qiladi?',
                  'Tajribani «Sekin, qopqoqsiz, aralashtirmasdan» usulida takrorlang. θ va \\(C_k\\) qanday o‘zgaradi? Natijani atrof bilan issiqlik '
                  'almashinuvi orqali tushuntiring.',
                  'Massalar nisbatini o‘zgartirib (masalan, 60 g sovuq suvga 200 g issiq suv) bir necha tajriba qo‘shing. Qaysi nisbatda \\(\\Delta C_k\\) eng '
                  'kichik bo‘ladi va nima uchun?',
                  '«Modeldagi haqiqiy qiymat» ni yoqib, o‘lchangan \\(C_k\\) ni modeldagi haqiqiy qiymat bilan solishtiring va farqning asosiy sababini '
                  'aniqlang.']},
 13: {'app': 'issiqlik-sigimi-modellari.html',
      'text': 'Three.js asosidagi 3D model, uch sahna. «Tortish va isitish»: elektron tarozi (0,1 g), alyuminiy, mis va po‘lat namunalar, shisha bug‘li '
              'isitgich — namuna bug‘ bilan o‘ralgan quruq naychada t<sub>2</sub> = 99,5 °C gacha isiydi (bosim 99,6 kPa). «Aralashtirish»: kalorimetr '
              '(C<sub>k</sub> = 43 J/K — 12-ish natijasi), suv m<sub>1</sub>, t<sub>1</sub>; namunani qisqich bilan tez o‘tkazish va aralashtirish, θ(t) '
              'grafigi, θ — eng katta ko‘rsatish; o‘tkazish vaqti va issiqlik yo‘qotishlarining ta’siri, sovish chizig‘i bo‘yicha tuzatish; c = '
              '(c<sub>s</sub>m<sub>1</sub> + C<sub>k</sub>)(θ − t<sub>1</sub>)/(m(t<sub>2</sub> − θ)). «Natija va Dyulong–Pti»: o‘lchovlar jadvali, Styudent '
              'koeffitsiyenti va asbob xatoligi, natija; molyar issiqlik sig‘imi C<sub>μ</sub> = cM va 3R = 24,9 J/(mol·K), Debay modeli bo‘yicha '
              'C<sub>V</sub>(T) va tebranayotgan kristall panjara.',
      'note': 'Sahnalarni chap yuqoridagi tugmalar (klaviaturada 1–3) bilan almashtiring; namuna turi, isitish vaqti, suv massasi va boshlang‘ich harorati, '
              'o‘tkazish vaqti, issiqlik yo‘qotishlari va vaqt oqimi o‘ng panelda. Probel — navbatdagi amal (isitish, o‘tkazish, pauza, yangi tajriba), R — '
              'qaytadan, F — to‘liq ekran; sahnani sichqoncha bilan aylantiring, g‘ildirak bilan yaqinlashtiring. Tugagan har bir tajriba natijalar jadvaliga '
              'avtomatik yoziladi; natijaning absolyut xatoligiga tasodifiy (Styudent) va asbob xatoliklari birga kiradi. Soddalashtirishlar: bug‘ harorati '
              '99,5 °C — xonadagi bosim 99,6 kPa deb olingan (IAPWS-IF97); solishtirma issiqlik sig‘imi tajriba harorat oralig‘ida o‘zgarmas va laboratoriya '
              'jadvalidagi qiymatga teng; namuna quruq, bug‘ kondensati yo‘q; isish, havoda sovish, suv bilan va atrof bilan issiqlik almashinuvi '
              'koeffitsiyentlari hamda termometr inersiyasi modelda baholangan; kalorimetrning haqiqiy issiqlik sig‘imi 43 J/K; po‘lat uchun temirning c va M '
              'qiymatlari olingan, po‘lat namuna massasi 120 g — model tanlovi; isitish 300 marta, aralashtirish 10 yoki 30 marta tezlashtirib ko‘rsatiladi '
              '(«× tezlashtirilgan» yozuvi chiqadi); Debay egri chiziqlari — nazariya (Θ<sub>D</sub> — Kittel jadvali), panjaradagi tebranish amplitudasi '
              'sxematik. Modeldagi o‘lchov natijalari virtual: ular modeldagi haqiqiy qiymatga tasodifiy chetlanish qo‘shib hosil qilinadi va asbob '
              'aniqligigacha yaxlitlanadi, hisobotga faqat o‘zingiz o‘lchagan qiymatlarni yozing. Model Three.js (WebGL) kutubxonasi bilan ishlaydi va '
              'internetsiz ham ochiladi.',
      'hint': 'Model o‘zi namunani tortish va bug‘da isitish, uni kalorimetrga o‘tkazib aralashtirish, issiqlik balansidan solishtirma issiqlik sig‘imini '
              'hisoblash, xatoliklarni baholash va natijani Dyulong–Pti qonuni bilan solishtirishni ko‘rsatadi va tushuntiradi; so‘ng boshqaruv sizga o‘tadi.',
      'card': 'Uch sahna: namunani tortish va bug‘da isitish (t<sub>2</sub> = 99,5 °C), kalorimetrga o‘tkazish va aralashtirish (θ — termometrning eng katta '
              'ko‘rsatishi), natija va Dyulong–Pti qonuni; c = (c<sub>s</sub>m<sub>1</sub> + C<sub>k</sub>)(θ − t<sub>1</sub>)/(m(t<sub>2</sub> − θ)), '
              'C<sub>μ</sub> = cM ≈ 3R, Styudent koeffitsiyenti va asbob xatoligi.',
      'steps': [({'s': 'isitish',
                  'seed': 9494,
                  'met': 'al',
                  'th': 20,
                  'm1': 150,
                  't1': 19,
                  'tr': 2,
                  'loss': True,
                  'spd': 10,
                  'truth': False,
                  'corr': False,
                  'T': 293,
                  'dp': 'mol',
                  'nal': 0,
                  'ncu': 0,
                  'nfe': 0,
                  'weigh': True,
                  'cam': 'stol'},
                 'Bu ishda qattiq jismning solishtirma issiqlik sig‘imi aralashtirish, ya’ni kalorimetrik usulda aniqlanadi. Massasi ma’lum metall namuna '
                 'qaynayotgan suv bug‘ida isitiladi va kalorimetrdagi suvga tez tushiriladi. Umumiy harorat qaror topgach, issiqlik balansi tenglamasidan '
                 'namunaning solishtirma issiqlik sig‘imi hisoblanadi.'),
                ({'weigh': True, 'cam': 'tarozi'},
                 'Avval alyuminiy namuna elektron tarozida tortiladi; namuna balandligi diametriga teng kichik silindr shaklida. Tarozining aniqligi nol butun '
                 'o‘ndan bir gramm, uning ko‘rsatishi sakson butun o‘ndan nol gramm — bu namunaning massasi. Yonidagi idishchada mis va po‘lat namunalar '
                 'turibdi.'),
                ({'heat': True, 'cam': 'qaynatgich'},
                 'Namuna sim savatchada bug‘li isitgichga joylanadi va yigirma daqiqa isitiladi; savatcha bug‘ bilan o‘ralgan quruq naychada turadi, shuning '
                 'uchun namuna ho‘l bo‘lmaydi. Qaynayotgan suv bug‘ining harorati o‘zgarmaydi: termometr to‘qson to‘qqiz butun o‘ndan besh gradus Selsiy '
                 'ko‘rsatmoqda, chunki xonadagi bosim normal atmosfera bosimidan biroz past. Isitish tezlashtirib ko‘rsatildi.'),
                ({'s': 'aralashtirish',
                  'seed': 9494,
                  'met': 'al',
                  'th': 20,
                  'm1': 150,
                  't1': 19,
                  'tr': 2,
                  'loss': True,
                  'spd': 10,
                  'truth': False,
                  'corr': False,
                  'nal': 0,
                  'ncu': 0,
                  'nfe': 0,
                  'prep': True,
                  'cam': 'kalorimetr'},
                 'Kalorimetrning ichki stakaniga bir yuz ellik butun o‘ndan nol gramm suv quyilgan, uning boshlang‘ich harorati o‘n to‘qqiz butun o‘ndan nol '
                 'gradus Selsiy. Kalorimetrning issiqlik sig‘imi o‘n ikkinchi laboratoriya ishida topilgan: qirq uch joul taqsim kelvin. Demak, suv va '
                 'kalorimetrning umumiy issiqlik sig‘imi olti yuz yetmish butun o‘ndan to‘qqiz joul taqsim kelvin.'),
                ({'go': True, 'cam': 'aralashtirish'},
                 'Namunani qisqich bilan bug‘dan olib, bir-ikki sekund ichida kalorimetrga tushiramiz va suvni aralashtirgich bilan aralashtiramiz. Namuna '
                 'suvga issiqlik beradi, termometr ko‘rsatishi ko‘tarila boshlaydi. Aralashtirish o‘n marta tezlashtirilgan holda ko‘rsatilmoqda, sekundomer '
                 'esa tajribaning haqiqiy vaqtini sanaydi.'),
                ({'instant': True, 'card': 'graf', 'cam': 'kalorimetr'},
                 'Termometr ko‘rsatishi oltmish ikkinchi sekundda eng katta qiymatga yetdi, so‘ng kalorimetr atrofga issiqlik bergani uchun sekin pasaya '
                 'boshladi. Eng katta ko‘rsatish — yigirma olti butun o‘ndan yetti gradus Selsiy — suv, kalorimetr va namunaning umumiy harorati sifatida '
                 'jadvalga yoziladi.'),
                ({'card': 'hisob'},
                 'Issiqlik balansi tenglamasi: namuna bergan issiqlik suv va kalorimetr olgan issiqlikka teng. Suv harorati yetti butun o‘ndan yetti gradusga '
                 'ko‘tarildi, namuna harorati esa yetmish ikki butun o‘ndan sakkiz gradusga pasaydi. Bundan alyuminiyning solishtirma issiqlik sig‘imi sakkiz '
                 'yuz sakson yetti joul taqsim kilogramm kelvin chiqadi.'),
                ({'s': 'natija',
                  'seed': 9494,
                  'met': 'al',
                  'th': 20,
                  'm1': 150,
                  't1': 19,
                  'tr': 2,
                  'loss': True,
                  'spd': 10,
                  'truth': False,
                  'corr': False,
                  'T': 293,
                  'dp': 'mol',
                  'nal': 2,
                  'ncu': 0,
                  'nfe': 0,
                  'card': 'xato'},
                 'Tajriba takrorlandi: ikkinchi natija sakkiz yuz sakson olti, o‘rtacha qiymat sakkiz yuz sakson olti butun o‘ndan besh joul taqsim kilogramm '
                 'kelvin. Ikki tajriba uchun Styudent koeffitsiyenti o‘n ikki butun yuzdan yetmish bir, tasodifiy xatolik olti butun o‘ndan to‘rt joul taqsim '
                 'kilogramm kelvin, asbob xatoligi esa ikki butun o‘ndan olti foiz. Natija: sakkiz yuz sakson yetti plyus-minus yigirma to‘rt joul taqsim '
                 'kilogramm kelvin.'),
                ({'s': 'aralashtirish',
                  'seed': 9494,
                  'met': 'al',
                  'th': 20,
                  'm1': 150,
                  't1': 19,
                  'tr': 10,
                  'loss': True,
                  'spd': 10,
                  'truth': True,
                  'corr': False,
                  'nal': 0,
                  'ncu': 0,
                  'nfe': 0,
                  'instant': True,
                  'card': 'haq',
                  'cam': 'kalorimetr'},
                 'Endi sistematik xatolikni ko‘raylik: namuna o‘n sekund davomida o‘tkazildi. Modeldagi haqiqiy qiymatlarga ko‘ra, u havoda bir butun yuzdan '
                 'yigirma gradus sovidi, eng katta ko‘rsatish yigirma olti butun o‘ndan olti gradusga, natija esa sakkiz yuz yetmish to‘rt joul taqsim '
                 'kilogramm kelvinga kamaydi. Shuning uchun namuna bir-ikki sekundda o‘tkaziladi.'),
                ({'s': 'natija',
                  'seed': 9494,
                  'met': 'cu',
                  'th': 20,
                  'm1': 150,
                  't1': 19,
                  'tr': 2,
                  'loss': True,
                  'spd': 10,
                  'truth': False,
                  'corr': False,
                  'T': 293,
                  'dp': 'mol',
                  'nal': 2,
                  'ncu': 2,
                  'nfe': 0,
                  'card': 'xato'},
                 'Ikkinchi mashg‘ulotda xuddi shu usulda mis yoki po‘lat namuna o‘lchanadi; bu yerda massasi bir yuz yigirma butun o‘ndan nol gramm bo‘lgan '
                 'mis. Suv harorati kamroq ko‘tariladi, shuning uchun termometr xatoligining hissasi ikki butun o‘ndan sakkiz foizga oshadi. Mis uchun natija: '
                 'uch yuz yetmish to‘qqiz plyus-minus o‘n to‘rt joul taqsim kilogramm kelvin.'),
                ({'card': 'dp', 'dp': 'mol', 'cam': 'dp'},
                 'Natijalarni bir mol modda uchun hisoblaymiz: solishtirma issiqlik sig‘imi molyar massaga ko‘paytiriladi. Alyuminiy uchun yigirma uch butun '
                 'o‘ndan to‘qqiz, mis uchun yigirma to‘rt butun o‘ndan bir joul taqsim mol kelvin chiqdi. Solishtirma issiqlik sig‘imlari ancha farq qilsa '
                 'ham, molyar issiqlik sig‘imlari deyarli teng va universal gaz doimiysining uch barobariga — yigirma to‘rt butun o‘ndan to‘qqizga yaqin; bu '
                 'Dyulong va Pti qonuni.'),
                ({'T': 40, 'cam': 'panjara', 'card': 'deb'},
                 'Nima uchun shunday? Klassik nazariyada panjaradagi har bir atom uch yo‘nalishda tebranadi, shuning uchun bir mol moddaning issiqlik sig‘imi '
                 'universal gaz doimiysining uch barobariga teng. Past haroratda esa kvant effektlari tufayli issiqlik sig‘imi kamayadi: Debay modeliga ko‘ra '
                 'qirq kelvinda bu ulush alyuminiyda nol butun yuzdan olti, qo‘rg‘oshinda nol butun yuzdan yetmish uch.'),
                ({'T': 293, 'met': 'al', 'corr': True, 'card': 'tizim', 'cam': 'dp'},
                 'Ikki sistematik xatolik natijani kamaytiradi: namuna o‘tkazishda havoda soviydi, kalorimetr esa atrofga issiqlik beradi. Ikkinchisini sovish '
                 'chizig‘ini tajriba boshiga ekstrapolyatsiya qilib tuzatish mumkin: alyuminiy uchun o‘rtacha qiymat sakkiz yuz to‘qson to‘qqiz joul taqsim '
                 'kilogramm kelvin bo‘ldi. Namunani tez o‘tkazing va tajribani ko‘p marta takrorlang.')],
      'simtask': ['«Aralashtirish» sahnasida alyuminiy namuna bilan kamida uchta tajriba o‘tkazing (har gal probel). θ sifatida termometrning eng katta '
                  'ko‘rsatishini oling, \\(c = (c_s m_1 + C_k)(\\theta - t_1)/(m(t_2 - \\theta))\\) ni hisoblang va natijani «Natija» sahnasidagi jadval bilan '
                  'solishtiring.',
                  'O‘tkazish vaqtini 1 s dan 10 s gacha o‘zgartirib, natija qanday kamayishini kuzating. «Modeldagi haqiqiy qiymat» belgisini yoqib, namuna '
                  'havoda necha gradus sovishini va qancha issiqlik yo‘qotishini yozing. Nima uchun namuna 1–2 s ichida o‘tkazilishi kerak?',
                  'Suv massasini 100 g va 200 g qilib tajribani takrorlang. \\(\\theta - t_1\\) va asbob xatoligining hissasi \\(\\sqrt{2}\\cdot '
                  '0{,}1\\,^\\circ\\mathrm{C}/(\\theta - t_1)\\) qanday o‘zgaradi? Qaysi holda natija aniqroq chiqadi?',
                  'Mis va po‘lat namunalarning solishtirma issiqlik sig‘imini o‘lchang va molyar issiqlik sig‘imi \\(C_\\mu = cM\\) ni hisoblang. Natijalarni '
                  '\\(3R = 24{,}9\\) J/(mol·K) bilan solishtiring: Dyulong–Pti qonuni bajariladimi?',
                  '«Natija» sahnasidagi Debay grafigida haroratni o‘zgartiring. Qaysi haroratda alyuminiy, mis va qo‘rg‘oshinning \\(C_V\\) qiymati \\(3R\\) '
                  'ning 90 foiziga yetadi? Nima uchun xona haroratida qo‘rg‘oshin Dyulong–Pti qiymatiga eng yaqin, olmos esa undan juda uzoq?']},
 17: {'app': 'tomchi-modellari.html',
      'text': 'Birinchi sahnada byuretka uchida tomchining o‘sishi va uzilishi ko‘rsatiladi: tomchi shakli Young–Laplas tenglamasidan hisoblangan, bo‘yin '
              'aylanasi πd bo‘ylab ta’sir etuvchi sirt taranglik kuchi F = πdσ va tomchi og‘irligi mg strelkalar bilan solishtiriladi, bo‘yin diametri d = '
              '2,10 mm o‘lchov mikroskopida o‘lchanadi. Ikkinchi sahnada bo‘sh byuks 0,001 g aniqlikdagi elektron tarozida tortiladi, unga N = 50 tomchi '
              'tomiziladi va bitta tomchi massasi m = M/N topiladi; suv va etil spirti bilan tajriba 3 martadan takrorlanadi. Uchinchi sahnada absolyut baho σ '
              '= mg/(πd) jadval qiymatidan ≈ 28 % kichik chiqishi va uni tuzatuvchi Xarkins–Braun koeffitsiyenti f(r/V<sup>1/3</sup>) tushuntiriladi, nisbiy '
              'usulda σ<sub>x</sub> = σ<sub>0</sub>(m<sub>x</sub>/m<sub>0</sub>)(f<sub>0</sub>/f<sub>x</sub>) bilan etil spirti va sovunli suvning sirt '
              'tarangligi, Styudent koeffitsiyenti bo‘yicha xatolik hamda suv sirt tarangligining temperaturaga bog‘liqligi ko‘rib chiqiladi.',
      'note': 'Boshqaruv: 1–3 tugmalari — sahnalar, probel — tomizish yoki 50 tomchilik tajriba, R — qaytadan, F — to‘liq ekran; sichqoncha bilan sahnani '
              'aylantirish va yaqinlashtirish mumkin. Soddalashtirishlar: tomchi shakli statik Young–Laplas yechimlaridan olingan, uzilish va tushish '
              'sekinlashtirib ko‘rsatiladi; uzilgan tomchi massasi m = f·πdσ/g, bunda f — Xarkins–Braun koeffitsiyenti: u x = r/V<sup>1/3</sup> ga bog‘liq va '
              'Lando–Oakley approksimatsiyasidan olinadi (suv 0,72; sovunli suv 0,67; etil spirti 0,66; Xarkins–Braun jadvalidan farqi ≈ 1 %), f ning bu '
              'qiymatdan qo‘shimcha og‘ishi alohida parametr (standart 0 %); tomizish tezligi, spirtning bug‘lanishi va xona temperaturasining o‘zgarishi '
              'modelda hisobga olinmagan; suvning σ(t) qiymatlari IAPWS formulasidan (20 °C da 72,74 mN/m), zichligi ρ(t) Kell formulasidan olingan. Modeldagi '
              'o‘lchov natijalari virtual: ular modeldagi haqiqiy qiymat atrofida tasodifiy tarqaladi, hisobotga faqat o‘zingiz o‘lchagan qiymatlarni yozing. '
              'Model Three.js (WebGL) kutubxonasi bilan ishlaydi va internetsiz ham ochiladi.',
      'hint': 'Model o‘zi tomchining uzilishini, 50 tomchini tortishni va nisbiy usulda sirt taranglik koeffitsiyentini hisoblashni ko‘rsatadi va '
              'tushuntiradi; so‘ng boshqaruv sizga o‘tadi.',
      'card': 'Byuretka uchidan tomchining uzilishi (Young–Laplas shakli, F = πdσ, Xarkins–Braun koeffitsiyenti f), 50 tomchini elektron tarozida tortish va '
              'nisbiy usul σ<sub>x</sub> = σ<sub>0</sub>(m<sub>x</sub>/m<sub>0</sub>)(f<sub>0</sub>/f<sub>x</sub>) bilan etil spirti va sovunli suvning sirt '
              'tarangligini aniqlash; xatolik va temperatura ta’siri.',
      'steps': [({'s': 'tomizish', 'seed': 3282, 'liq': 'suv', 'df': 0, 'mic': False, 'arrows': True, 'slow': 1, 'drip': True, 'truth': False, 'card': 'kuch'},
                 'Byuretka uchida osilgan suv tomchisini bo‘yin aylanasi bo‘ylab ta’sir etuvchi sirt taranglik kuchi ushlab turadi. Bu kuch aylana uzunligi '
                 'bilan sirt taranglik koeffitsiyentining ko‘paytmasiga teng: yigirma gradus Selsiydagi suv uchun u nol butun mingdan to‘rt yuz sakson '
                 'millinyutonni tashkil etadi. Tomchi og‘irligi chegaraviy qiymatga yetganda tomchi uziladi.'),
                ({'s': 'tomizish', 'mic': True},
                 'Bo‘yin diametrini o‘lchov mikroskopida o‘lchaymiz. Okulyar shkalasining har bir bo‘limi nol butun yuzdan besh millimetr, hisob aniqligi nol '
                 'butun yuzdan bir millimetr. Bo‘yinning chap cheti shkala boshida, o‘ng cheti ikki butun yuzdan o‘n millimetrda turibdi: diametr ikki butun '
                 'yuzdan o‘n millimetr, bo‘yin aylanasining uzunligi esa olti butun yuzdan oltmish millimetr.'),
                ({'s': 'tomizish', 'mic': False, 'slow': 0.25, 'drip': True, 'card': 'nega'},
                 'Harakat to‘rt marta sekinlashtirildi. Hisob ko‘rsatadiki, tomchi og‘irligi sirt taranglik kuchining taxminan yetmish olti foiziga yetganda '
                 'muvozanat buziladi; bo‘yin ingichkalashib uziladi va osilgan suyuqlikning to‘rt foizicha qismi uchda qoladi. Shuning uchun tushgan tomchi '
                 'og‘irligi bu kuchning yetmish ikki foizicha bo‘ladi — bu ulush Xarkins-Braun koeffitsiyenti deyiladi, u tomchi hajmiga bog‘liq. Tomchilar '
                 'ikki-uch sekundda bittadan tushishi kerak.'),
                ({'s': 'tortish', 'seed': 3282, 'liq': 'suv', 'df': 0, 'spd': 10, 'truth': False, 'w0': True, 'card': 'jad'},
                 'Endi tortishga o‘tamiz. Toza va quruq byuks elektron tarozida tortiladi, tarozining bo‘linish qiymati nol butun mingdan bir gramm: bo‘sh '
                 'byuksning massasi o‘n sakkiz butun mingdan to‘rt yuz yigirma to‘rt gramm. Termometr yigirma gradus Selsiyni ko‘rsatmoqda; bu temperaturada '
                 'suvning sirt tarangligi yetmish ikki butun yuzdan yetmish to‘rt millinyuton taqsim metr.'),
                ({'s': 'tortish', 'go': True, 'fast': True, 'card': 'jad'},
                 'Jo‘mrakni ochib, byuksga ellik tomchi suv tomizamiz va ularni sanagich bilan sanaymiz; bu jarayon darhol yakunlandi. Byuks yana tortiladi: '
                 'yigirma butun mingdan bir yuz to‘qson olti gramm. Ikki tortish farqi ellik tomchining massasi, ya’ni bir butun mingdan yetti yuz yetmish '
                 'ikki gramm, bitta tomchining massasi esa o‘ttiz besh butun yuzdan qirq to‘rt milligramm.'),
                ({'s': 'tortish', 'rep': 2, 'card': 'abs'},
                 'Tajribani yana ikki marta takrorlaymiz. Bitta tomchi massasining o‘rtacha qiymati o‘ttiz besh butun yuzdan o‘ttiz yetti milligramm. Absolyut '
                 'formula sirt taranglik uchun ellik ikki butun o‘ndan olti millinyuton taqsim metr beradi, bu jadvaldagi qiymatdan yigirma sakkiz foizcha '
                 'kam. Uni Xarkins-Braun koeffitsiyentiga, ya’ni nol butun mingdan yetti yuz yigirma uchga bo‘lsak, yetmish ikki butun o‘ndan yetti '
                 'millinyuton taqsim metr chiqadi — bu jadval qiymatiga mos.'),
                ({'s': 'tortish', 'liq': 'spirt', 'rep': 3, 'card': 'jad'},
                 'Byuretka va byuks yuvilib quritiladi va xuddi shu byuretkaga etil spirti quyiladi. Uchta tajribada ellik tomchi spirtning massasi nol butun '
                 'mingdan to‘rt yuz to‘qson yetti gramm atrofida chiqdi, bitta tomchining o‘rtacha massasi to‘qqiz butun yuzdan to‘qson uch milligramm. Spirt '
                 'tomchisi suv tomchisidan uch martadan ham ko‘proq yengil, chunki spirtning sirt tarangligi ancha kichik.'),
                ({'s': 'natija', 'seed': 3282, 'df': 0, 'T': 20, 'truth': False, 'all': True, 'card': 'spirt'},
                 'Nisbiy usulda bo‘yin diametri qisqarib ketadi, Xarkins-Braun koeffitsiyenti esa qisqarmaydi: kichikroq spirt tomchisi uchun u nol butun '
                 'mingdan olti yuz oltmish to‘rt, suv uchun nol butun mingdan yetti yuz yigirma uch. Suvning sirt tarangligini, ya’ni yetmish ikki butun '
                 'yuzdan yetmish to‘rt millinyuton taqsim metrni, faqat massalar nisbatiga ko‘paytirsak, yigirma butun yuzdan qirq uch chiqadi — sakkiz '
                 'foizcha kam. Koeffitsiyentlar nisbatiga, ya’ni bir butun mingdan to‘qsonga ham ko‘paytirib, yigirma ikki butun yuzdan yigirma yetti '
                 'millinyuton taqsim metr topamiz.'),
                ({'s': 'natija', 'card': 'xato'},
                 'Xatolikni baholaymiz. Tasodifiy xatolik va asbob xatoligi birgalikda spirt uchun bir butun yuzdan yigirma to‘qqiz foiz, suv uchun nol butun '
                 'yuzdan ellik foiz nisbiy xatolik beradi. Xarkins-Braun koeffitsiyentlarining har biri taxminan bir foiz aniqlikda ma’lum, ularning nisbati '
                 'uchun bu bir butun o‘ndan to‘rt foiz. Umumiy nisbiy xatolik ikki foiz, natija: yigirma ikki butun o‘ndan uch plyus-minus nol butun o‘ndan '
                 'to‘rt millinyuton taqsim metr.'),
                ({'s': 'natija', 'card': 'sovun'},
                 'Suvga ozgina suyuq sovun qo‘shib, tajriba takrorlandi. Bitta tomchining massasi o‘n uch butun yuzdan sakson bir milligrammgacha kamaydi; '
                 'Xarkins-Braun tuzatmasi bilan sirt taranglik o‘ttiz butun o‘ndan yetti millinyuton taqsim metr chiqdi, ya’ni toza suvnikidan ikki butun '
                 'yuzdan o‘ttiz yetti marta kichik. Sovun molekulalari sirtga yig‘ilib, sirt qatlamidagi molekulalararo tortishishni susaytiradi.'),
                ({'s': 'natija', 'T': 40, 'card': 'temp'},
                 'Temperatura ortishi bilan sirt taranglik kamayadi. Suv qirq gradus Selsiygacha isitilsa, uning sirt tarangligi yetmish ikki butun yuzdan '
                 'yetmish to‘rt millinyuton taqsim metrdan oltmish to‘qqiz butun yuzdan oltmish millinyuton taqsim metrgacha, ya’ni to‘rt butun o‘ndan uch '
                 'foiz kamayadi. Bitta tomchi esa to‘rt butun o‘ndan olti foiz yengillashib, o‘ttiz uch butun yuzdan yetmish to‘rt milligramm bo‘ladi: issiq '
                 'suv tomchisi kichikroq, shuning uchun Xarkins-Braun koeffitsiyenti ham biroz kamayadi.'),
                ({'s': 'natija', 'T': 20, 'card': 'manba'},
                 'Asosiy xatolik manbalari: tomchilarni noto‘g‘ri sanash, chunki bitta ortiqcha tomchi massani ikki foizga o‘zgartiradi; juda tez tomizish; '
                 'byuretka uchi va byuksning ifloslanishi; spirtning bug‘lanishi va temperaturaning o‘zgarishi. Har bir suyuqlik uchun tajribani kamida uch '
                 'marta takrorlang va natijani Styudent koeffitsiyenti yordamida baholang.')],
      'simtask': ['«Tortish» sahnasida suv uchun 3 ta tajriba o‘tkazing va bitta tomchi massasini \\(m_0 = \\bar M/N\\) bo‘yicha P = 0,95 ishonchlilik bilan '
                  'toping. Absolyut formula \\(\\sigma = m_0 g/(\\pi d)\\) bilan sirt taranglikni hisoblang, jadvaldagi qiymat bilan solishtiring va \\(f = '
                  'm_0 g/(\\pi d \\sigma_0)\\) ni toping. Uni \\(x = r/V^{1/3}\\), \\(V = m_0/\\rho\\) bo‘yicha Xarkins–Braun koeffitsiyenti \\(f(x)\\) bilan '
                  'solishtiring.',
                  'Etil spirti uchun tajribani takrorlang va nisbiy usulda oddiy nisbat \\(\\sigma_0 m_x/m_0\\) ni hamda Xarkins–Braun tuzatmasi bilan '
                  '\\(\\sigma_x = \\sigma_0 (m_x/m_0)(f_0/f_x)\\) ni hisoblang. Xatolikni \\(\\varepsilon = '
                  '\\sqrt{\\varepsilon_x^2+\\varepsilon_0^2+\\varepsilon_f^2}\\), \\(\\varepsilon_f = 1{,}4\\,\\%\\) bo‘yicha baholang va natijani \\(\\sigma '
                  '= (\\bar\\sigma \\pm \\Delta\\sigma)\\) mN/m ko‘rinishida yozing.',
                  'Sovunli suv bilan tajriba o‘tkazing: uning sirt tarangligi toza suvnikidan necha marta kichik? Natijani sirt-faol modda molekulalarining '
                  'tuzilishi bilan tushuntiring.',
                  '«Natija» sahnasida suv temperaturasini 10 °C dan 80 °C gacha o‘zgartiring: 50 tomchi massasi necha foizga o‘zgaradi? Temperatura 2 °C ga '
                  'noto‘g‘ri olinsa, nisbiy usul natijasi qanchaga siljiydi?',
                  '«Tomchi» sahnasida suv, etil spirti va sovunli suv tomchilarining uzilish oldidagi shaklini solishtiring. Nega tushgan tomchi og‘irligi πdσ '
                  'dan kichik va uning bir qismi uchda qoladi?']},
 26: {'app': 'ignalar-modellari.html',
      'text': 'Model yassi-parallel shisha plastinka orqali o‘tgan nur yo‘lini ignalar usulida qurishni ko‘rsatadi. 1-sahnada qog‘ozdagi qiya chiziq bo‘ylab A '
              'va B ignalar sanchilgan; plastinka orqali qarab, C va D ignalar A, B ning tasvirlari bilan bir chiziqqa qo‘yiladi («Plastinka orqali» '
              'ko‘rinishida ignalar tasvirining siljishi ko‘rinadi). 2-sahnada teshiklar orqali tushgan va chiqqan nurlar chiziladi, transportir bilan α va β '
              'o‘lchanib n = sin α / sin β topiladi; aylana usulida n = a/b, chizg‘ich bilan esa nurning parallel siljishi δ o‘lchanadi va δ = d sin(α − '
              'β)/cos β bilan solishtiriladi. 3-sahnada to‘rt burchakdagi natijalar jadvali, o‘rtacha qiymat, Styudent koeffitsiyenti bilan tasodifiy xatolik, '
              'burchak o‘lchash xatoligi hissasi, yakuniy natija n = (n̄ ± Δn), P = 0,95 hamda kron va flint shisha bilan taqqoslash beriladi.',
      'note': 'Boshqaruv: sahnalar — chap yuqoridagi tugmalar yoki klaviaturada 1–3; probel — navbatdagi amal (C va D ni sanchish, plastinka orqali qarash, '
              'keyingi chizma ko‘rinishi, to‘rt burchakda o‘lchash); R — qaytadan, F — to‘liq ekran; sahnani sichqoncha bilan aylantiring, g‘ildirak bilan '
              'yaqinlashtiring. 1-sahnada tushish burchagi (30°, 40°, 50°, 60°), plastinka qalinligi (10, 20, 40 mm) va nishon olish xatoligi σ tanlanadi; C '
              'va D ni qo‘lda ham sanchish mumkin, «Plastinka orqali» ko‘rinishida lupa bor. Soddalashtirishlar: shishaning sindirish ko‘rsatkichi modelda '
              '1,509 deb olingan (kron shisha oralig‘ida, 28-laboratoriya natijasiga teng); plastinka orqali qarashda faqat gorizontal tekislikdagi sinish '
              'hisobga olinadi va shisha ortidagi fon sindirilmaydi; transportir doiraviy (360°) qilib chizilgan. Modeldagi o‘lchov natijalari virtual: ular '
              'modeldagi haqiqiy nur yo‘liga nishon olish va chizishning tasodifiy xatoliklarini qo‘shib hosil qilinadi, burchaklar 0,5° gacha, uzunliklar 0,1 '
              'mm gacha yaxlitlanadi; hisobotga faqat o‘zingiz o‘lchagan qiymatlarni yozing. Model Three.js (WebGL) kutubxonasi bilan ishlaydi va internetsiz '
              'ham ochiladi.',
      'hint': 'Model o‘zi ignalarni sanchishni, plastinka orqali nishon olishni, nur yo‘lini chizib burchaklarni transportir va aylana usuli bilan o‘lchashni, '
              'nurning siljishini hamda natija va xatolikni hisoblashni ko‘rsatadi va tushuntiradi; so‘ng boshqaruv sizga o‘tadi.',
      'card': 'Ignalar usuli: yassi-parallel plastinka orqali nur yo‘lini qurish, transportir bilan α, β ni o‘lchash va n = sin α / sin β, aylana usuli n = '
              'a/b, nurning parallel siljishi δ = d sin(α − β)/cos β; to‘rt burchakda o‘lchash, Styudent koeffitsiyenti bilan xatolik, kron yoki flint shisha.',
      'steps': [({'s': 'ignalar', 'seed': 1287475, 'a': 50, 'd': 10, 'sig': 0.1, 'cam': 'umumiy', 'zoom': False, 'ray': True, 'reveal': False, 'reset': True},
                 'Taxtaga oq qog‘oz mahkamlangan, uning ustida qalinligi o‘n millimetr bo‘lgan yassi-parallel shisha plastinka turibdi; plastinka chegaralari '
                 'qalam bilan chizilgan. Ignalar nurning yo‘lini belgilaydi: bir tomondagi ikki igna tushgan nurni, ikkinchi tomondagi ikki igna esa '
                 'plastinkadan chiqqan nurni ko‘rsatadi.'),
                ({'a': 50, 'cam': 'tepa', 'ray': True},
                 'Plastinkaning narigi tomonida normal va unga ellik gradus burchak ostida qiya chiziq chizilgan. Birinchi ikki igna shu chiziq bo‘ylab '
                 'sanchilgan, ular orqali o‘tgan to‘g‘ri chiziq plastinkaga tushgan nurdir. Sariq chiziq yorug‘likning shisha ichida sinishini va undan '
                 'avvalgi yo‘nalishiga parallel holda chiqishini ko‘rsatadi.'),
                ({'cam': 'nishon'},
                 'Endi plastinkaning bu tomonidan, ko‘zni qog‘ozga yaqin tutib, shisha orqali qaraymiz. Ignalarning shisha orqali ko‘ringan pastki qismlari '
                 'ustki qismlariga nisbatan yon tomonga siljigan: yorug‘lik shishaga kirishda va undan chiqishda sinadi, shuning uchun biz ignalarning o‘zini '
                 'emas, ularning siljigan tasvirlarini ko‘ramiz.'),
                ({'place': True},
                 'Ikkinchi tomondagi ikki ignani shunday sanchamizki, ular va birinchi ignalarning shisha orqali ko‘ringan tasvirlari bitta to‘g‘ri chiziqda, '
                 'bir-birini to‘sib ko‘rinsin. Endi tasvirlar yaqin ignalar ortida yashiringan. Modelda nishon olishning tasodifiy xatoligi nol butun o‘ndan '
                 'bir millimetr deb olingan.'),
                ({'s': 'chizish', 'seed': 1287475, 'a': 50, 'd': 10, 'sig': 0.1, 'place': True, 'view': 'chizma', 'reveal': False},
                 'Plastinka va ignalar olindi, qog‘ozda ignalarning teshiklari qoldi. Teshiklar orqali tushgan va chiqqan nurlarni chizamiz, ularning '
                 'plastinka chegaralari bilan kesishish nuqtalarini tutashtiramiz: bu kesma shisha ichidagi singan nurdir. Kirish nuqtasida chegaraga '
                 'perpendikulyar normal o‘tkazamiz.'),
                ({'view': 'transportir'},
                 'Transportirni markazi kirish nuqtasida, noli normal bo‘ylab yotadigan qilib qo‘yamiz. Bo‘linma qiymati bir gradus, burchakni yarim '
                 'gradusgacha baholaymiz: tushish burchagi ellik gradus, sinish burchagi o‘ttiz butun o‘ndan besh gradus.'),
                ({'view': 'transportir'},
                 'Snellius qonuniga ko‘ra sindirish ko‘rsatkichi tushish burchagi sinusining sinish burchagi sinusiga nisbatiga teng. Ellik gradus sinusi nol '
                 'butun mingdan yetti yuz oltmish olti, o‘ttiz butun o‘ndan besh gradus sinusi nol butun mingdan besh yuz sakkiz, ularning nisbati bir butun '
                 'mingdan besh yuz to‘qqiz.'),
                ({'view': 'aylana'},
                 'Sindirish ko‘rsatkichini transportirsiz ham topish mumkin. Sirkul bilan kirish nuqtasi atrofida radiusi ellik millimetr aylana chizamiz va '
                 'nurlar bilan kesishgan nuqtalardan normalgacha masofalarni chizg‘ich bilan o‘lchaymiz: o‘ttiz sakkiz butun o‘ndan uch va yigirma besh butun '
                 'o‘ndan to‘rt millimetr. Ularning nisbati bir butun mingdan besh yuz sakkiz.'),
                ({'view': 'siljish'},
                 'Plastinkadan chiqqan nur tushgan nurga parallel, lekin yon tomonga siljigan. Chizg‘ich bilan o‘lchangan siljish uch butun o‘ndan to‘qqiz '
                 'millimetr. Hisob bo‘yicha siljish plastinka qalinligini burchaklar ayirmasining sinusiga ko‘paytirib, sinish burchagi kosinusiga bo‘lganga '
                 'teng, bu ham uch butun o‘ndan to‘qqiz millimetr.'),
                ({'s': 'natija', 'seed': 1287475, 'a': 50, 'd': 10, 'sig': 0.1, 'all': True, 'reveal': False, 'card': 'jadval'},
                 'Tajriba to‘rt xil tushish burchagida takrorlandi: o‘ttiz, qirq, ellik va oltmish gradus. Har bir burchak uchun topilgan sindirish '
                 'ko‘rsatkichi bir butun mingdan to‘rt yuz to‘qson sakkizdan bir butun mingdan besh yuz yigirma birgacha, ularning o‘rtacha qiymati bir butun '
                 'mingdan besh yuz o‘n.'),
                ({'card': 'hisob'},
                 'To‘rt o‘lchov uchun Styudent koeffitsiyenti uch butun yuzdan o‘n sakkiz, tasodifiy xatolik nol butun mingdan o‘n besh. Burchakni yarim '
                 'gradus aniqlikda o‘lchash xatoligining hissasi o‘rtacha nol butun mingdan o‘ttiz. Absolyut xatolik nol butun mingdan o‘ttiz to‘rt, nisbiy '
                 'xatolik ikki butun o‘ndan ikki foiz.'),
                ({'card': 'kron'},
                 'Natija: sindirish ko‘rsatkichi bir butun yuzdan ellik bir plyus-minus nol butun yuzdan uch, ishonchlilik ehtimoli nol butun yuzdan to‘qson '
                 'besh. Bu qiymat kron shisha oralig‘iga tushadi va flint shishaning bir butun o‘ndan oltidan bir butun o‘ndan yettigacha bo‘lgan '
                 'qiymatlaridan aniq farq qiladi.'),
                ({'card': 'siljish'},
                 'Nurning siljishi tushish burchagi ortishi bilan ortadi: o‘ttiz gradusda bir butun o‘ndan to‘qqiz, oltmish gradusda besh butun o‘ndan ikki '
                 'millimetr. O‘lchangan nuqtalar formula bo‘yicha chizilgan egri chiziq yaqinida yotadi, bu chiqqan nurning tushgan nurga parallel ravishda '
                 'siljishini tasdiqlaydi.'),
                ({'card': 'manba'},
                 'Asosiy xatolik manbai ignalarni nishonga olish va teshiklar orqali chiziq o‘tkazishdir. Shisha ichidagi nur yo‘li atigi o‘n bir butun o‘ndan '
                 'olti millimetr, shuning uchun chiqish nuqtasi nol butun o‘ndan bir millimetrga siljisa, sinish burchagi nol butun o‘ndan to‘rt gradusga '
                 'o‘zgaradi. Qalinroq plastinka aniqroq natija beradi, mikroskop usuli esa taxminan to‘rt marta aniqroq.')],
      'simtask': ['«Ignalarni sanchish» sahnasida «C va D ni qo‘lda sanchish» ni yoqing va «Plastinka orqali» ko‘rinishida C, D ni A, B tasvirlari ular ortida '
                  'yashiringuncha suring. So‘ng «Nur yo‘lini chizish» sahnasida \\(\\alpha\\) va \\(\\beta\\) ni o‘qib, \\(n = \\sin\\alpha/\\sin\\beta\\) ni '
                  'hisoblang va natijani jadvalga yozing; buni 30°, 40°, 50°, 60° da takrorlang.',
                  '«Natija va xatolik» sahnasidagi to‘rt o‘lchov bo‘yicha \\(\\bar n\\), \\(S_{\\bar n}\\), \\(\\Delta_t = t\\,S_{\\bar n}\\), \\(\\Delta_a = '
                  'n\\sqrt{(\\mathrm{ctg}\\,\\alpha\\,\\Delta\\alpha)^2 + (\\mathrm{ctg}\\,\\beta\\,\\Delta\\beta)^2}\\) va \\(\\Delta n = \\sqrt{\\Delta_t^2 '
                  '+ \\Delta_a^2}\\) ni o‘zingiz hisoblang va model jadvali bilan solishtiring.',
                  'Aylana usulida \\(a\\) va \\(b\\) ni o‘lchab, \\(n = a/b\\) ni toping va transportir bilan topilgan qiymat bilan solishtiring. Qaysi usul '
                  'aniqroq va nima uchun?',
                  'Plastinka qalinligini 10, 20 va 40 mm qilib, har birida \\(\\delta\\) ni o‘lchang va \\(\\delta = d\\sin(\\alpha-\\beta)/\\cos\\beta\\) '
                  'bilan solishtiring. Nima uchun qalin plastinkada \\(n\\) aniqroq chiqadi?',
                  'Nishon olish xatoligi \\(\\sigma\\) ni 0,05 mm dan 0,3 mm gacha o‘zgartirib, har safar to‘rt burchakda o‘lchang. \\(\\Delta n\\) qanday '
                  'o‘zgaradi va qaysi \\(\\sigma\\) da natija kron va flint shishani ajratishga yetmay qoladi?']},
 27: {'app': 'mikroskop-modellari.html',
      'text': 'Model uch sahnadan iborat. «Tuzilish» sahnasida biologik mikroskop qismlari (okulyar, tubus, revolver, 8× va 40× obyektivlar, predmet stoli, '
              'makro- va mikrovint, kondensor, yoritgich) nomlari bilan ko‘rsatiladi va masshtabsiz nurlar sxemasi chiziladi: obyektiv haqiqiy, teskari, '
              'kattalashgan oraliq tasvir beradi, okulyar 25 sm masofada mavhum tasvir hosil qiladi; Γ = Γ<sub>ob</sub>·Γ<sub>ok</sub> ≈ '
              '(δ/F<sub>ob</sub>)(D/F<sub>ok</sub>). «Kattalashtirish» sahnasida obyekt-mikrometr tasviri ikki ko‘z bilan kuzatish usulida 25 sm dagi '
              'millimetrli qog‘oz ustida ko‘rinadi, l kesma tasvirining uzunligi L belgilanadi va Γ = L/l xatoligi bilan hisoblanadi; barcha juftliklar '
              'nominal qiymat bilan solishtiriladi. «Okulyar-mikrometr» sahnasida shkala kalibrlanadi (40×: 50 bo‘lim = 0,12 mm), soch yoki tuz kristali '
              'o‘lchami topiladi va ajrata olish chegarasi d<sub>min</sub> ≈ 0,61λ/A ko‘rsatiladi.',
      'note': 'Boshqaruv: 1–3 — sahnalar; probel — asosiy amal (nurlarni chizish, n marta belgilash, nol chiziqlarini ustma-ust qo‘yish, n joyda o‘lchash); R '
              '— qaytadan; F — to‘liq ekran; sichqoncha bilan aylantirish va yaqinlashtirish. Soddalashtirishlar: nurlar sxemasi masshtabsiz; obyektivlar '
              'parfokal deb olingan; obyektiv va okulyarlarning «haqiqiy» kattalashtirishi markirovkadan 0,2–1,8 % kichik qilib olingan (model tanlovi), '
              'shuning uchun o‘lchangan Γ nominaldan 1–3 % kam chiqadi; sonli aperturalar 0,20 va 0,65 — tipik qiymatlar, 1,25 — taqqoslash uchun immersion '
              'obyektiv; okulyar-mikrometrning 40× dagi bo‘lim qiymati laboratoriya matnidagi 2,4 mkm ga teng; ko‘zning ajrata olishi 1′ deb olingan. '
              'Modeldagi o‘lchov natijalari virtual: belgilash va hisob xatoliklari tasodifiy sonlar generatori bilan modellashtirilgan — hisobotga faqat '
              'o‘zingiz o‘lchagan qiymatlarni yozing. Model Three.js (WebGL) kutubxonasi bilan ishlaydi va internetsiz ham ochiladi.',
      'hint': 'Model o‘zi mikroskop qismlarini, nurlar yo‘lini, ikki ko‘z bilan kuzatish usulida kattalashtirishni o‘lchashni, okulyar-mikrometrni '
              'kalibrlashni va ajrata olish chegarasini ko‘rsatadi va tushuntiradi; so‘ng boshqaruv sizga o‘tadi.',
      'card': 'Mikroskop tuzilishi va nurlar yo‘li, ikki ko‘z bilan kuzatish usulida kattalashtirishni o‘lchash: Γ = L/l, Γ = Γ<sub>ob</sub>·Γ<sub>ok</sub> ≈ '
              'δD/(F<sub>ob</sub>F<sub>ok</sub>); okulyar-mikrometrni kalibrlash va ajrata olish chegarasi d<sub>min</sub> ≈ 0,61λ/A.',
      'steps': [({'s': 'tuzilish', 'seed': 27, 'ob': 8, 'ok': 10, 'scheme': False, 'names': True, 'iris': 60},
                 'Bu biologik mikroskop. Optik qismi — revolverdagi sakkiz va qirq karra obyektivlar, tubus va okulyar; qutida yetti, o‘n va o‘n besh karra '
                 'okulyarlar hamda okulyar-mikrometr turibdi. Mexanik qismi — shtativ, predmet stoli, qisqichlar, makrovint va mikrovint; pastda yoritgich, '
                 'kondensor va iris-diafragma joylashgan.'),
                ({'s': 'tuzilish', 'ob': 8, 'ok': 10, 'scheme': True, 'names': True, 'go': True},
                 'Nurlar yo‘lini ko‘raylik. Buyum obyektiv fokusidan sal uzoqroqda turadi va obyektiv uning haqiqiy, teskari, kattalashgan oraliq tasvirini '
                 'okulyar fokusi yaqinida hosil qiladi. Okulyar lupa vazifasini bajaradi: ko‘z mavhum tasvirni yigirma besh santimetr masofada ko‘radi. Sakkiz '
                 'karra obyektivning fokus masofasi yigirma millimetr, o‘n karra okulyarniki yigirma besh millimetr.'),
                ({'s': 'tuzilish', 'ob': 40, 'ok': 15, 'scheme': True, 'names': True, 'go': True},
                 'Umumiy kattalashtirish obyektiv va okulyar kattalashtirishlarining ko‘paytmasiga teng. Obyektivniki tubusning optik uzunligi o‘n olti '
                 'santimetrni uning fokus masofasiga, okulyarniki esa eng yaxshi ko‘rish masofasi yigirma besh santimetrni okulyar fokus masofasiga bo‘lib '
                 'topiladi. Qirq karra obyektiv va o‘n besh karra okulyar bilan kattalashtirish olti yuz marta.'),
                ({'s': 'kattalashtirish',
                  'seed': 210,
                  'ob': 8,
                  'ok': 7,
                  'l': 1,
                  'paper': 25,
                  'n': 5,
                  'zc': 1.6,
                  'zf': 0,
                  'zoom': False,
                  'truth': False,
                  'iris': 60},
                 'Endi kattalashtirishni o‘lchaymiz. Predmet stolida obyekt-mikrometr: bir millimetr yuz bo‘limga bo‘lingan, bo‘lim qiymati nol butun yuzdan '
                 'bir millimetr. Sakkiz karra obyektiv va yetti karra okulyarni o‘rnatdik, nominal kattalashtirish ellik olti. Hozircha tasvir xira — '
                 'mikroskop fokuslanmagan.'),
                ({'s': 'kattalashtirish', 'focus': True},
                 'Avval makrovint bilan tubus sekin tushiriladi va taxminiy aniq tasvir topiladi, so‘ng mikrovint bilan tasvir to‘liq aniqlanadi. Mikrovint '
                 'barabanining bir bo‘limi nol butun mingdan ikki millimetrga to‘g‘ri keladi. Endi obyekt-mikrometr chiziqlari aniq ko‘rinmoqda.'),
                ({'s': 'kattalashtirish', 'zoom': True},
                 'Ikki ko‘z bilan kuzatish usuli: chap ko‘z okulyarga, o‘ng ko‘z esa ko‘zdan yigirma besh santimetr masofadagi millimetrli qog‘ozga qaraydi. '
                 'Ikki tasvir ustma-ust tushadi va kattalashgan shkala qog‘ozdagi millimetr chiziqlari ustida ko‘rinadi. Tasvirning bir uchi santimetr '
                 'chizig‘iga to‘g‘rilanadi, ikkinchi uchi qalam bilan belgilanadi.'),
                ({'s': 'kattalashtirish', 'zoom': True, 'measure': True},
                 'Bir millimetrlik kesma tasvirining uchlari besh marta belgilandi. O‘rtacha qiymat ellik besh millimetr; Styudent koeffitsiyenti ikki butun '
                 'yuzdan yetmish sakkiz, absolyut xatolik bir butun yuzdan to‘qqiz millimetr, nisbiy xatolik ikki foiz. Demak, kattalashtirish ellik besh — '
                 'nominal ellik oltidan bir butun o‘ndan sakkiz foiz kam.'),
                ({'s': 'kattalashtirish', 'ob': 40, 'ok': 10, 'l': 0.1, 'zoom': True, 'measure': True},
                 'Qirq karra obyektiv va o‘n karra okulyar bilan nol butun o‘ndan bir millimetrlik kesma olindi. Tasvir uzunligining o‘rtacha qiymati o‘ttiz '
                 'to‘qqiz millimetr, kattalashtirish uch yuz to‘qson, nominal esa to‘rt yuz. Tasvir qisqaroq bo‘lgani uchun nisbiy xatolik ikki butun o‘ndan '
                 'sakkiz foizga oshdi: kattalashtirish uch yuz to‘qson plyus-minus o‘n bir.'),
                ({'s': 'kattalashtirish', 'zoom': False, 'all': True},
                 'Qolgan juftliklar ham o‘lchandi. Jadvalda barcha juftliklar uchun o‘lchangan kattalashtirish nominaldan biroz kichik, farq ikki butun o‘ndan '
                 'besh foizdan oshmaydi. Asosiy xatolik manbalari: tasvir uchlarini belgilash aniqligi plyus-minus bir millimetr, qog‘ozgacha masofaning '
                 'yigirma besh santimetrdan farqi va noaniq fokuslash.'),
                ({'s': 'kalibrlash', 'seed': 12, 'mode': 'shkala', 'ob': 40, 'xs': -14, 'align': True, 'n': 6, 'sample': 'soch', 'truth': False, 'iris': 60},
                 'Okulyar-mikrometrni kalibrlaymiz: uning shkalasi okulyar fokus tekisligida turadi, shuning uchun bo‘lim qiymati har bir obyektiv uchun '
                 'alohida topiladi. Qirq karra obyektiv bilan nol chiziqlari ustma-ust qo‘yilsa, okulyar shkalasining ellik bo‘limi obyekt-mikrometrning o‘n '
                 'ikki bo‘limiga, ya’ni nol butun yuzdan o‘n ikki millimetrga to‘g‘ri keladi. Bo‘lim qiymati ikki butun o‘ndan to‘rt mikrometr.'),
                ({'s': 'kalibrlash', 'mode': 'olchash', 'sample': 'soch', 'ob': 40, 'n': 6, 'measure': True},
                 'Endi odam sochining qalinligini o‘lchaymiz: stol surilib, sochning olti joyida u necha bo‘lim egallashi sanaladi. O‘rtacha qiymat yigirma '
                 'sakkiz bo‘lim, qalinlik oltmish yetti butun o‘ndan ikki mikrometr. Hisob va kalibrlash xatoliklari birgalikda besh foiz nisbiy xatolik '
                 'beradi: soch qalinligi oltmish yetti plyus-minus uch mikrometr.'),
                ({'s': 'kalibrlash', 'mode': 'ajratish', 'A': 0.65, 'lam': 550, 'sep': 0.6, 'G': 400},
                 'Mikroskop imkoniyati cheksiz emas: difraksiya tufayli nuqta dog‘ bo‘lib tasvirlanadi. Besh yuz ellik nanometrli yashil nurda nol butun '
                 'yuzdan oltmish besh aperturali obyektiv nol butun yuzdan ellik ikki mikrometrdan yaqin nuqtalarni ajratmaydi; immersion obyektivda (apertura '
                 'bir butun yuzdan yigirma besh) bu chegara nol butun yuzdan yigirma yetti mikrometrgacha, binafsha nurda esa nol butun o‘ndan ikki '
                 'mikrometrgacha kamayadi. Foydali kattalashtirish aperturaning besh yuz — ming baravari, undan ortig‘i bo‘sh kattalashtirish.'),
                ({'s': 'tuzilish', 'seed': 27, 'ob': 40, 'ok': 10, 'scheme': True, 'names': True, 'go': True},
                 'Xulosa: obyektivning fokus masofasini tubusning optik uzunligini uning kattalashtirishiga bo‘lib baholash mumkin. Qirq karra obyektiv uchun '
                 'o‘n olti santimetrni qirqqa bo‘lsak, to‘rt millimetr chiqadi. O‘n karra okulyar bilan nominal umumiy kattalashtirish to‘rt yuz; qisqa '
                 'fokusli obyektiv buyumga juda yaqin keltiriladi, shuning uchun uni makrovint bilan ehtiyotkorlik bilan tushirish kerak.')],
      'simtask': ['«Kattalashtirish» sahnasida 8× obyektiv va 7× okulyar uchun \\(l=1\\) mm kesma tasvirini besh marta belgilang; \\(\\bar L\\), \\(\\Delta '
                  'L\\) va \\(\\Gamma=\\bar L/l\\) ni hisoblab, nominal 56 bilan solishtiring.',
                  'Barcha obyektiv–okulyar juftliklari uchun \\(\\Gamma\\) ni o‘lchang va \\((\\Gamma-\\Gamma_\\text{nom})/\\Gamma_\\text{nom}\\) farqlarini '
                  'jadvalga yozing. Qaysi juftlikda nisbiy xatolik eng katta va nima uchun?',
                  '8× va 10× juftligi uchun qog‘ozni 20 sm va 30 sm masofaga qo‘yib, \\(L\\) ni o‘lchang. \\(L\\) masofaga proporsional o‘zgaradimi? '
                  '\\(\\Gamma=L/l\\) formulasi uchun qog‘ozni aynan 25 sm da qo‘yish nima uchun zarur?',
                  '«Okulyar-mikrometr» sahnasida 8× va 40× obyektivlar uchun bo‘lim qiymati \\(c\\) ni toping va ularning nisbatini obyektivlar '
                  'kattalashtirishlari nisbati bilan solishtiring; so‘ng sochning qalinligini ikkala obyektiv bilan o‘lchab, nisbiy xatoliklarni taqqoslang.',
                  '«Ajrata olish» rejimida \\(\\lambda=550\\) nm va \\(A=0{,}65\\) uchun ikki nuqta ajraladigan eng kichik masofani toping va '
                  '\\(d_\\text{min}=0{,}61\\lambda/A\\) bilan solishtiring. \\(\\Gamma=100\\) va \\(\\Gamma=2000\\) da ko‘rinishni taqqoslab, «bo‘sh» '
                  'kattalashtirishni tushuntiring.']},
 28: {'app': 'korinma-qalinlik-modellari.html',
      'text': 'Model ko‘rinma chuqurlik usulini to‘rt sahnada ko‘rsatadi. «Mikrometr» sahnasida shisha plastinkaning haqiqiy qalinligi d mikrometr (0,01 mm) '
              'bilan besh joyda o‘lchanadi, shkalalar yaqindan ko‘rinadi. «Mikroskop» sahnasida mikroskop (8× · 10×) avval plastinka orqali pastki belgiga, '
              'so‘ng ustki belgiga fokuslanadi: okulyarda belgi faqat fokus yaqinida keskin ko‘rinadi, ko‘rsatishlar mikrovint barabani (50 × 0,002 mm) va '
              'aylanishlar sanagichidan o‘qiladi, h = R<sub>2</sub> − R<sub>1</sub>; vint lyufti ta’sirini sinash mumkin. «Nurlar yo‘li» sahnasida sin α = n '
              'sin β, paraksial nurlar uchun h = d/n va chekka nurlarda ko‘rinma chuqurlikning kamayishi ko‘rsatiladi. «Natija» sahnasida d̄ va h̄ Styudent '
              'usulida ishlanadi, n = d̄/h̄, ε<sub>n</sub> = √(ε<sub>d</sub>² + ε<sub>h</sub>²) va natija 26-ish bilan solishtiriladi.',
      'note': 'Boshqaruv: 1–4 — sahnalar (mikrometr, mikroskop, nurlar yo‘li, natija); probel — keyingi o‘lchash (keyingi joy yoki keyingi fokuslash); R — '
              'sahnani qaytadan boshlash; F — to‘liq ekran; sichqoncha bilan sahnani aylantirish va yaqinlashtirish mumkin; «Yangi tajriba (boshqa namuna)» — '
              'yangi tasodifiy seriya. Soddalashtirishlar: fokus paraksial tasvirga qo‘yiladi — haqiqiy obyektivda (NA ≈ 0,2) plastinkaning sferik '
              'aberratsiyasi eng keskin tasvir holatini bir necha mkm ga siljitishi mumkin; fokuslash tarqoqligi (2–4 mkm), ko‘z akkomodatsiyasi, plastinka '
              'ponasimonligi va vint lyufti (10 mkm) — model parametrlari; to‘liq aylanishlar alohida sanagichda ko‘rsatiladi; kron shisha uchun n = 1,509 — '
              'model parametri, flint F2 uchun 1,620 (optik shisha katalogi), suv uchun 1,333 (CRC Handbook). Modeldagi o‘lchov natijalari virtual: ular '
              'haqiqiy tajriba natijasi emas — hisobotga faqat o‘zingiz o‘lchagan qiymatlarni yozing. Model Three.js (WebGL) kutubxonasi bilan ishlaydi va '
              'internetsiz ham ochiladi.',
      'hint': 'Model o‘zi plastinka qalinligini mikrometr bilan, ko‘rinma qalinligini mikroskop mikrovinti bilan o‘lchashni, nurlar yo‘lini va n = d/h '
              'natijasini xatoliklari bilan ko‘rsatadi va tushuntiradi; so‘ng boshqaruv sizga o‘tadi.',
      'card': 'Mikrometr (d, 0,01 mm) va mikroskop mikrovinti (h = R<sub>2</sub> − R<sub>1</sub>, 0,002 mm) bilan ko‘rinma qalinlik usuli: okulyardagi '
              'fokuslash, vint lyufti, nurlar yo‘li va n = d/h, ε<sub>n</sub> = √(ε<sub>d</sub>² + ε<sub>h</sub>²).',
      'steps': [({'s': 'nur', 'seed': 9308, 'mat': 'kron', 'dn': 3.02, 'ap': 15},
                 'Shisha plastinka ostidagi belgi yuqoriroqda ko‘rinadi. Pastki belgidan chiqqan nurlar shishadan havoga o‘tishda sinadi, ko‘z esa ularni '
                 'to‘g‘ri chiziq bo‘ylab orqaga davom ettiradi. Qalinligi uch butun yuzdan ikki millimetr kron shishada pastki belgi ikki butun mingdan bir '
                 'millimetr chuqurlikda ko‘rinadi — bu ko‘rinma qalinlik.'),
                ({'s': 'mikrometr', 'seed': 9308, 'pl': 'k3', 'reveal': False, 'cam': 'shkala', 'mk': 1},
                 'Avval haqiqiy qalinlik mikrometr bilan o‘lchanadi: mikrovint treshchotka bilan plastinkaga taqalguncha buraladi. Stebelda uch millimetr '
                 'chizig‘i ochilgan, undan keyingi yarim millimetr chizig‘i esa ochilmagan. Barabanning ikkinchi bo‘limi bo‘ylama chiziq ro‘parasida, bu nol '
                 'butun yuzdan ikki millimetr. Ko‘rsatish uch butun yuzdan ikki millimetr.'),
                ({'s': 'mikrometr', 'seed': 9308, 'pl': 'k3', 'reveal': False, 'cam': 'umumiy', 'mk': 5},
                 'Plastinka qalinligi joydan-joyga biroz farq qiladi, shuning uchun qalinlik besh joyda o‘lchanadi. Ko‘rsatishlar: uch butun yuzdan ikki, uch '
                 'butun yuzdan bir, uch butun yuzdan ikki, uch butun yuzdan ikki va uch butun yuzdan uch millimetr. Haqiqiy qalinlikning o‘rtacha qiymati uch '
                 'butun mingdan yigirma millimetr.'),
                ({'s': 'fokus', 'seed': 9308, 'pl': 'k3', 'dir': 'bir', 'b': 10, 'N': 5, 'reveal': False, 'cam': 'baraban', 'fk': 0},
                 'Endi mikroskop. Tubusni mikrovint siljitadi: barabanda ellik bo‘lim bor, bir bo‘lim nol butun mingdan ikki millimetrga, to‘liq aylanish esa '
                 'nol butun o‘ndan bir millimetrga teng. To‘liq aylanishlar sanagich oynasida ko‘rinadi. Bo‘limning yarmini ko‘z bilan baholab, ko‘rsatish nol '
                 'butun mingdan bir millimetrgacha yoziladi.'),
                ({'s': 'fokus', 'seed': 9308, 'pl': 'k3', 'dir': 'bir', 'b': 10, 'N': 5, 'reveal': False, 'cam': 'baraban', 'fk': 1},
                 'Avval pastki belgi plastinka orqali fokusga keltiriladi. Vint pastdan yuqoriga buraladi va okulyarda belgi eng keskin ko‘ringanda '
                 'to‘xtatiladi. Sanagichda to‘rt aylanish, barabanda olti butun o‘ndan besh bo‘lim: ko‘rsatish nol butun mingdan to‘rt yuz o‘n uch millimetr.'),
                ({'s': 'fokus', 'seed': 9308, 'pl': 'k3', 'dir': 'bir', 'b': 10, 'N': 5, 'reveal': False, 'cam': 'baraban', 'fk': 2},
                 'So‘ng tubus ko‘tarilib, ustki belgi fokusga keltiriladi: ko‘rsatish ikki butun mingdan to‘rt yuz o‘n bir millimetr. Ikki ko‘rsatish ayirmasi '
                 '— tubusning siljishi, ya’ni ko‘rinma qalinlik: bir butun mingdan to‘qqiz yuz to‘qson sakkiz millimetr. Bu qiymat haqiqiy qalinlikdan ancha '
                 'kichik.'),
                ({'s': 'nur', 'seed': 9308, 'mat': 'kron', 'dn': 3.02, 'ap': 5},
                 'Nima uchun ko‘rinma qalinlik kichik? Nur shishadan havoga chiqqanda sinadi: sinus alfa sindirish ko‘rsatkichi bilan sinus beta ko‘paytmasiga '
                 'teng. Kichik burchaklarda sinus bilan tangens deyarli teng, shuning uchun ko‘rinma qalinlik haqiqiy qalinlikning sindirish ko‘rsatkichiga '
                 'nisbatiga teng. Demak, sindirish ko‘rsatkichi haqiqiy qalinlikning ko‘rinma qalinlikka nisbati.'),
                ({'s': 'fokus', 'seed': 9308, 'pl': 'k3', 'dir': 'bir', 'b': 10, 'N': 5, 'reveal': False, 'cam': 'umumiy', 'fk': 10},
                 'O‘lchash besh marta takrorlanadi: har safar fokus buziladi va qaytadan topiladi, vint esa doim bir tomonga — pastdan yuqoriga buraladi. '
                 'Shunda vint lyufti ikkala ko‘rsatishga bir xil ta’sir qiladi va ayirmada qisqaradi. Besh ko‘rinma qalinlikning o‘rtacha qiymati ikki butun '
                 'mingdan bir millimetr.'),
                ({'s': 'fokus', 'seed': 9308, 'pl': 'k3', 'dir': 'aralash', 'b': 10, 'N': 5, 'reveal': False, 'cam': 'umumiy', 'fk': 10},
                 'Taqqoslash uchun vintni goh pastdan, goh yuqoridan burab kelamiz. Lyuft tufayli ayrim ko‘rsatishlar nol butun mingdan o‘n millimetrga '
                 'siljiydi, ko‘rinma qalinliklar tarqoqligi ortadi va absolyut xatolik nol butun mingdan o‘n olti millimetrga yetadi. Shuning uchun fokuslash '
                 'doim bir tomondan bajariladi.'),
                ({'s': 'natija', 'seed': 9308, 'pl': 'k3', 'dir': 'bir', 'b': 10, 'N': 5, 'reveal': False, 'all': True, 'card': 'dh'},
                 'Natijalar lab matnidagidek ishlanadi. Besh o‘lchash uchun Styudent koeffitsiyenti ikki butun yuzdan yetmish sakkiz. Mikrometrning asbob '
                 'xatoligi nol butun mingdan besh millimetr, haqiqiy qalinlikning absolyut xatoligi nol butun mingdan o‘n millimetr. Mikrovint uchun asbob '
                 'xatoligi nol butun mingdan ikki, ko‘rinma qalinlikning absolyut xatoligi nol butun mingdan olti millimetr.'),
                ({'s': 'natija', 'seed': 9308, 'pl': 'k3', 'dir': 'bir', 'b': 10, 'N': 5, 'reveal': False, 'all': True, 'card': 'n'},
                 'Sindirish ko‘rsatkichi haqiqiy va ko‘rinma qalinliklar o‘rtacha qiymatlarining nisbati: bir butun mingdan besh yuz to‘qqiz. Nisbiy '
                 'xatoliklar — nol butun yuzdan o‘ttiz uch va nol butun yuzdan o‘ttiz foiz — kvadratik qo‘shilib, nol butun yuzdan qirq besh foiz beradi. '
                 'Natija: bir butun mingdan besh yuz to‘qqiz plyus-minus nol butun mingdan yetti.'),
                ({'s': 'natija', 'seed': 9308, 'pl': 'k3', 'dir': 'bir', 'b': 10, 'N': 5, 'reveal': False, 'all': True, 'card': 'cmp'},
                 'Yigirma oltinchi ishda ignalar usuli bilan bir butun yuzdan ellik bir plyus-minus nol butun yuzdan uch olingan edi. Ikkala natija xatolik '
                 'chegarasida mos keladi, mikroskop usulining absolyut xatoligi esa taxminan to‘rt marta kichik: ko‘rinma qalinlik mikrovint bilan juda aniq '
                 'o‘lchanadi.'),
                ({'s': 'nur', 'seed': 9308, 'mat': 'kron', 'dn': 3.02, 'ap': 30},
                 'Ko‘rinma qalinlikni o‘lchashda asosiy xatolik manbalari ikkita. Birinchisi — tasvir keskinligi chuqurligi: belgi fokusdan bir oz yuqorida '
                 'yoki pastda ham keskin ko‘rinadi, fokus holatini esa ko‘z baholaydi. Ikkinchisi — chekka nurlar: o‘ttiz gradusli nur uchun ko‘rinma '
                 'chuqurlik bir butun mingdan sakkiz yuz o‘ttiz yetti millimetr, ya’ni paraksial qiymatdan sezilarli kichik.')],
      'simtask': ['«Mikroskop» sahnasida «Qo‘lda fokuslash» tugmalari bilan pastki va ustki belgini o‘zingiz fokuslang: okulyardagi belgi eng keskin '
                  'ko‘ringanda ko‘rsatishni yozing. Besh takrorlashdan \\(\\bar h\\) va \\(\\Delta h\\) ni toping va avtomatik fokuslash natijasi bilan '
                  'solishtiring.',
                  'Burash yo‘nalishini «Aralash yo‘nalishda» ga o‘tkazib, lyuft b = 0, 10 va 20 mkm bo‘lganda \\(\\Delta h\\) qanday o‘zgarishini kuzating. '
                  'Nima uchun vintni doim bir tomonga burash kerak?',
                  'Flint (F2) plastinkani tanlab, \\(n = \\bar d/\\bar h\\) ni xatoligi bilan hisoblang va «Modeldagi haqiqiy qiymat» bilan solishtiring. Kron '
                  'shisha natijasidan farqi xatolik chegarasidan kattami?',
                  '«Nurlar yo‘li» sahnasida chekka nur burchagini 5°, 15° va 30° qilib, \\(h(\\alpha) = d\\cos\\alpha/\\sqrt{n^2-\\sin^2\\alpha}\\) ni '
                  'paraksial \\(h_0 = d/n\\) bilan solishtiring. Qaysi burchakda farq o‘lchash xatoligidan (≈ 0,006 mm) oshadi?',
                  'Suv qatlami (n = 1,333) uchun d = 5 mm bo‘lganda ko‘rinma chuqurlikni hisoblang va «Nurlar yo‘li» sahnasida tekshiring. Usulni suyuqlikning '
                  'sindirish ko‘rsatkichini o‘lchashga qanday moslash mumkin?']},
 29: {'app': 'linza-fokus-modellari.html',
      'text': 'Model optik skam’yada uchta sahnani ko‘rsatadi. 1-sahna: yoritilgan strelka (buyum), yig‘uvchi linza va ekran; ekran surilib tiniq tasvir '
              'topiladi, d va d′ millimetrli shkaladan o‘qiladi, xiralik doirasi va fokus chuqurligi ko‘rinadi; besh masofa bo‘yicha F = dd′/(d + d′), '
              'o‘rtacha qiymat va xatoliklar hisoblanadi, 1/d′ ning 1/d ga bog‘liqligi eng kichik kvadratlar usulida quriladi (qiyalik −1, ozod had 1/F). '
              '2-sahna: Bessel usuli — buyum–ekran masofasi L = 80 sm da linzaning kattalashgan va kichraygan tasvir beruvchi ikki holati, F = (L² − l²)/(4L), '
              'L &lt; 4F da tiniq tasvir yo‘qligi. 3-sahna: sochuvchi linza yolg‘iz faqat mavhum tasvir beradi; yig‘uvchi linza bilan jips qo‘yilganda '
              'F<sub>sist</sub> o‘lchanadi, 1/F₂ = 1/F<sub>sist</sub> − 1/F₁ va optik kuchlar D = 1/F topiladi, usullar natijalari solishtiriladi.',
      'note': 'Boshqaruv: 1–3 tugmalari — sahnalar; probel — tiniq tasvirni topish (Bessel usulida — linzaning ikki tiniq holatini topib yozish); R — '
              'asboblarni boshlang‘ich holatga qaytarish; F — to‘liq ekran; sichqoncha bilan sahnani aylantirish va yaqinlashtirish mumkin, «Kamera» tugmalari '
              'ekran va shkalani yaqindan ko‘rsatadi. Soddalashtirishlar: linzalar yupqa (paraksial yaqinlashuv), jips qo‘yilgan linzalar orasidagi masofa '
              'hisobga olinmaydi, ekrandagi xiralik ko‘z sezishi uchun rasmda biroz bo‘rttirilgan; modeldagi fokus masofalari F₁ = 15,0 sm va F₂ = −25,0 sm '
              '(laboratoriya matnidagi namuna). Modeldagi o‘lchov natijalari virtual: «tiniq» joy fokus chuqurligi ichida tasodifiy tanlanadi va shkala '
              'bo‘limigacha (1 mm) yaxlitlanadi; hisobotga faqat o‘zingiz o‘lchagan qiymatlarni yozing. Model Three.js (WebGL) kutubxonasi bilan ishlaydi va '
              'internetsiz ham ochiladi.',
      'hint': 'Model o‘zi linza formulasi, grafik va Bessel usullarini hamda sochuvchi linzaning fokus masofasi kombinatsiya usulida qanday aniqlanishini '
              'ko‘rsatadi va tushuntiradi; so‘ng boshqaruv sizga o‘tadi.',
      'card': 'Optik skam’yada yig‘uvchi linzaning fokus masofasi linza formulasi (F = dd′/(d + d′)), grafik va Bessel (F = (L² − l²)/(4L)) usullarida, '
              'sochuvchi linzaniki esa kombinatsiya usulida (1/F₂ = 1/F<sub>sist</sub> − 1/F₁, D = 1/F) aniqlanadi.',
      'steps': [({'s': 'formula', 'seed': 2741, 'clear': True, 'd': 20, 'sp': 30, 'rays': False, 'real': False, 'cam': 'umumiy', 'show': 'top'},
                 'Optik skam’yaning chap chetida yorug‘lik manbai turibdi: uning strelka shaklidagi yoritilgan diafragmasi bizning buyumimiz bo‘lib, '
                 'shkalaning o‘n santimetr belgisida joylashgan. Yig‘uvchi linza o‘ttiz santimetr belgisida, demak buyum masofasi yigirma santimetr; o‘ng '
                 'tomonda oq ekran. Har bir reyterdagi qizil chiziq millimetrli shkaladan holatni o‘qishga yordam beradi.'),
                ({'s': 'formula', 'd': 20, 'focus': True, 'rays': True, 'cam': 'ekran', 'show': 'tasvir'},
                 'Ekranni surib, tasvir eng tiniq bo‘lgan joyni izlaymiz. Xiralik doirasining diametri nol butun yuzdan yigirma besh millimetrdan kichik '
                 'bo‘lsa, ko‘z farqni sezmaydi, shuning uchun plyus-minus nol butun yuzdan qirq uch santimetrlik fokus chuqurligi ichida tasvir bir xil tiniq '
                 'ko‘rinadi. Ekran sakson to‘qqiz butun o‘ndan olti belgisida: tasvir masofasi ellik to‘qqiz butun o‘ndan olti santimetr.'),
                ({'s': 'formula', 'd': 30, 'focus': True, 'cam': 'ekran', 'show': 'tasvir'},
                 'Endi linzani buyumdan o‘ttiz santimetrga suramiz. Tiniq tasvir linzadan o‘ttiz butun o‘ndan bir santimetrda hosil bo‘ldi, kattalashtirish '
                 'minus bir: tasvir teskari va kattaligi buyumnikiga teng. Bu holat buyum ikkilangan fokus masofasida turganda kuzatiladi, tasvir ham linzadan '
                 'xuddi shunday uzoqlikda bo‘ladi.'),
                ({'s': 'formula', 'series': True, 'cam': 'umumiy', 'show': 'jadval'},
                 'Xuddi shunday buyum masofasini yigirma, yigirma besh, o‘ttiz, qirq va ellik santimetr qilib, har safar tiniq tasvirgacha masofani '
                 'o‘lchaymiz. Jadvalga ellik to‘qqiz butun o‘ndan olti, o‘ttiz yetti butun o‘ndan olti, o‘ttiz butun o‘ndan bir, yigirma to‘rt va yigirma bir '
                 'butun o‘ndan to‘rt santimetr yozildi. Har bir juftlikdan fokus masofasi topiladi: ko‘paytma taqsim yig‘indi.'),
                ({'s': 'formula', 'show': 'hisob'},
                 'Besh qiymatning o‘rtachasi o‘n besh santimetr. Styudent koeffitsiyenti ikki butun yuzdan yetmish sakkiz bo‘lganda tasodifiy xatolik nol '
                 'butun yuzdan uch santimetr, masofalarni o‘lchash va tiniqlikni baholashdan keladigan asbob xatoligi esa nol butun yuzdan o‘n bir santimetr. '
                 'Natija: fokus masofasi o‘n besh butun yuzdan nol plyus-minus nol butun yuzdan o‘n bir santimetr.'),
                ({'s': 'formula', 'show': 'grafik'},
                 'Grafik usulda tasvir masofasining teskari qiymatini buyum masofasining teskari qiymatiga qarshi qo‘yamiz. Eng kichik kvadratlar usuli bilan '
                 'o‘tkazilgan to‘g‘ri chiziqning qiyaligi minus bir, ozod hadi nol butun o‘n mingdan olti yuz oltmish olti teskari santimetr. Uning teskarisi '
                 'o‘n besh santimetr fokus masofasini beradi va formula usuli bilan mos keladi.'),
                ({'s': 'bessel', 'seed': 92, 'clear': True, 'L': 80, 'pos': 1, 'rays': True, 'real': False, 'cam': 'umumiy', 'show': 'top'},
                 'Bessel usulida buyum va ekran orasidagi masofani sakson santimetr qilib mahkamlaymiz: ekran shkalaning to‘qson santimetr belgisida turadi. '
                 'Linzani buyumdan ekran tomon sursak, u o‘ttiz santimetr belgisiga kelganda birinchi tiniq tasvir paydo bo‘ladi; bu tasvir teskari va uch '
                 'marta kattalashgan.'),
                ({'s': 'bessel', 'pos': 2, 'show': 'tasvir'},
                 'Linzani ekran tomon surishda davom etamiz. Oltmish to‘qqiz butun o‘ndan to‘qqiz belgisida ikkinchi tiniq tasvir hosil bo‘ladi, endi u '
                 'kichraygan: buyum va tasvir masofalari o‘rin almashdi. Linzaning ikki holati orasidagi masofa o‘ttiz to‘qqiz butun o‘ndan to‘qqiz '
                 'santimetr.'),
                ({'s': 'bessel', 'series': True, 'show': 'hisob'},
                 'O‘lchashni uch marta takrorlaymiz: ikki holat orasidagi masofa o‘ttiz to‘qqiz butun o‘ndan to‘qqiz, qirq butun o‘ndan bir va qirq santimetr '
                 'chiqdi. Fokus masofasi sakson kvadratidan o‘rtacha masofa kvadratini ayirib, to‘rt karra saksonga bo‘lib topiladi: o‘n besh butun yuzdan nol '
                 'plyus-minus nol butun yuzdan yetti santimetr. Bu usulda linza optik markazining aniq joyini bilish shart emas.'),
                ({'s': 'bessel', 'L': 55, 'pos': 1, 'show': 'grafik'},
                 'Endi buyum va ekran orasini ellik besh santimetrga qisqartiramiz. Linzani qayerga qo‘ymaylik, tiniq tasvir hosil bo‘lmaydi: grafikda buyum '
                 'va tasvir masofalari yig‘indisi eng kamida to‘rt fokus masofasiga, ya’ni oltmish santimetrga teng. Shuning uchun Bessel usulida bu masofa '
                 'to‘rt fokus masofasidan katta qilib olinadi.'),
                ({'s': 'sochuvchi',
                  'seed': 53,
                  'clear': True,
                  'mode': 'yakka',
                  'd': 30,
                  'sp': 40,
                  'rays': True,
                  'real': False,
                  'cam': 'umumiy',
                  'show': 'tasvir'},
                 'Sochuvchi linzani yolg‘iz o‘zini skam’yaga qo‘yamiz. Undan o‘tgan nurlar tarqalib ketadi, faqat ularning davomlari linza oldida kesishadi, '
                 'ya’ni tasvir mavhum. Ekranni qayerga surmaylik, unda faqat kengaygan xira yorug‘ dog‘ ko‘rinadi, shuning uchun sochuvchi linzaning fokus '
                 'masofasini bevosita o‘lchab bo‘lmaydi.'),
                ({'s': 'sochuvchi', 'mode': 'jips', 'd': 60, 'measure': True, 'cam': 'umumiy', 'show': 'hisob'},
                 'Endi sochuvchi linzani fokus masofasi o‘n besh santimetr bo‘lgan yig‘uvchi linza bilan jips qo‘yamiz. Buyum oltmish santimetrda turganda '
                 'tiniq tasvir to‘qson to‘qqiz butun o‘ndan besh santimetrda hosil bo‘ldi, sistemaning fokus masofasi o‘ttiz yetti butun yuzdan qirq uch '
                 'santimetr. Optik kuchlar qo‘shilishidan sochuvchi linzaning fokus masofasi minus yigirma besh santimetr chiqadi.'),
                ({'s': 'sochuvchi', 'show': 'solish'},
                 'Optik kuch fokus masofasining metrlardagi teskari qiymati: yig‘uvchi linza uchun olti butun yuzdan oltmish yetti, sistema uchun ikki butun '
                 'yuzdan oltmish yetti, sochuvchi linza uchun minus to‘rt dioptriya. Uchala usul o‘n besh santimetr atrofida mos natija berdi; asosiy xatolik '
                 'manbai tasvir tiniqligini ko‘z bilan baholash, ya’ni fokus chuqurligidir.')],
      'simtask': ['1-sahnada «Yangi tajriba (boshqa namuna)» tugmasini bosing, d = 20; 25; 30; 40; 50 sm da tiniq tasvirni toping va yozib oling. '
                  "\\(F=\\dfrac{dd'}{d+d'}\\) bo‘yicha o‘rtacha qiymat, tasodifiy va absolyut xatolikni hisoblab, natijani modeldagi jadval bilan "
                  'solishtiring.',
                  'Ekranni tiniq joydan asta surib, tasvir xiralasha boshlaydigan ikki chegarani shkaladan o‘qing. Topilgan fokus chuqurligini \\(\\Delta '
                  "f=c\\,d'/D_0\\) bilan solishtiring (c = 0,25 mm, D₀ = 3,5 sm). U d′ ga qanday bog‘liq?",
                  "Grafik usul: \\(1/d'\\) ni \\(1/d\\) ga qarshi quring, eng kichik kvadratlar usulida qiyalik va ozod hadni toping; \\(F=1/b\\) ni linza "
                  'formulasi usuli natijasi bilan solishtiring.',
                  '2-sahnada L = 70, 80 va 100 sm uchun linzaning ikki tiniq holatini toping va \\(F=\\dfrac{L^2-l^2}{4L}\\) ni hisoblang. L ni qanchagacha '
                  'kamaytirganda tiniq tasvir yo‘qoladi? Javobni \\(L_\\text{min}=4F\\) bilan tushuntiring.',
                  '3-sahnada jips sistemaning fokus masofasini ikki xil d da o‘lchang va \\(\\dfrac1{F_2}=\\dfrac1{F_\\text{sist}}-\\dfrac1{F_1}\\) bo‘yicha '
                  'F₂ ni, so‘ng optik kuchlar \\(D_1\\), \\(D_2\\) va \\(D_\\text{sist}=D_1+D_2\\) ni toping.']}}

TOURS = {'gas': [({'pr': '#0', 'x': 2, 'i': '#1', 'n': 0.5, 'T1': 300},
          'Izotermik kengayish: hajm ikki marta ortdi, bosim ikki marta kamaydi. Ichki energiya o‘zgarmaydi, olingan barcha issiqlik ishga sarflanadi.'),
         ({'pr': '#1'},
          'Izobarik kengayish: bosim o‘zgarmas, temperatura ikki marta ortdi. Issiqlikning bir qismi ichki energiyani oshiradi, qolgani ish bajaradi.'),
         ({'pr': '#2'}, 'Izoxorik isitish: hajm o‘zgarmas, gaz ish bajarmaydi. Barcha issiqlik ichki energiyaga aylanadi.'),
         ({'pr': '#3'},
          'Adiabatik kengayish: issiqlik almashinuvi yo‘q. Gaz ichki energiyasi hisobiga ish bajaradi va soviydi; egri chiziq izotermaga qaraganda tikroq.')],
 'maxwell': [({'T': 300, 'gas': '#2'},
              'Uch yuz kelvindagi azot molekulalarining tezliklar bo‘yicha taqsimoti. Eng ehtimolli tezlik taxminan to‘rt yuz yigirma metr sekund.'),
             ({'T': 1200},
              'Temperaturani to‘rt marta oshirdik: taqsimot o‘ngga siljidi va kengaydi, tezliklar ikki marta ortdi. Egri chiziq ostidagi yuza o‘zgarmaydi.'),
             ({'T': 300, 'gas': '#0'},
              'Vodorod molekulasi azotdan o‘n to‘rt marta yengil, shuning uchun bir xil temperaturada uning tezliklari qariyb uch butun o‘ndan yetti marta '
              'katta.')],
 'calorimeter': [({'m1': 200, 't1': 20, 'mat': '#0', 'm2': 100, 't2': 100, 'Ck': 40},
                  'Yigirma gradusli suvga yuz gradusgacha qizdirilgan yuz gramm alyuminiy tushirildi. Jism bergan issiqlik suv va kalorimetr olgan issiqlikka '
                  'teng.'),
                 ({'mat': '#3'}, 'Qo‘rg‘oshinning solishtirma issiqlik sig‘imi ancha kichik, shuning uchun suv deyarli isimaydi.'),
                 ({'mat': '#4', 'm2': 200, 't2': 60},
                  'Ikki xil temperaturadagi suvni aralashtiramiz: muvozanat temperaturasi massalar bo‘yicha o‘rtacha qiymatga yaqin, kalorimetr uni biroz '
                  'pasaytiradi.')],
 'capillary': [({'liq': '#0', 'r': 0.5},
                'Suv shishani ho‘llaydi, shuning uchun kapillyarda yuqoriga ko‘tariladi. Yarim millimetrli naychada ko‘tarilish taxminan uch santimetr.'),
               ({'r': 0.1}, 'Radiusni besh marta kamaytirsak, ko‘tarilish balandligi besh marta ortadi: balandlik radiusga teskari proporsional.'),
               ({'liq': '#3', 'r': 0.5}, 'Simob shishani ho‘llamaydi: menisk qavariq va simob naychada pastga tushadi.')],
 'snell': [({'n1': 1, 'n2': 1.5, 'th': 40}, 'Yorug‘lik havodan shishaga o‘tmoqda: sinish burchagi tushish burchagidan kichik, nur normalga yaqinlashadi.'),
           ({'n1': 1.5, 'n2': 1, 'th': 30}, 'Endi yorug‘lik shishadan havoga chiqmoqda: nur normaldan uzoqlashadi.'),
           ({'th': 45}, 'Tushish burchagi kritik burchakdan katta bo‘ldi — to‘la ichki qaytish. Optik tola shu hodisaga asoslangan.')],
 'lens': [({'f': 15, 'd': 40, 'hb': 3}, 'Yig‘uvchi linza, buyum ikki fokus masofasidan uzoqda. Tasvir haqiqiy, teskari va kichiklashgan.'),
          ({'d': 22}, 'Buyumni fokus va ikki fokus oralig‘iga keltirdik: tasvir kattalashdi va uzoqlashdi. Proyektor shu tamoyilda ishlaydi.'),
          ({'d': 8}, 'Buyum fokus ichida: tasvir mavhum, to‘g‘ri va kattalashgan. Lupa shunday ishlaydi.'),
          ({'f': -15, 'd': 30}, 'Sochuvchi linza har doim mavhum, to‘g‘ri va kichiklashgan tasvir beradi.')],
 'spring': [({'F': 100, 'L0': 1.5, 'd': 0.5, 'mat': '#0'},
             'Po‘lat simga yuz nyuton kuch qo‘yildi. Grafikda uzayish kuchga to‘g‘ri proporsional — bu Guk qonuni.'),
            ({'d': 1}, 'Sim diametrini ikki marta oshirsak, kesim yuzasi to‘rt marta ortadi va uzayish to‘rt marta kamayadi.'),
            ({'d': 0.5, 'mat': '#2'},
             'Alyuminiyning Yung moduli po‘latnikidan qariyb uch marta kichik, shuning uchun bir xil kuchda u uch marta ko‘p uzayadi.')],
 'beam': [({'F': 10, 'l': 0.6, 'b': 15, 'hh': 3, 'mat': '#0'},
           'Ikki tayanchga qo‘yilgan po‘lat sterjen o‘rtasiga o‘n nyuton yuk osildi. Egilish strelasi millimetrning bir necha o‘ndan bir qismiga teng.'),
          ({'hh': 6}, 'Qalinlikni ikki marta oshiramiz. Egilish sakkiz marta kamaydi, chunki inersiya momenti qalinlik kubiga proporsional.'),
          ({'hh': 3, 'l': 1}, 'Tayanchlar orasini oshirsak, egilish masofaning kubiga proporsional ravishda keskin ortadi.'),
          ({'l': 0.6, 'mat': '#3'},
           'Alyuminiy sterjen po‘latnikiga qaraganda qariyb uch marta ko‘p egiladi. Laboratoriyada aynan shu bog‘lanishdan Yung moduli topiladi.')]}
