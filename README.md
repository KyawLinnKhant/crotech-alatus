# crotech-alatus

Motorized butterfly clip controller & mechanical assembly using:
- **MCU:** Seeed Studio XIAO ESP32-C3
- **Motor Driver:** TI DRV8837 (bidirectional H-bridge, 1A PTC polyfuse, 10k pull-downs, EMI/decoupling caps)
- **Actuator:** 12GA N10 DC Gear Motor
- **Power:** 1S LiPo (JST-PH 2-pin side-entry, rechargeable via XIAO USB-C)

## Contents
- `kicad/` — KiCad 10 schematic, `27 × 37 mm` PCB layout, and Seeed XIAO symbol/footprint libraries
- `butterfly_clip_flat.sc` — SolidCraft 3D assembly (`LiPo — N10 — PCB`, `92 × 27 mm` footprint)
- `butterfly_clip_pcb.step`, `DC Gear Motor N10 12GA.step`, `xiao-ble-tht.step` — 3D CAD models
- `bambu_x1c_print_plate.step` / `.stl` — Combined Bambu Lab X1 Carbon (`256 × 256 mm`) print plate for the 5 housing/cover/pulley parts

## Bill of Materials (BOM)

### 1. Fasteners & Hardware
| Qty | Item | Size / Spec | Where Used |
| :--- | :--- | :--- | :--- |
| **2×** | **M2 countersunk screws** | **M2 × 6 mm** *(or M2 × 8 mm)* | `+X` corners of top lid (`1.70 mm` pilot holes in bottom case) |
| **2×** | **M1.6 countersunk screws** | **M1.6 × 3 mm** *(or M1.6 × 4 mm)* | N20 motor gearbox mount on `-X` wall (`1.5 mm` wall + `0.3 mm` pad) |
| **1×** | **M3 screw** | **M3 × 10 mm** *(or M3 × 12 mm)* | Bearing-side pulley post (inserted from inside housing `+X` → `-X`) |
| **1×** | **M3 washer** | **Ø 3.0 ID × ≤ 4.4 mm OD × 0.5 mm** | Between `MR63ZZ` inner race and M3 nut (clears `4.90 mm` shoulder) |
| **1×** | **M3 hex nut** | **DIN 934 (`5.5 mm` AF × `2.4 mm`)** | Inside `Pulley_Bearing_Side` (`Ø 6.80 mm` cavity) |
| **1×** | **`MR63ZZ` ball bearing** | **3 × 6 × 2.5 mm** | Press-fit into `+X` base of `Pulley_Bearing_Side` |
| **1 drop** | **Blue threadlocker** | Loctite 242 / 243 | On the M3 nut threads against flapping vibration |
| **2×** | **M3 countersunk screws** *(optional)* | **M3 × 5 mm** *(or M3 × 6 mm)* | Arch ends on `Housing_Slim_Btm` (`2.60 mm` pilot, `5.5 mm` deep) if screwing the barrette |
| **1×** | **Hair barrette clip** | **72.5 × 9.0 mm** curved spine | Snaps into the 3× C-clip saddles on `Housing_Slim_Btm` |

### 2. Electronics & Drive
- **1× N20 micro metal gearmotor** (`12 × 10 mm` gearbox, `Ø 3.00 × 2.50 mm` D-shaft)
- **1× Custom PCB** (`27 × 37 × 1.6 mm`, with MCU, `SW1` slide switch, USB-C)
- **1× `100 mAh` 1S LiPo battery** (`23 × 12 × 5 mm`)
- **Fishing line** (for the capstan pulleys)

### 3. 3D-Printed Parts (`PLA` or `PETG` — `bambu_x1c_print_plate.step` / `.stl`)
- **1×** `Housing_Slim_Btm` (`housing_slim_btm.step` / `.stl`)
- **1×** `Housing_Slim_Top_With_Cover_Btm` (`housing_slim_top_with_cover_btm.step` / `.stl`)
- **1×** `Round_Cover_Top_Insert` (`cover_top_insert.step` / `.stl`)
- **1×** `Pulley_Shaft_Side` (`pulley_shaft.step` / `.stl`)
- **1×** `Pulley_Bearing_Side` (`pulley_bearing_side.step` / `.stl`)

## Key Measurements & Clearances
- **Housing Outer Envelope (`Housing_Slim_Btm` + `Top`)**: `30.6 × 74.0 × 12.7 mm` (without arch/cover); with round cover: `37.8 × 74.0 × 15.2 mm`
- **Print Plate Footprint (`bambu_x1c_print_plate.step`)**: `121.3 × 103.2 × 21.6 mm` (fits Bambu Lab X1 Carbon `256 × 256 mm` bed)
- **Shaft & Bearing Center-to-Center**: `28.80 mm` (`Y = 32.70 mm` motor shaft, `Y = 61.50 mm` bearing post, `Z = 6.50 mm`)
- **N20 Motor Mount (`-X` wall)**: `Ø 5.00 mm` shaft-base hole + `2× M1.6` countersunk holes (`9.00 mm` spacing, `Y = 28.20 / 37.20 mm`, `Z = 6.50 mm`) + `0.30 mm` flush inner mounting pad
- **Bearing Stackup (`Pulley_Bearing_Side`)**: `Ø 6.00 mm` `MR63ZZ` pocket (`2.50 mm` deep), `Ø 4.90 mm` (`0.50 mm`) retaining shoulder, `Ø 6.80 mm` nut clearance cavity, `Ø 4.00 mm` (`0.30 mm`) lid standoff collar, `Ø 3.20 mm` M3 clearance bore
- **D-Shaft Bore (`Pulley_Shaft_Side`)**: `Ø 3.10 mm` (`R = 1.55 mm`) with `2.60 mm` D-flat (`7.40 mm` depth)
- **Round Cover**: `R_in = 7.60 mm`, `R_out = 9.00 mm` (`1.40 mm` wall), split at `Z = 6.50 mm`
- **Barrette Arch**: `72.5 × 9.0 mm` curved spine (`R = 79.06 mm`), `3×` C-clip saddles (`24.0 mm` pitch) + `2× M3` arch end holes (`±31.5 mm`)
