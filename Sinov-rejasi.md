# Portivo A2 · fizik prototipni tekshirish rejasi

Sinovlar hali bajarilmagan. Avval [yig‘ishdan oldingi tekshiruvlar](Quvvat-va-yigish.md) bo‘yicha U2 ulanishi, U11 konfiguratsiyasi, PCB qatlamlari va quvvat rejimini tasdiqlang. Har bir sinovda plata reviziyasi, EEPROM nusxasi, kabel, manba, o‘lchov asbobi va muhit haroratini qayd eting.

## 1. Quvvatsiz ko‘rik va mexanika

- Padlarni 1:1 shablonda haqiqiy qismlarga solishtiring. Tayyor platada QFN va DFN yo‘nalishi, diodlar, elektrolitlar, J1 simlari va J4 oyoqchalari va J6 pinlarini tekshiring. Imkon bo‘lsa, ko‘rinmaydigan payvandlarni rentgen bilan ko‘ring.
- Multimetr bilan quvvat liniyalarining GND ga qarshiligini tekshiring. Kondensatorlar zaryadlanishini kuting. D+/D−, CC1/CC2 va qo‘shni kontaktlar orasida kutilmagan tutashuv bo‘lmasin. Ikkala USB-C da A6–B6 hamda A7–B7 uzluksizligini tekshiring.
- Korpusni zo‘rlamasdan yig‘ing. Keng g‘ilofli kabellarni ulang, RJ45 qulfini bosing, SD kartani kiriting va qayta oling. Plata egilmasin. Elektr sinovlari uchun qopqoqni oling.

## 2. Manba, CC va himoya

1. Kompyuterni uzib qo‘ying. Tok cheklovi va o‘lchovga ega 5,00 V USB-C manba emulyatori, osiloskop va elektron yukdan foydalaning. VBUS ga parallel ikkinchi manba ulamang. Avval yuk va SD kartasiz ishlang.
2. W1 vilkasini har ikki holatda ulang. Default va 1,5 A e’lonlarida AUX33 ≈ 3,3 V, U6 o‘chiq va asosiy shina quvvatsiz qolishini tekshiring. Qisqa yoqilish impulsi bo‘lmasin. 3 A e’lonida U6 ishga tushishi, tok cho‘qqisi, U7 chiqishi, U1 RESET_N va taktni kuzating. Tok cheklagich ishga tushsa, sababini topmaguncha limitni oshirmang.
3. J4 da Rd ulanmaguncha VBUS o‘chiq tursin. P4 yoqilganda sink emulyatorini ikki holatda ulang. Uzilganda VBUS pasayish vaqti va CC holati almashishini o‘lchang. W1 uzilganda tashqi portlardan qaytib quvvat kelmasin. 3 A e’loni pasayganda U6 o‘chsin.
4. Har bir portga alohida 100 mA dan kichik yuk bering. Ruxsat doirasida yukni bosqichma-bosqich oshiring. J1, U6 chiqishi, U2 pin 10 va faol portlarda minimum kuchlanish hamda umumiy tokni yozing. Faol 5 V nuqtalar uchun ehtiyotkor loyiha mezoni **4,75–5,25 V**. Chegaradan chiqsa yoki port qayta ulansa yukni kamaytiring, shu holatni muvaffaqiyatsiz deb belgilang. 3,3 V va SD quvvatini tegishli hujjat bilan solishtiring.
5. Faqat himoyalangan stendda haqiqiy USB qurilmalarisiz U6, U8, U9 va U10 uchun nazoratli qisqa yuk impulslarini bering. Sim bilan qisqa tutashtirmang. OC/FAULT, uzilish toki, boshqa portlarga ta’sir va tiklanishni yozing. Jihoz chegarasidan oshmang. Umumiy kalit avval uzsa, alohida kanalni tasdiqlanmagan deb belgilang.

## 3. Ma’lumot va birgalikdagi ish

- Elektr sinovlari o‘tgach 5 V / 3 A e’lon qiladigan ma’lumotli hostda USB daraxti va deskriptorlarni tekshiring. Linuxda `lsusb -t` hamda `lsusb -v` bilan hub, ichki Ethernet va SD reader, quvvat turi va talabini yozing. High-Speed qurilmada 480M kutiladi. MAC noyob va qayta ulashda o‘zgarmas bo‘lsin.
- W1 va J4 ning 0°/0°, 0°/180°, 180°/0°, 180°/180° holatlarini alohida tekshiring. Har safar J4 orqali fayl uzating va nazorat yig‘indisini solishtiring. A1 va A2 ni navbat bilan past tezlikdagi va High-Speed qurilma bilan tekshiring.
- Muhim ma’lumotsiz SD kartaga sinov faylini yozing, yozishni yakunlab xavfsiz ajrating. Kartani qayta joylashtiring va o‘qilgan fayl SHA-256 qiymatini asli bilan solishtiring. Karta detektorini tekshiring. WP kaliti sxemaga ulanmagan.
- PoE siz boshqariladigan kommutatorda 10 va 100 Mbit/s rejimlarini alohida tekshiring. Ikkala uchdagi tezlik va dupleks mos bo‘lsin. `iperf3` bilan har yo‘nalishda 60 soniya uzating. Tezlik, paket xatolari va uzilishlarni yozing.
- Aniqlangan xavfsiz yuk doirasida qopqoqni yopib 30 daqiqa Ethernet, SD va USB ni birga ishlating. U1, U6, U7, ulagichlar va korpus haroratlarini, kuchlanish pasayishini va tokni yozing. Harorat barqarorlashmasa yoki material va komponent chegarasiga yaqinlashsa, o‘chiring. Uyqu, uyg‘onish va qayta ulashni 10 marta tekshiring. Suspend tokini host talabiga solishtiring.
- Zavod kuponida 90 Ω USB va 100 Ω MDI differensial impedansni TDR bilan tekshiring. USB HS signal sifati, Ethernet va ESD/EMC mosligini tegishli laboratoriyada alohida tekshirtiring.

## Natijalar uchun bo‘sh jadval

| Sinov va holat | Manba, kabel, yuk | I cho‘qqi / barqaror | V min / maks | Harorat | Natija va o‘lchov fayli |
|---|---|---|---|---|---|
| Mexanika va ko‘rik | | | | | |
| CC va ishga tushish | | | | | |
| Himoya va tiklanish | | | | | |
| W1 × J4, A1, A2 | | | | | |
| SD, LAN | | | | | |
| Birgalikdagi yuk va uyqu | | | | | |

## Biriktirilgan USB-C kabeli

W1 kabelini alohida USB testerda tekshiring. Quvvatsiz yig‘mada yengil tortib, tutqich yukni olishini va J1 simlari tortilmasligini kuzating. Keyin nazoratli manbada tashqi vilkani ikkala yo‘nalishda sinang. Yuk ostida manba va J1 orasidagi kuchlanish farqini yozing. Kabel qizisa yoki aloqa uzilsa sinovni to‘xtating.
