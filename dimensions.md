# Butterfly Clip — Component Dimensions

Reference dimensions for the `butterfly_clip` assembly (`LiPo — N10 — PCB`).

## 1. Overall Assembly & PCB
| Item | Dimensions (`L × W × H`) | Notes |
| :--- | :--- | :--- |
| **Flat assembly footprint** | `92 × 27 mm` | `LiPo — N10 — PCB` layout (`README.md`) |
| **PCB (`butterfly_clip`)** | `37 × 27 × 1.6 mm` | 2-layer FR-4 (`butterfly_clip.kicad_pcb`) |

## 2. External Hardware & Modules
| Component | Dimensions | Notes |
| :--- | :--- | :--- |
| **MCU (`U1`, XIAO ESP32-C3)** | `21 × 17.5 mm` | Standard Seeed XIAO form factor |
| **Motor (N10 12GA Gear Motor)** | `12 mm` gearbox width | 12GA micro metal gear motor |
| **Battery (existing `902040`)** | `40 × 20 × 9.0 mm` | `900 mAh`, `3.7 V` 1S LiPo |
| **Battery (alt `kuriosity` 600 mAh)** | `37 × 25 × 7.0 mm` | Matches PCB footprint, `PH2.0` plug |
| **Magnets (wing mounts)** | `Ø 6 × 2 mm` | Disc magnets (purchased) |
| **French Barrette (hair clip)** | `77 × 9 mm` (arched) | `0.5–1.5 cm` arch; `M3` screw holes `1 mm` from ends |

## 3. Cables & Connectors
| Item | Pitch / Size | Length / Gauge | Notes |
| :--- | :--- | :--- | :--- |
| **Motor cable (`J2`, JST-SH)** | `1.0 mm` pitch, 2-pin (`~4 mm` plug width) | `100 mm`, `28 AWG` (`0.9 mm` OD) | Single-head female plug, `7×0.11 mm` stranded |
| **Battery cable (`J1`, JST-PH)** | `2.0 mm` pitch, 2-pin (`~6 mm` plug width) | `300 mm` (trim to fit) | Female plug; left/square = `+`, right/round = `-` |

## 4. On-Board PCB Components (`bom.csv`)
| Designator | Part | Package / Footprint | Dimensions |
| :--- | :--- | :--- | :--- |
| **`U2`** | `DRV8837DSGR` | `WSON-8-1EP` | `2.0 × 2.0 mm`, `0.5 mm` pitch (`EP 0.9 × 1.6 mm`) |
| **`J1`** | `S2B-PH-K-S(LF)(SN)` | `JST-PH` 2P R/A THT | `2.0 mm` pitch, horizontal side-entry |
| **`J2`** | `SM02B-SRSS-TB(LF)(SN)` | `JST-SH` 2P R/A SMD | `1.0 mm` pitch, horizontal side-entry |
| **`SW1`** | `MSK12C02` | SMD SPDT slide switch | 7-pin side-actuated (`1.4 mm` body height) |
| **`F1`** | `SMD1206P100TF` | `1206` (`3216 Metric`) | `3.2 × 1.6 × 0.8 mm` |
| **`C3`** | `CL21A476MQYNNNE` (`47 µF`) | `0805` (`2012 Metric`) | `2.0 × 1.25 mm` |
| **`C1, C2, C4`** | `CC0603KRX7R9BB104` (`100 nF`) | `0603` (`1608 Metric`) | `1.6 × 0.8 mm` |
| **`R1, R2, R3`** | `0603WAF1002T5E` (`10 kΩ`) | `0603` (`1608 Metric`) | `1.6 × 0.8 mm` |
