# Portivo · A2 muhandislik namunasi

**Ishlab chiqarishga ruxsat berilmagan.** Fayllar fizik prototip oldidan ko‘rib chiqish uchun. Gerberlar mavjudligi buyurtma uchun tayyorlikni anglatmaydi. Uchta ochiq masala — SD o‘quvchi ilova sxemasi, USB quvvat deskriptorlari va VBUS yo‘qotishlari.

## Portlar va quvvat

[Microchip LAN9514, DS00002306A](https://ww1.microchip.com/downloads/en/DeviceDoc/00002306A.pdf) 1-bet va 2-7-jadvalga ko‘ra U1 to‘rtta tashqi USB 2.0 PHY va ichki Ethernet funksiyasiga ega. 1-port ichki Ethernet uchun. USB 2.0 High-Speed ulanishining 480 Mbit/s nazariy tezligini barcha funksiyalar bo‘lishadi.

| Korpus | Ulagich va U1 | Elektr yechimi |
|---|---|---|
| PC | J1, DM0/DP0 | USB-C UFP. U3 TUSB320LAI ichki Rd, PORT va EN_N past, ADDR ochiq. R12 887 kΩ VBUS_DET uchun. |
| A1, A2 | J2 P2, J3 P3 | U8 TPS2052B, alohida EN va OC, 150 µF chiqish kondensatorlari |
| C | J4 P4 | U9 TPS25821, DFP. CHG past, standart USB toki. CC orqali sink aniqlangach VBUS yoqiladi. C32 kirishda 150 µF, C34 chiqishda 4,7 µF. |
| SD | U2 P5, J5 | GL823K-HCY04, U10 TPS2553 orqali 5 V, karta U2 PMOS pinidan |
| LAN | J6 | 10/100 BASE-T, ichki transformator, R6–R9 49,9 Ω, markaziy chiqishlar R10 orqali V33A ga. PoE yo‘q. |

J4 da A6/B6 bir xil D+, A7/B7 bir xil D−. CC1 va CC2 mustaqil. Ikkala yo‘nalish uchun USB 2.0 simlari mavjud. U3 va U9 ichki CC tugatishlariga tashqi Rd/Rp qo‘shilmaydi. SBU ochiq. USB PD, VCONN, video, LED va noutbukni quvvatlash ko‘zda tutilmagan. J1 sim maydonchalari uchun [W1 ulanishi](Case/Bosma.txt) bo‘yicha ishlang. Vilkaning yagona CC simi J1.5 orqali U3 CC1 ga boradi. U3 CC2 faqat D4 ga ulangan.

U4 kirishdan 3,3 V AUX33 hosil qiladi. [TUSB320LAI, 3-jadval](https://www.ti.com/lit/ds/symlink/tusb320lai.pdf) bo‘yicha faqat OUT1 va OUT2 past bo‘lganda U5 NOR kaliti U6 ni yoqadi. 3 A imkoniyati CC orqali bildirilishi kerak. Default va 1,5 A manbada asosiy plata o‘chiq qolishi loyihalangan. Ulanish, e’lon o‘zgarishi va uzilish paytidagi qisqa impulslarni tekshirish kerak. Bu sxemada VBUS pastlashiga alohida 4,75 V uzgich yo‘q.

## Hisob

Quyidagi jadvaldagi toklar 5 V kirish tomoni uchun. U7 chiziqli stabilizator bo‘lgani sababli uning yuk toki kirish tokiga deyarli teng.

| Yuk | Tok | Asos |
|---|---:|---|
| LAN9514, 100BASE-TX, USB HS | 288 + 42 = 330 mA | U1 jadval 4-4, odatiy mikrosxema va magnitika |
| LAN9514, 10BASE-T, USB HS | 243 + 104 = 347 mA | Oldingi qatorga muqobil, birga qo‘shilmaydi |
| GL823K faol | 50 mA | [Genesys Logic 5.3](https://file.elecfans.com/web2/M00/58/3D/pYYBAGLi2tyAVSCOAAevoz4zAZw333.pdf), odatiy qiymat. Karta tokini alohida zaxiraladik |
| SD karta | 200 mA gacha | PMOS chiqishining ko‘rsatilgan toki. Kartaning yozish cho‘qqisini o‘lchang |
| X1, EEPROM, CC, LDO va boshqalar | 53 mA | Hisob zaxirasi, kafolatlangan maksimum emas |
| Ichki jami | **650 mA** | 347 + 50 + 200 + 53 |

Oddiy 500 mA USB 2.0 byudjetiga nisbatan ichki hisobning o‘zi 150 mA ortiq. Uch portga 100 mA dan taxmin qilinsa, jami 950 mA. Uch portga 500 mA dan yuklangan ssenariyda jami 2,15 A yoki 10,75 W. Bu faqat hisob ssenariysi. **Bir vaqtning o‘zida 3 × 500 mA va’da qilinmaydi.**

[U6 TPS259470LRPWR](https://www.ti.com/lit/ds/symlink/tps25947.pdf) 7.3.5 bo‘yicha R16 = 1330 Ω bilan 3334 / 1330 ≈ 2,51 A. ±10% va rezistor ±1% bilan taxminan 2,23–2,79 A. 650 mA ichki yukdan keyin quyi chegara bo‘yicha taxminan 1,58 A qoladi. Bu statik baho, kafolatlangan port toki emas. AUX33 va kirish bo‘luvchisi U6 dan oldin. ITIMER ochiq, C43 1,8 nF ishga tushishni sekinlatadi. R26/R27 orqali OVLO nominal 1,2 × (1+100/27) = 5,64 V. Bu U2 uchun 5,25 V chegarani ta’minlamaydi. Faqat nazoratli 5 V bilan boshlang. R20 da FLT ni kuzating. Termik uzilishdan keyin sababni topib, quvvatni uzib qayta bering.

- U8 har kanal uchun 0,5 A uzluksiz, qisqa tutashuvda 0,7–1,3 A. U9 standart USB rejimida ham qisqa tutashuv chegarasi 1,6–1,84 A. U10 R17 = 49,9 kΩ bilan 475–565 mA. Bular uzluksiz foydalanish ruxsatidan alohida himoya chegaralari.
- U1 CTL2…5 liniyalari har bir kalitning faol-yuqori EN va ochiq drenajli OC/FAULT pinlarini birlashtiradi. [Microchip sxemasi](https://ww1.microchip.com/downloads/aemDocuments/documents/OTH/ProductDocuments/BoardDesignFiles/9514_sch.pdf), 2-varaq va datasheet §2.2.1 asos qilib olindi. U1 ichki pull-up bilan yuqori daraja va OC dan chiqish tajribada tekshirilsin.
- D1…D16 USB signal, CC va VBUS, D17…D22 SD ma’lumot, D23…D26 PHY tomondagi MDI, D27 DET va D28 CARD3 uchun. J6 ekrani va pin 8 alohida CHASSIS misiga ulangan. Plastik korpusda tashqi yer yo‘q. ESD va EMC o‘lchanmagan.

### Nega 3 A ham yetarli kafolat bermaydi

PCBKit ngspice DC misolida 5,00 V manba, kabel 0,10 Ω, umumiy yo‘l 0,06 Ω, A tarmog‘i 0,16 Ω, C tarmog‘i 0,13 Ω va SD kaliti bilan yo‘li 0,15 Ω deb olindi. Bu o‘lchangan qarshiliklar emas. Umumiy rels V = 5 − 0,16 × (0,65 + 3I). A portda yana 0,16I, C da 0,13I, U2 da 0,15 × 0,25 V ayiriladi.

| Har bir tashqi port, A | Jami, A | A1 va A2, V | C, V | U2, V |
|---:|---:|---:|---:|---:|
| 0 | 0,65 | 4,896 | 4,896 | 4,859 |
| 0,10 | 0,95 | 4,832 | 4,835 | 4,811 |
| 0,25 | 1,40 | 4,736 | 4,744 | 4,739 |
| 0,50 | 2,15 | 4,576 | 4,591 | 4,619 |

4,75 V mezoni bilan teng yuklarning eng kichik matematik chegarasi U2 dan chiqadi. I ≤ (5 − 0,104 − 0,0375 − 4,75) / 0,48 ≈ 0,226 A har portga, jami 0,678 A yoki 4,75 V da taxminan 3,22 W. Zaxirasiz hisob. Manba 4,75 V bo‘lsa, yo‘qotishlar tufayli hatto tashqi yuksiz U2 talabi bajarilmaydi. Barcha manbalarda kafolatlanadigan musbat tashqi quvvat yo‘q.

Birinchi sinov uchun bitta 100 mA dan kichik yukdan boshlang. J1, U2.10 va faol portlarda kuchlanishni o‘lchang. U7 yukini 0,37 A deb olganda 5,0 V dan 3,3 V ga tushirishda taxminan 0,63 W issiqlik chiqadi. 5,25 V da 0,72 W. U1 o‘zi ham 100BASE-TX rejimida odatda 0,95 W tarqatadi. Korpus yopiq holda termik sinov zarur.

Kengroq moslik uchun sodda keyingi reviziya — 5 V / 3 A tashqi manbali self-powered hub. Tashqi manbani himoyalangan alohida kirishdan bering, host VBUS bilan parallel ulamang. Host VBUS faqat aniqlash zanjiriga borishi, quvvat manbalari orasida teskari tok bloklanishi, U1.11 esa ishlab chiqaruvchi self-powered sxemasiga o‘tishi kerak. Deskriptorlarni ham moslang. A1 da bunday kirish yo‘q.

## Yig‘ishdan oldingi tekshiruvlar

1. **U2.** Genesys Logic r1.04, 3.1-jadval va 6.1-rasmda SSOP16, 0,635 mm, D+/D−, karta pinlari va PMOS tekshirildi. Hujjatda HCY04 uchun to‘liq ilova sxemasi yo‘q. 9 va 13-pinlar alohida kondensatorli, bir-biriga ulanmagan. 11-pin GPIO faol-past karta detektori deb qabul qilindi. Shu ikki qarorni, R21–R25 pull-up qiymatlarini va J5 CP/SW tartibini ishlab chiqaruvchining tasdiqlangan sxemasi bilan tekshirmasdan buyurtma bermang. J5 WP ishlatilmaydi. Kartaning yozuvdan himoya kalitiga tayanmang.
2. **U11.** LAN9514 zavod qiymati CFG1 = 0x9B self-powered. Bo‘sh EEPROM bilan doimiy konfiguratsiya to‘g‘ri bo‘lmaydi. [93LC66A](https://ww1.microchip.com/downloads/en/devicedoc/21795d.pdf) x8 uchun alohida dasturlagichda DS00002306A §3 bo‘yicha tekshirilgan tasvir yozilishi kerak. Klassik USB uchun CFG1 0x1B bu yukda yaroqsiz. Tekshiriladigan boshqa maydonlar, CFG2 0x18, NRD 0x22 (ichki Ethernet va P5), 0x00 manzilidagi belgi 0xA5. 0x01…06 ga noyob MAC kerak. 0x2D va 0x2F 2 mA birlikda, ichki funksiyalar deskriptorlari va haqiqiy yuk bilan solishtiriladi. Klassik USB 2.0 500 mA rejimi yuqoridagi yukni ifodalay olmaydi. CC e’loni buni avtomatik tuzatmaydi. Hostning quvvat ajratishi va suspend rejimi ochiq masala. Tayyor yoziladigan EEPROM binari berilmadi.
3. **PCB.** 1,6 mm FR4, ENIG. F.Cu 35 µm, In1 GND 17,5 µm, In2 quvvat 17,5 µm, B.Cu 35 µm. Dielektriklar 0,115 / 1,265 / 0,115 mm, taxminiy εr 4,2. USB uchun 0,17/0,17 mm, MDI uchun 0,15/0,20 mm chiziq/oraliq mo‘ljali. Barcha juftlar F.Cu da via ishlatmasdan yotqizilgan. Checks/Pairs.csv dagi sonlar mis segmentlari yig‘indisi, Type-C da ikkala kontakt ham kiradi. Burilishlar, terminatsiyalar va MDI uzunlik tenglashgan joylarda oraliq o‘zgaradi. [AN19.20](https://ww1.microchip.com/downloads/en/AppNotes/en562751.pdf) tavsiya etgan 7,62 mm ajratish hamma joyda ta’minlanmagan. 90/100 Ω, qaytish yo‘li, juftlararo ta’sir va zavodning real qatlamlari maydon hisoblagichida tasdiqlanmagan. [JLCPCB imkoniyatlari](https://jlcpcb.com/capabilities/Capab) umumiy yo‘nalish beradi. Bu loyiha uchun alohida zavod DFM tekshiruvi olinmagan.
4. **Korpus va ulagichlar.** J4 [GCT](https://gct.co/files/drawings/usb4105.pdf), J2/J3 [Molex](https://www.molex.com/content/dam/molex/molex-dot-com/products/automated/en-us/salesdrawingpdf/676/67643/676432911_sd.pdf?inline=), J5 [Hirose](https://www.hirose.com/product/p/CL0609-0004-8-82), J6 [Würth chizmasi](https://www.rxelectronics.sg/datasheet/7a/7499010001A.pdf). J4 quvvat va GND maydonchalari NPTH dan bo‘shliq uchun 0,015 mm ichkariga surilgan. Molex teshik va chet masofalari, barcha passiv padlar va pastaning hajmi ishlab chiqaruvchining har bir toleransi bilan to‘liq solishtirilmagan. 1:1 shablon tekshiruvi kerak. J2–J4 3D shakllari KiCad kutubxonasidan. J5, J6 va elektron qismlar soddalashtirilgan. STEP tekshiruvi kabel g‘ilofi, RJ45 qulfi, SD itarish masofasi, vint va bosma deformatsiyasini qamramaydi.

## Qisqa yig‘ish tartibi

- Hub/Hub.kicad_pro ni KiCad 10 da oching. Mahalliy Hub.pretty, Fab.kicad_sym va Models yonida qolsin. 10.99.0 CLI ning 10.0 formatiga eksporti ishlatildi. Qayta o‘qish, ERC, DRC, zonalarni qayta to‘ldirish va sxema mosligi shu CLI da tekshirildi. Barqaror desktop versiyada ochish alohida sinalmadi.
- Kamida U1, U3, U6, U7, U9 va J4 uchun trafaret, reflow va mikroskop tavsiya etiladi. U1 markazida GND ga 36 via bor. Via ichiga qalay oqib ketmasligi uchun zavod bilan to‘ldirib qoplash, pasta bo‘linishi va termik kontaktni tasdiqlang. Kichik DFN ostidagi vialarni ham tekshiring.
- Avval past SMD qismlar, QFN va boshqaruvchilar, keyin ulagichlar va balandroq qismlar. Har bir elementning reflow chekloviga amal qiling. U11 ni oldindan dasturlang. Qutbli C30…32 ning musbat tomoni pad 1. D1…D28 pin 1 signal, pin 2 GND. Hub-pos.csv koordinatalari chap pastki burchakdan. Joylashtirish mashinasida aylanish va pin 1 ni tekshiring.
- Quvvatsiz ko‘rikdan keyin Sinov-rejasi.md bo‘yicha ochiq platani tekshiring. Oxirida Case/Bosma.txt bo‘yicha korpusni yoping.

**BOM** — 38 model, 119 dona. PCB Parts qidiruvida 106 dona uchun qisman 34,8288 USD. Narx pog‘onasi, mavjudlik va valyutani sotuvchida tasdiqlang. Plata, yig‘ish, mexanika va yetkazish kiritilmagan. Sotuv havolalari katalog qidiruvi uchun.

## Kutubxona manbalari

KiCad kutubxonasi mualliflarining [footprintlari](https://gitlab.com/kicad/libraries/kicad-footprints) va [3D modellari](https://gitlab.com/kicad/libraries/kicad-packages3D) ishlatildi. Mahalliy nusxalarda maydonlar, chizma qatlamlari va model yo‘llari moslandi. USB-C padlari yuqorida tasvirlanganidek siljitildi. Ushbu kutubxona materiallari va moslangan nusxalari uchun CC BY-SA 4.0 hamda KiCad istisnosi [litsenziya faylida](Hub/LICENSE-KiCad.md) berilgan.

## Biriktirilgan USB-C kabeli

PC uchun [W1 va vintlar](Case/Hardware.csv) PCB BOM narxiga kirmaydi. [Kabelni yig‘ish](Case/Bosma.txt) uchun 15 sm 3 A USB-C erkak, ochiq uchli, CC simli data kabeli tanlanadi. U3 hali ham manbaning 3 A e’lonini talab qiladi. Kabel qarshiligini o‘lchab hisobni yangilang.
