# Portivo A2 · Power and assembly

**Engineering draft. No hardware tests or release approval.** Resolve the SD circuit, host descriptors and voltage losses before fabrication.

The LAN9514 integrates Ethernet on port 1. Ports 2 and 3 drive J2 and J3 through U8 with separate enables, fault signals and 150 µF each. Port 4 feeds J4 through U9. Port 5 feeds U2 through U10. All share the 480 Mbit/s upstream link. J6 uses integrated magnetics, 49.9 Ω terminations and centre taps through R10 to V33A. No PoE, PD or laptop charging.

W1 terminates at [J1 solder lands](Case/Printing.txt). U3 uses internal Rd with PORT and EN_N low, ADDR open and R12 at 887 kΩ. CC1 reaches the plug and CC2 ends at D4. U4 supplies AUX33. Both U3 outputs must go low for U5 to enable U6 on a 3 A advertisement. Check attach and detach transients. J4 joins A6/B6 and A7/B7 separately, uses independent CC pins and leaves SBU open. U9 advertises default current with CHG low and REF at 100 kΩ.

## Load model

LAN9514 and magnetics draw an estimated 330 mA at 100BASE-TX or 347 mA at 10BASE-T. Add 50 mA for GL823K, 200 mA for the card and 53 mA for remaining circuits. The 650 mA allowance already exceeds a conventional 500 mA budget. Three 100 mA loads bring it to 950 mA. Three 500 mA loads would require 2.15 A or 10.75 W. **No simultaneous port rating is guaranteed.**

U6 uses R16 of 1330 Ω. The nominal limit is 3334 / 1330 ≈ 2.51 A, roughly 2.23–2.79 A with tolerances. The lower estimate leaves 1.58 A before voltage and thermal limits. AUX33 and the input divider precede U6. ITIMER floats, C43 is 1.8 nF and R26/R27 set nominal OVLO to 5.64 V, above U2’s 5.25 V ceiling. Use a controlled 5 V supply. Watch FLT at R20. Investigate faults before cycling power.

U8 supports 0.5 A per channel with a 0.7–1.3 A short circuit limit. U9 trips around 1.6–1.84 A and U10 around 475–565 mA with R17 at 49.9 kΩ. These thresholds do not allocate host power. Verify the shared CTL2–5 enable and open-drain fault signals, pull-ups and recovery.

Assumed resistances in ohms are 0.10 for W1, 0.06 shared, 0.16 per A branch, 0.13 for C and 0.15 for the reader at 250 mA. With equal external current I, the rail is 5 − 0.16 × (0.65 + 3I) volts.

| A per port | Total A | USB-A V | USB-C V | Reader V |
|---:|---:|---:|---:|---:|
|0|0.65|4.896|4.896|4.859|
|0.10|0.95|4.832|4.835|4.811|
|0.25|1.40|4.736|4.744|4.739|
|0.50|2.15|4.576|4.591|4.619|

The reader reaches 4.75 V near 226 mA per port, about 3.22 W shared with no margin. A 4.75 V source fails this model even unloaded externally. Measure W1 and all rails. U7 at 370 mA dissipates about 0.63 W at 5 V or 0.72 W at 5.25 V. U1 typically dissipates 0.95 W at 100BASE-TX. Consider separately protected external 5 V power with reverse isolation and revised descriptors if required.

## Assembly

Complete the [review](Engineering-review.md) first. Verify stencil, via filling under U1 and small DFNs, paste apertures, polarity and placement rotation. Program U11 separately. Reflow low SMD parts first, then connectors within supplier limits. C30–32 positive and D1–28 signal use pad 1. Placement origin is lower left. Inspect joints, hand solder W1 and follow the [bench plan](Test-plan.md) before closing the case.

The BOM covers 38 models and 119 parts. Historical PCB Parts estimates total USD 34.8288 for 106 parts. Confirm stock, tiers and currency. PCB, assembly, [hardware](Case/Hardware.csv), cable and shipping are extra. See the [KiCad library licence](Hub/LICENSE-KiCad.md) for adapted footprints and models.

## Reference documents

- [ww1.microchip.com · 00002306A.pdf](https://ww1.microchip.com/downloads/en/DeviceDoc/00002306A.pdf)
- [www.ti.com · tusb320lai.pdf](https://www.ti.com/lit/ds/symlink/tusb320lai.pdf)
- [file.elecfans.com · pYYBAGLi2tyAVSCOAAevoz4zAZw333.pdf](https://file.elecfans.com/web2/M00/58/3D/pYYBAGLi2tyAVSCOAAevoz4zAZw333.pdf)
- [www.ti.com · tps25947.pdf](https://www.ti.com/lit/ds/symlink/tps25947.pdf)
- [ww1.microchip.com · 9514_sch.pdf](https://ww1.microchip.com/downloads/aemDocuments/documents/OTH/ProductDocuments/BoardDesignFiles/9514_sch.pdf)
- [ww1.microchip.com · 21795d.pdf](https://ww1.microchip.com/downloads/en/devicedoc/21795d.pdf)
- [ww1.microchip.com · en562751.pdf](https://ww1.microchip.com/downloads/en/AppNotes/en562751.pdf)
- [jlcpcb.com · Capab](https://jlcpcb.com/capabilities/Capab)
- [gct.co · usb4105.pdf](https://gct.co/files/drawings/usb4105.pdf)
- [www.molex.com · 676432911_sd.pdf?inline=](https://www.molex.com/content/dam/molex/molex-dot-com/products/automated/en-us/salesdrawingpdf/676/67643/676432911_sd.pdf?inline=)
- [www.hirose.com · CL0609-0004-8-82](https://www.hirose.com/product/p/CL0609-0004-8-82)
- [www.rxelectronics.sg · 7499010001A.pdf](https://www.rxelectronics.sg/datasheet/7a/7499010001A.pdf)
- [gitlab.com · kicad-footprints](https://gitlab.com/kicad/libraries/kicad-footprints)
- [gitlab.com · kicad-packages3D](https://gitlab.com/kicad/libraries/kicad-packages3D)
