# Portivo · A2 elektronika tekshiruvi

**Fizik namuna yo‘q. Buyurtma uchun tasdiqlanmagan.** Sxema, PCB, korpus, hisob va tahlil AI yordamida tayyorlandi. Bu tekshiruv ishlab chiqaruvchi ekspertizasi o‘rnini bosa olmaydi.

![Plata](PCB/Hub.png)

## Taqqoslash

Dastlabki ZIP ichida 85 fayl bor edi. CRC butun, sxema va PCB mavjud. BOMdagi 109 komponent bilan boshlang‘ich sxema, PCB va joylashtirish jadvali mos. Eski arxivda ism yoki QR yo‘q. Eski ERC va DRCda xato bo‘lmasa ham quyidagi muhandislik masalalari aniqlandi.

| Tekshiruv | A2 gacha qilingan ish va chegarasi |
|---|---|
| Portlar | [LAN9514 §1 va jadval 2-7](https://ww1.microchip.com/downloads/en/DeviceDoc/00002306A.pdf) bo‘yicha Ethernet P1 ichki. To‘rtta tashqi PHY P2 va P3 USB-A, P4 USB-C, P5 GL823K uchun yetadi. 480 Mbit/s umumiy USB hamda 10/100 Ethernet loyiha maqsadi. |
| Hub | U1 eski 0,875 mm pad uzunligi 5-2-rasmdagi 0,69 mm dan katta edi. A1 da 0,68 × 0,25 mm, ichki masofa 7,96 mm, EP 7,30 mm. Analog va PLL filtrlari, 15/38 umumiy CORE18, 62 dan FB2 orqali 48, 12 kΩ va 12,4 kΩ bias, RESET va TEST pinlari §2 bilan solishtirildi. XI uchun [25 ppm oscillator](https://abracon.com/parametric/oscillators/ASE-25.000MHZ-L-R-T) tanlandi, XO ochiq. C18 100 nF, C44 analog zaxira. |
| Kirish | Oldingi TPS2559 da doimiy teskari tok bloklanishi tasdiqlanmadi. [TPS259470L](https://www.ti.com/lit/ds/symlink/tps25947.pdf) va RPW0010A maydonchalari, R16, R26–27, C43 qo‘shildi yoki o‘zgartirildi. Kirish va chiqish mis yuzalari kengaytirildi. AUX va signal yo‘llarini ham qamragan teskari tok, qisqa impuls va issiqlik o‘lchovi zarur. |
| USB | J4 A6=B6 va A7=B7, CC alohida. [U3 jadval 3](https://www.ti.com/lit/ds/symlink/tusb320lai.pdf) va U5 NOR faqat 3 A e’lonida yoqadi. [U9 §7.3](https://www.ti.com/lit/ds/symlink/tps25821.pdf) CHG past, REF 100 kΩ, sink aniqlanganda chiqish. C33 1 µF ga oshirildi. C32 elektrolit bo‘lgani sabab ESR va ulanish impulsini o‘lchang. A/C tarmoqlariga mis poligonlar qo‘shildi. |
| Ethernet | [Microchip reference 2-varaq](https://www.microchip.com/content/dam/mchp/documents/OTH/ProductDocuments/BoardDesignFiles/9514_sch.pdf) va [J6](https://www.rxelectronics.sg/datasheet/7a/7499010001A.pdf) bo‘yicha 1/3 TX, 4/6 RX, 2/5 CT, 7 NC, 8 ekran. 49,9 Ω × 4. CT C22 100 nF dan 22 nF ga. Agar 104 mA to‘liq R10 orqali o‘tsa, 108 mW eski 63 mW dan ortadi. Shu ehtimol uchun [250 mW 1206](https://yageogroup.com/component-documentation/download/specsheet/RC1206FR-0710RL) tanlandi. CT haqiqiy toki noma’lum. R11 olib tashlandi, ekran misi to‘rt qatlamda ajratildi, PHY tomoniga [D23–26](https://www.ti.com/product/TPD1E05U06) qo‘shildi. Havo oralig‘i, izolyatsiya, EMC va TVS sig‘imi laboratoriyada tekshirilsin. |
| SD | [GL823K jadval 3.1](https://xonstorage.blob.core.windows.net/pdf/genesys_gl823khcy04_apr22_xonlink.pdf) bo‘yicha U2 2/3/4/5/6/7 → J5 8/7/5/2/1/9, CLK R18 orqali. Pin 8 → karta 4. C36 yaqinlashtirildi, C45, D27 va D28 qo‘shildi. [Hirose 3-bet](https://www.mouser.com/datasheet/2/185/DM1_catalog-939166.pdf) detektorini R28 ni yechib ajratish mumkin. [Geniatech §4.6](https://file.geniatech.com/download/Gateway/GTW361_HW_UserGuide_EN.pdf) boshqa sxemada VDD va VDDA ni birlashtirgan. HCY04 uchun bu ulanish, GPIO detektori va karta quvvatini Genesys bilan tasdiqlang. A1 da ikki chiqish alohida, ularni taxmin bilan tutashtirmang. |

## Tekshiruv chegarasi

KiCad CLI 10.99 orqali 10.0 formatiga eksportdan keyin [ERC](Checks/ERC.txt) va [DRC](Checks/DRC-refill.txt) qayta bajarildi. 0 xato, 0 ogohlantirish, 0 ochiq pad. Hisobot oxiridagi o‘chirilgan tekshiruvlarga courtyard yo‘qligi, via markazi, tuning va filtrlar ham kiradi. Passiv pinlar va qo‘lda tuzilgan belgilar noto‘g‘ri pin vazifasini yashirishi mumkin.

[119 pozitsiya solishtiruvi](Checks/Parity.txt) MPN, footprint, XY va model mavjudligini qamradi. [Juftlar](Checks/Pairs.csv) F.Cu, via yo‘q. In1 yer misining markaz chizig‘i ostidagi uzilishlari J2/J3 va J6 teshiklari atrofida ham hisoblangan. Bu to‘liq elektromagnit tahlil emas. [AN19.20](https://ww1.microchip.com/downloads/en/AppNotes/en562751.pdf) §4–7 dagi 7,62 mm ajratish, 50 mil quvvat kengligi va 1,5 oz mis hamma joyda bajarilmagan. MDI burilishlaridagi juft oralig‘i, plane cheti, termik via va RPW pasta aperturalarini zavod bilan tekshiring.

![Qora korpus](Case/Korpus.png)

USB-C oynalarining pastki cheti 0,95 mm tushirildi, ichki burchaklar 0,75 mm radiusga keltirildi. [STEP va STL](Checks/STEP-STL.txt) nominal holatda kesishuv ko‘rsatmadi. Mexanik tolerans va kabel g‘iloflari sinov bosmasini talab qiladi. [Molex chizmasi](https://www.molex.com/content/dam/molex/molex-dot-com/products/automated/en-us/salesdrawingpdf/676/67643/676432911_sd.pdf?inline=) bo‘yicha 0,95/2,30 mm teshiklar va 13,14 mm ekran oralig‘i mos.

**Ishlab chiqarishdan oldin** U2 ilova sxemasini, U11 MAC va quvvat deskriptorlarini, real DC yo‘qotishlarni va USB mosligini hal qiling. [USB-IF tavsiyasi 2-1](https://www.usb.org/sites/default/files/USB_Upstream_Facing_Port_Powered_Hub_White_Paper_Rev%200.8.pdf) Type-C 3 A holati uchun alohida deskriptorlar ko‘rsatadi. LAN9514 da ularni amalga oshirish imkoniyati tasdiqlanmadi. [Quvvat va yig‘ish](Quvvat-va-yigish.md) hamda [sinov rejasi](Sinov-rejasi.md) bo‘yicha ish tuting.

## Biriktirilgan USB-C kabeli

J1 rozetkasi o‘rnida [to‘rtta asosiy sim va CC](Case/Bosma.txt) uchun bevosita payvandlash maydonchalari bor. J1 alohida sotib olinmaydi va joylashtirish ro‘yxatiga kirmaydi. [W1](Case/Hardware.csv) alohida yig‘iladi. D4 U3 CC2 da qoldi, tashqi simi yo‘q. PCB yo‘llari teng uzunlikda, ochiq simlar, kabel va payvand nuqtalarining signalga ta’siri o‘lchanmagan. Tutqich bo‘rtig‘i taxminiy. Mexanik yuk, ekran, CC rejimi va kuchlanish yo‘qotishini real namunada tekshiring.
