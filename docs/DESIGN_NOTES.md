# Banana-split design notes

![preview](preview.png)

## How to see it
Copy all of `banana_split.yaml` into <https://ergogen.xyz>, then click **Generate**.
The site already includes the `ceoloide/...` parts this file uses. Download
`pcbs/banana_split.kicad_pcb` from there and open it in KiCad 8 for wiring (routing).

## Wiring (the "matrix")
Each half has 5 column wires and 4 row wires, so it needs 9 nice!nano pins.

| Wire | Keys | nice!nano pin (front side) |
|------|------|---------------------------|
| C0 | pinky column | P21 |
| C1 | ring column | P20 |
| C2 | middle column + thumb 1 | P19 |
| C3 | index column + thumb 2 | P18 |
| C4 | far column + thumb 3 | P15 |
| R0 | bottom row | P2 |
| R1 | home row | P3 |
| R2 | top row | P4 |
| R3 | thumb row | P5 |

The PCB is **reversible**: you use the same board for both halves and flip one over.
On the flipped half the same holes read as the mirror pins
(P21↔P2, P20↔P3, P19↔P4, P18↔P5, P15↔P6). The firmware (ZMK) step will set this up.

## Check before ordering
- **Power switch:** the footprint is for the Alps SSSS811101 / MK-12C02 type. The
  Yushakobo MSK-12D19 you picked may have different pads. Either match its footprint
  or buy the SSSS811101 type.
- **Reset button:** the footprint is for a PTS636-style 2-pin through-hole button.
  Check that the Yushakobo 3x6x4.3 button's pins fit.
- **Spacer holes:** there are 3 M2 holes. The pinky side has no free room, so ask
  if you want the outline widened a few mm for a 4th.
