# crotech-wingedclip

Motorized butterfly clip controller & mechanical assembly using:
- **MCU:** Seeed Studio XIAO ESP32-C3
- **Motor Driver:** TI DRV8837 (bidirectional H-bridge, 1A PTC polyfuse, 10k pull-downs, EMI/decoupling caps)
- **Actuator:** 12GA N10 DC Gear Motor
- **Power:** 1S LiPo (JST-PH 2-pin side-entry, rechargeable via XIAO USB-C)

## Contents
- `kicad/` — KiCad 10 schematic, `27 × 37 mm` PCB layout, and Seeed XIAO symbol/footprint libraries
- `butterfly_clip_flat.sc` — SolidCraft 3D assembly (`LiPo — N10 — PCB`, `92 × 27 mm` footprint)
- `butterfly_clip_pcb.step`, `DC Gear Motor N10 12GA.step`, `xiao-ble-tht.step` — 3D CAD models
