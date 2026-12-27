# Portivo A2 · Engineering review

**Unbuilt and untested.** Codex assisted with design, layout, documentation and checks. The original 85-file archive had 109 placed parts. A2 has [119 matched placements](Checks/Parity.txt). J1 is bare copper and W1 is hand soldered.

![A2 board](PCB/Hub.png)

## Changes and open decisions

- U1 uses 0.68 × 0.25 mm lands in place of 0.875 mm, 7.96 mm inner spacing and a 7.30 mm exposed pad. Check analog and PLL filters, CORE18 pins 15/38, FB2 between 62 and 48, bias resistors, reset and TEST. XI uses a 25 ppm oscillator with XO open.
- J1 has four main lands and a separate CC connection. C33 is 1 µF. Measure C32 ESR and inrush. D1–16 protect USB, CC and VBUS. D17–22 cover SD signals, D23–26 the PHY side, D27 detect and D28 CARD3. J6 shield and pin 8 use isolated CHASSIS copper. Verify EMC, isolation and ESD.
- J6 pins 1/3 carry TX, 4/6 RX and 2/5 centre taps. Pin 7 is unused. C22 changed from 100 nF to 22 nF. R10 is now a 250 mW 1206 since 104 mA through 10 Ω would dissipate 108 mW. Measure actual current. R11 was removed.
- U2 pins 2/3/4/5/6/7 map to J5 pins 8/7/5/2/1/9 with clock through R18. Pin 8 supplies card pin 4. C36 moved closer and C45, D27 and D28 were added. Confirm separate decoupling of pins 9 and 13, active-low GPIO 11, R21–25 and CP/SW with a verified HCY04 application circuit. Do not bridge the rails on assumption. R28 isolates detect when removed. WP is unused.
- U11 needs a validated x8 EEPROM image and unique MAC at 0x01–06. Factory CFG1 0x9B assumes self-power. Changing to 0x1B alone cannot represent the load. Review signature 0xA5, CFG2 0x18, NRD 0x22, fields 0x2D and 0x2F in 2 mA units, internal functions, suspend and host allocation. No programming image is supplied. See [power model](Power-and-assembly.md).

## Layout and mechanical checks

KiCad CLI 10.99 exported the 10.0 project. [ERC](Checks/ERC.txt) and [refilled DRC](Checks/DRC-refill.txt) reported zero errors, warnings or open pads under configured rules. See each report for ignored checks. Passive pin types may conceal errors.

The 1.6 mm ENIG FR4 stack uses 35/17.5/17.5/35 µm copper with In1 ground and In2 power. Dielectrics are 0.115/1.265/0.115 mm at assumed εr 4.2. [Pair lengths](Checks/Pairs.csv) sum front copper segments without vias. USB targets 0.17/0.17 mm width/gap and MDI 0.15/0.20 mm. Local spacing varies. Ground projection gaps occur around through holes. AN19.20 separation, power width and copper weight guidance is not met everywhere. Verify 90/100 Ω, returns, coupling, solder mask, drills and stencil with the fabricator.

![Case](Case/Enclosure.png)

[Nominal geometry](Checks/STEP-STL.txt) showed no tested collisions. The lip was lowered by 0.95 mm. J4 power and ground pads moved inward 0.015 mm. Check connector drawings against real samples, especially shell stakes, card travel and latch access. J5 and J6 models are simplified. Cable collar dimensions, pull resistance and signal integrity remain unverified.

## Reference documents

- [ww1.microchip.com · 00002306A.pdf](https://ww1.microchip.com/downloads/en/DeviceDoc/00002306A.pdf)
- [abracon.com · ASE-25.000MHZ-L-R-T](https://abracon.com/parametric/oscillators/ASE-25.000MHZ-L-R-T)
- [www.ti.com · tps25947.pdf](https://www.ti.com/lit/ds/symlink/tps25947.pdf)
- [www.ti.com · tusb320lai.pdf](https://www.ti.com/lit/ds/symlink/tusb320lai.pdf)
- [www.ti.com · tps25821.pdf](https://www.ti.com/lit/ds/symlink/tps25821.pdf)
- [www.microchip.com · 9514_sch.pdf](https://www.microchip.com/content/dam/mchp/documents/OTH/ProductDocuments/BoardDesignFiles/9514_sch.pdf)
- [www.rxelectronics.sg · 7499010001A.pdf](https://www.rxelectronics.sg/datasheet/7a/7499010001A.pdf)
- [yageogroup.com · RC1206FR-0710RL](https://yageogroup.com/component-documentation/download/specsheet/RC1206FR-0710RL)
- [www.ti.com · TPD1E05U06](https://www.ti.com/product/TPD1E05U06)
- [xonstorage.blob.core.windows.net · genesys_gl823khcy04_apr22_xonlink.pdf](https://xonstorage.blob.core.windows.net/pdf/genesys_gl823khcy04_apr22_xonlink.pdf)
- [www.mouser.com · DM1_catalog-939166.pdf](https://www.mouser.com/datasheet/2/185/DM1_catalog-939166.pdf)
- [file.geniatech.com · GTW361_HW_UserGuide_EN.pdf](https://file.geniatech.com/download/Gateway/GTW361_HW_UserGuide_EN.pdf)
- [ww1.microchip.com · en562751.pdf](https://ww1.microchip.com/downloads/en/AppNotes/en562751.pdf)
- [www.molex.com · 676432911_sd.pdf?inline=](https://www.molex.com/content/dam/molex/molex-dot-com/products/automated/en-us/salesdrawingpdf/676/67643/676432911_sd.pdf?inline=)
- [www.usb.org · USB_Upstream_Facing_Port_Powered_Hub_White_Paper_Rev%200.8.pdf](https://www.usb.org/sites/default/files/USB_Upstream_Facing_Port_Powered_Hub_White_Paper_Rev%200.8.pdf)
