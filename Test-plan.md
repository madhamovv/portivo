# Portivo A2 · Prototype test plan

No tests have been performed. Resolve the [engineering review](Engineering-review.md) before fabrication. Record revision, EEPROM image, instruments, source, cable, ambient temperature and measurements.

1. Compare a 1:1 print to the parts. Inspect polarity, QFN and DFN joints, W1 continuity and stray strands. Check resistance to ground and between rails after capacitors settle. Verify cable retention, plug clearance, Ethernet latch and SD travel without power.
2. Use a current-limited 5 V Type-C test source with controlled CC advertisement before connecting a computer. Disconnect for unexpected current, heat, sag or unstable rails. Check AUX33 near 3.3 V and U6 off at default and 1.5 A. At 3 A monitor inrush, FLT, RESET_N, U6, 3.3 V and 25 MHz. Repeat both plug orientations.
3. Verify J4 stays off without a sink, then check attachment, discharge, CC changes and loss of host power. Check reverse leakage to W1 with isolated instruments. Start below 100 mA on one output. Log source, J1, U6, U2 pin 10 and port voltages. Stop outside 4.75–5.25 V on active 5 V rails. Check current limits with controlled electronic loads, never a direct short.
4. With a suitable 3 A data host, inspect USB topology, High-Speed negotiation, descriptors, MAC, suspend and resume. Test all four W1/J4 orientation combinations. Check both A ports using low-speed and High-Speed devices. Compare file hashes.
5. Use an expendable SD card. Write, eject safely, reinsert and verify hashes. Check card detect. Use a non-PoE switch for 10 and 100 Mbit/s links. Measure bidirectional throughput, errors and reconnects.
6. Within measured limits run USB, SD and Ethernet together for 30 minutes with the lid closed. Log regulator and controller temperatures, minima, resets and errors. Verify impedance by TDR on coupons, USB eye quality, ESD and EMC before release.

| Test | Setup | Expected | Measured | Result |
|---|---|---|---|---|
|Power and faults|||||
|USB and orientations|||||
|SD and Ethernet|||||
|Thermal and mechanical|||||
