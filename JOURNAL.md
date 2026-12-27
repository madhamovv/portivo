# Portivo · Design journal

Portivo is a USB-C hub with two USB-A ports, a USB-C data port, a full-size SD slot and Ethernet. The design is intended to run from the host’s USB port. It does not charge the laptop.

These entries reconstruct the design work from the A0 archive and the [A1 design files](https://github.com/madhamovv/portivo/commit/8867803c9b5ea14406602006fab5e7933fc6d577). Codex assisted with the electronics, routing, enclosure, checks and writing. All images are renders or calculated data. No hardware has been built or tested.

## December 26, 2026 · Where does the SD reader plug in?

Three external USB sockets, a card reader and Ethernet look like five jobs for a four-port hub. The key detail in the [LAN9514 datasheet](https://ww1.microchip.com/downloads/en/DeviceDoc/00002306A.pdf) is where the Ethernet controller connects. It uses internal port 1, leaving four USB connections available on the chip.

That made the layout possible with one hub chip. Ports 2 and 3 go to the two USB-A sockets along the front edge. Port 4 goes to the USB-C socket beside them. Port 5 stays on the board and connects to the GL823K reader next to the SD slot.

![Top view of the Portivo board, with Ethernet and the host socket on the left, three USB outputs along the bottom and the SD slot on the right](Journal/board-a1.png)

*The later A1 render shows the port arrangement. U1 is the hub, and U2 sits just to the left of the SD slot.*

The two USB-C sockets have different jobs. Both connect the duplicate USB 2.0 data contacts so a flipped plug reaches the same data pair. The host socket detects available current, while the downstream socket waits for an attached device before switching on power. The [bench plan](Test-plan.md) covers all four combinations of plug orientation.

## December 26–27, 2026 · The SD reader sets the power limit

The first budget looked encouraging on a 3 A host. Allowing 650 mA for the board and card, then adding 500 mA for each external port, gives 2.15 A. That calculation missed what happens to the voltage between the computer and the reader.

![Calculated reader voltage falls from 4.859 V at zero external load to 4.619 V at 500 mA per port, crossing the 4.75 V minimum at about 226 mA per port](Journal/reader-voltage.svg)

*Calculated from the [DC model and resistance assumptions](Power-and-assembly.md). Each point uses the same current on all three external ports.*

At 250 mA per port, the model puts the reader at about **4.74 V**, already below its 4.75 V minimum. Cable resistance alone can change that result. The crossing near 226 mA is specific to this model and leaves no operating margin.

A1 adds wider copper on the port supplies and replaces the input switch with a TPS259470L for reverse-current blocking and controlled startup. Neither change regulates the voltage back up to 5 V. The design only enables the main rail when the host advertises 3 A over USB-C. Before connecting a computer, the next electrical test is to measure the host input, switch output and reader pin 10 together on a current-limited bench supply.

## December 27, 2026 · Making room for the cable

The first enclosure check looked at the connector shells. A USB-C plug also has a moulded grip, and the bottom lip of the case can stop that grip before the plug seats. The revised [CAD source](Case/Enclosure.py) lowers the lip at both USB-C openings from 5.55 to 4.60 mm. That gives the plug another 0.95 mm without changing the outside shape.

![Black Portivo enclosure with angled ventilation slots, recessed port labels and three front USB openings](Journal/original-case.png)

*The two halves are designed for black PETG. The lid keeps just the vents and port labels.*

Both exported meshes were watertight. The [STEP check](Checks/STEP-STL.txt) found no overlap with the board at its nominal position. The SD and Ethernet models are simplified, so a test print still needs to check card ejection, the Ethernet latch and bulky cable grips.

The final [ERC](Checks/ERC.txt) and [DRC](Checks/DRC-refill.txt) reported zero errors or warnings under the configured rules. The [engineering review](Engineering-review.md) records the outstanding decisions, especially the reader’s supply and card-detect wiring, EEPROM descriptors and power limits. These need to be resolved before fabrication.

## December 27, 2026 · A cable that stays with the hub

The computer end now has a USB-C plug on a short lead. A two-screw cap traps the plastic shoulder of a complete USB-C cable. Removing the cap lets the cable be replaced without soldering. The board still uses J1, so its USB data and CC connections stay unchanged.

![Portivo enclosure render with the captive lead and USB-C host plug on the left](Journal/socket-cable.png)

The first fit check caught an overlap with the lid. A print check then flagged a 0.35 mm gap at the base. Widening it to 0.85 mm cleared the warning. The [three meshes](Checks/STEP-STL.txt) are closed, but the cable dimensions are assumptions. The next step is to measure a real plug and test whether the shoulder takes the pull before J1 moves.

## December 27, 2026 · Soldering the lead directly to A2

The host receptacle took up space inside the cable clamp. A2 replaces it with four solder lands for ground, D−, D+ and 5 V. A separate CC land connects the plug to the current detector. A four-wire lead would leave that detector without a signal.

![J1 solder pads beside the input protection and U3](Journal/wire-pads.png)

Both data traces measure 38.603 mm from pad centre to controller pad centre in the layout. The stripped wires still need a signal integrity check. The shorter clamp now relies on a moulded collar on the lead. Its fit and pull strength remain untested.

![Enclosure with the shorter collar clamp](Case/Enclosure.png)

![AI concept render of the assembled hub](Journal/product-concept.png)

*AI visualization based on the enclosure CAD. No prototype has been built. Use the CAD files for dimensions.*
