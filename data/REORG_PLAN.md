# Nieuwe indeling elektronica — werkblad

Plan van 2026-12-01, uit `data/reorg_plan.json` gemaakt met `tools/plan_doc.py`. 206 onderdelen, 111 dozen, nummers 1–130 (5 containers van 30; 131–150 is vrij). De 400-serie blijft ongemoeid.

Regels: één categorie per rij van 10, of twee verwante; soortgelijke onderdelen bij elkaar; max 3 onderdelen per doos; een losse hoop krijgt een eigen doos. Een oud doosnummer is niet hetzelfde als het nieuwe doosnummer.

## Overzicht per rij

| Container | Dozen | Categorie |
|---|---|---|
| 1 | 1–10 | MCU / boards (1–3) + Sensors (4–10) |
| 1 | 11–20 | Sensors (11–20) |
| 1 | 21–30 | ADC / interface (21–24) + Drivers / switching (25–30) |
| 2 | 31–40 | Power (31–40) |
| 2 | 41–50 | Motors (41–50) |
| 2 | 51–60 | LED / display (51–55) + Comms / RF / optical (56–60) |
| 3 | 61–70 | Switches / controls (61–70) |
| 3 | 71–80 | Connectors / cable (71–80) |
| 3 | 81–90 | Connectors / cable (81–90) |
| 4 | 91–100 | Mechanical (91–100) |
| 4 | 101–110 | Mechanical (101–102) + Fasteners (103–110) |
| 4 | 111–120 | Fasteners (111–120) |
| 5 | 121–130 | Raw material (121–127) + Tools (128–130) |

## Overzicht per categorie

| Categorie | Nummers | Gevulde dozen | Vrije nummers |
|---|---|---|---|
| MCU / boards | 1–3 | 1 | 2–3 |
| Sensors | 4–20 | 14 | 18–20 |
| ADC / interface | 21–24 | 3 | 24 |
| Drivers / switching | 25–30 | 6 | geen |
| Power | 31–40 | 10 | geen |
| Motors | 41–50 | 9 | 50 |
| LED / display | 51–55 | 5 | geen |
| Comms / RF / optical | 56–60 | 4 | 60 |
| Switches / controls | 61–70 | 8 | 69–70 |
| Connectors / cable | 71–90 | 16 | 83–86 |
| Mechanical | 91–102 | 10 | 101–102 |
| Fasteners | 103–120 | 16 | 119–120 |
| Raw material | 121–127 | 6 | 127 |
| Tools | 128–130 | 3 | geen |

## Wat komt er in welke nieuwe doos

### Container 1 (dozen 1–30)

| Nieuwe doos | Etiket | Categorie | Onderdeel | Aantal | Oude doos |
|---|---|---|---|---|---|
| 1 | ESP boards | MCU / boards | ESP32-C3 OLED module | 4 | 14 |
| | | | XIAO ESP32-C6 microcontroller board | 1 | 14 |
| | | | ESP8266MOD | 1 | 14 |
| 4 | Vibration | Sensors | Coil-type vibration sensors (spring vibration switch modules) | hoop | 71 |
| 5 | Gas | Sensors | MQ gas sensors (MQ-7/MQ-3/MQ-135) | 3 | 6 |
| 6 | Voltage | Sensors | Two-wire voltage sensor modules + 7-seg display | hoop | 8 |
| 7 | Heart rate | Sensors | Heart-rate/BO sensor module | hoop | 7 |
| 8 | Force | Sensors | Bar load cell (0.5 kg) | 1 | 114 |
| | | | Bar load cell (100 g) | 1 | 114 |
| | | | Pressure-sensitive strip | 1 | 12 |
| 9 | Light | Sensors | IR receiver module | 1 | 43 |
| | | | Laser sensor receiver module | 1 | 84 |
| | | | VEML7700 | 1 | 11 |
| 10 | Current, reed | Sensors | Magnetic switch | 1 | 43 |
| | | | INA219 current/voltage sensor | 3 | 5 |
| | | | Reed sensor | 1 | 43 |
| 11 | Sound, touch | Sensors | audio-wave sensor | 1 | 11 |
| | | | Capacitive touch sensor module | 1 | 11 |
| 12 | Air, UV | Sensors | Electronic candle light module | 1 | 110 |
| | | | ENS160 + AHT2x air-quality sensor module | 1 | 11 |
| | | | GUVA-S12SD UV sensor module | 2 | 7 |
| 13 | Gyro, hall | Sensors | gyro+accelerometer (unknown) | 1 | 11 |
| | | | Hall sensor module | 1 | 39 |
| | | | Hall sensor module (HW-477) | 5 | 39 |
| 14 | Motion | Sensors | Vibration switch module | 1 | 39 |
| | | | MPU6050 | 1 | 11 |
| | | | tilt sensor | 1 | 11 |
| 15 | Distance | Sensors | HC-SR04 | 1 | 11 |
| | | | RD-03D | 1 | 12 |
| | | | TOF200C-VL53L0X | 2 | 11 |
| 16 | GPS, compare | Sensors | LM393 comparator module (AO/DO, trimpot) | 1 | 11 |
| | | | u-blox NEO-6M GPS module + patch antenna | 1 | 7 |
| 17 | Climate, press. | Sensors | MPS20N0040D pressure sensor module | 3 | 116 |
| | | | BME280 Environmental Sensor | 3 | 100 |
| 21 | Load-cell amp | ADC / interface | USB-C USB-to-TTL serial adapter module | 1 | 10 |
| | | | HX711 load-cell amplifier module | 1 | 12 |
| 22 | ADC | ADC / interface | ADS1115 16-bit I2C ADC module (bi-sided, purple breakout) | 1 | 12 |
| | | | ADS1115 16-bit I2C ADC module (linear, red breakout) | 2 | 12 |
| | | | SKU7810 | 1 | 12 |
| 23 | Audio ADC | ADC / interface | PCM1808 I2S stereo ADC module | 1 | 122 |
| 25 | PWM | Drivers / switching | HW-070 PWM controller (black) | hoop | 29 |
| 26 | Motor speed | Drivers / switching | Red DC motor speed controller | hoop | 29 |
| 27 | MOSFETs | Drivers / switching | XY-MOS MOSFET module | 6 | 22 |
| | | | XY-MOS MOSFET module | 7 | 23 |
| | | | LR7843 MOSFET power switch module | 6 | 23 |
| 28 | H-bridge, relay | Drivers / switching | TC1508A dual DC motor driver module (2-channel H-bridge) | 1 | 45 |
| | | | 12V relay module | 1 | 71 |
| | | | 5V relay module | 1 | 71 |
| 29 | Stepper drivers | Drivers / switching | Bits from Bytes stepper driver | 2 | 15 |
| | | | TMC2209 stepper driver | 2 | 13 |
| | | | ULN2003 | 1 | 12 |
| 30 | Solid-state relay | Drivers / switching | Solid state relay (SSR) module | 3 | 23 |

### Container 2 (dozen 31–60)

| Nieuwe doos | Etiket | Categorie | Onderdeel | Aantal | Oude doos |
|---|---|---|---|---|---|
| 31 | AC/DC | Power | AC/DC converter module (5V, 3.5W) | 1 | 41 (nieuwe doos) |
| | | | AC/DC converter module (5V, 2A) | 1 | 41 (nieuwe doos) |
| 32 | Meters | Power | USB-C power meter module (OLED, purple) | 1 | 10 |
| | | | V meter with 7-seg display | 8 | 8 |
| 33 | Solar | Power | Solar charge module (outdoor lights) | hoop | 23 |
| 34 | 18650 | Power | 18650 charger module | 4 | 10 |
| | | | 18650 Li-ion charger module | 1 | 7 |
| | | | 18650 modular holder | 5 | 16 |
| 35 | Buck | Power | DC-DC step-down (buck) converter modules (Mini-360 / HW-187) | 5 | 69 |
| | | | DC-DC step-down (buck) converter modules (MP1584) | 3 | 70 |
| | | | Step-down converter | 1 | 9 |
| 36 | 1-cell chargers | Power | Li-ion battery level indicator module (4-LED) | 4 | 127 |
| | | | 1-cell lithium-ion charger modules (USB-C, 600mA) | 10 | 36 |
| 37 | 2S/3S, CR6030L | Power | 2S lithium-ion charger module | 1 | 36 |
| | | | 3S lithium-ion charger module | 1 | 36 |
| | | | CR6030L DC-DC buck converter module (1A max) | 2 | 44 |
| 38 | CC/CV, PD65W | Power | PD65W step-down fast-charge module (USB-C + DC5521) | 1 | 117 |
| | | | DC-DC buck converter module (CC/CV, max 35V) | 1 | 43 |
| 39 | Boost | Power | USB-A power module (screw terminal + DIP) | 1 | 10 |
| | | | MT3608 DC-DC step-up (boost) converter module | 6 | 43 |
| | | | Step-up converter | 5 | 9 |
| 40 | PD trigger, AAA | Power | Micro USB-C PD trigger module | 1 | 10 |
| | | | USB-C PD trigger module (switchable) | 4 | 32 |
| | | | AAA batteries (brand new) | 5 | 54 |
| 41 | Small DC motors | Motors | Small brushed DC motor | 2 | 42 |
| | | | Small brushed DC motor with pinion gear | 1 | 42 |
| 42 | Vibration motors | Motors | Vibration motor module | 4 | 5 |
| 43 | Gear motors, servos | Motors | Micro DC gear motor | 2 | 42 |
| | | | Micro DC gear motor w/ gearbox + encoder board | 1 | 42 |
| | | | SG90 9g micro servo kit | 3 | 42 |
| 44 | Servo kit | Motors | Micro servo kit (SG90 9g + horns) | 1 | 102 |
| 45 | Servo kit | Motors | Micro servo kit (SG90 9g + horns) | 1 | 103 |
| 46 | CD/DVD stepper | Motors | CD/DVD drive optical head carriage with 4-wire stepper motor | 1 | 95 |
| 47 | Micro steppers | Motors | Micro stepper motor | 8 | 40 |
| 48 | Fan | Motors | 12V 40mm 2-wire fan 0.10A | 1 | 35 |
| 49 | Mini steppers | Motors | Mini stepper motor (4-wire / 4-pole), 0.75 mm shaft, ~1.85 mm gear | 9 | 40 |
| 51 | COB strips | LED / display | COB LED light bar | 2 | 47 |
| | | | COB LED filament (3V, 6500K, white) | 10 | 47 |
| 52 | COB + strip conn. | LED / display | COB LED module | 6 | 104 |
| | | | 4-pin LED strip connector | 5 | 16 |
| 53 | Loose LEDs | LED / display | Rectangular LEDs (R/G/Y/B) | hoop | 19 |
| 54 | LED modules | LED / display | Traffic-light LED module (Red/Yellow/Green + GND, 4-pin) | 1 | 46 |
| | | | 555 timer LED flasher module | 1 | 39 |
| | | | RGB SMD LED board | 1 | 39 |
| 55 | Displays | LED / display | I2C OLED display module (0.96", 128×64, white) | 1 | 120 |
| 56 | IR sender | Comms / RF / optical | IR transmitter module | 1 | 7 |
| 57 | Wi-Fi | Comms / RF / optical | UART Wi-Fi module | hoop | 7 |
| 58 | Laser diodes | Comms / RF / optical | Laser diode module | 8 | 84 |
| 59 | Earpiece | Comms / RF / optical | Walkie-talkie earpiece (in-ear bud) | 1 | 111 |

### Container 3 (dozen 61–90)

| Nieuwe doos | Etiket | Categorie | Onderdeel | Aantal | Oude doos |
|---|---|---|---|---|---|
| 61 | 5-way nav | Switches / controls | 5-way navigation tactile switch breakout (UP/DOWN/LEFT/RIGHT/center) | 1 | 11 |
| 62 | Limit switches | Switches / controls | Limit switches (roller-lever microswitches) | hoop | 21 |
| 63 | Key switch | Switches / controls | 2-pin key lock toggle switch | 1 | 33 |
| | | | Key for key lock toggle | 2 | 33 |
| 64 | Slide, limit | Switches / controls | Limit switch (SIWIG microswitch, no lever) | 1 | 21 |
| | | | Linear slide switch (large) | 1 | 31 |
| | | | Linear slide switch (small) | 1 | 31 |
| 65 | Toggle, push | Switches / controls | 6-pin ON-OFF-ON toggle switch | 2 | 31 |
| | | | DPDT latching pushbutton switch (push-on/push-off), 6-pin PCB mount | 4 | 31 |
| 66 | Potentiometers | Switches / controls | Panel-mount rotary potentiometer (small body) | 1 | 105 |
| | | | Panel-mount rotary potentiometer (unknown value) | 4 | 34 |
| | | | Linear slide potentiometer (PCB-mount) | 1 | 105 |
| 67 | Encoders, button | Switches / controls | I2C rotary encoder module (white breakout) | 2 | 11 |
| | | | Rotary encoder module (KY-040, push-button) | 1 | 41 |
| | | | Illuminated panel-mount metal pushbutton switch | 1 | 115 |
| 68 | Pot module, knob | Switches / controls | Potentiometer knob (loose) | 1 | 99 |
| | | | Potentiometer module w/ knob + screw terminals | 1 | 34 |
| 71 | Alligator clips | Connectors / cable | Alligator clips | hoop | 4 |
| 72 | Alligator clips | Connectors / cable | Alligator clips | hoop | 4 |
| 73 | Alligator wires | Connectors / cable | Alligator clip jumper wire (red) | 1 | 57 |
| | | | Alligator clip jumper wires (red, green) | 2 | 56 |
| 74 | Header pins | Connectors / cable | Header pins (straight + 90°) | hoop | 10 |
| 75 | Terminal blocks | Connectors / cable | Terminal blocks (kroonsteentjes) | hoop | 25 |
| 76 | D2 push-in 1 | Connectors / cable | D2 push-in wire connectors set 1 | hoop | 17 |
| 77 | D2 push-in 2 | Connectors / cable | D2 push-in wire connectors set 2 | hoop | 18 |
| 78 | HDMI | Connectors / cable | HDMI male-only dongle (4K UHD branded) | 1 | 107 |
| | | | Micro HDMI male to HDMI female adapter | 1 | 107 |
| | | | Mini HDMI male to HDMI female adapter | 1 | 107 |
| 79 | USB | Connectors / cable | USB-C breakout boards | 8 | 10 |
| | | | USB-C solder coupling | 2 | 10 |
| | | | USB-A to USB-C adapter | 1 | 107 |
| 80 | RJ-45, audio | Connectors / cable | Retractable RJ-45 cable reel | 1 | 108 |
| | | | RJ-45 connector (single) | 1 | 108 |
| | | | 3.5 mm audio plug adapter (male-to-male) | 1 | 112 |
| 81 | XT60 | Connectors / cable | XT60 panel-mount connector | 4 | 125 |
| | | | XT60 panel-mount connector | 1 | 126 |
| | | | XT60 connector (female, loose) | 1 | 100 |
| | | | XT60 connector (male/female mixed) | 6 | 24 |
| 82 | IEC mains | Connectors / cable | IEC panel-mount AC power inlet (3-pin) | 1 | 123 |
| | | | IEC panel-mount AC power inlet (3-pin) | 1 | 124 |
| 87 | DC adapters | Connectors / cable | DC barrel plug adapters (same input, 8 assorted output sizes) | 8 | 106 |
| 88 | DC barrel F | Connectors / cable | DC barrel connector (female) | 9 | 38 |
| 89 | DC barrel M | Connectors / cable | DC barrel connector (male) | 8 | 37 |
| 90 | Lever splices | Connectors / cable | ligt er al, niets te verhuizen | | |

### Container 4 (dozen 91–120)

| Nieuwe doos | Etiket | Categorie | Onderdeel | Aantal | Oude doos |
|---|---|---|---|---|---|
| 91 | Large gears | Mechanical | Large white plastic gears (assorted) | hoop | 74 |
| 92 | Medium gears | Mechanical | Medium white plastic gears (assorted) | hoop | 73 |
| 93 | Mixed parts | Mechanical | Assorted mechanical parts (mixed, uncounted; includes brackets, rails, misc hardware) | hoop | 30 |
| 94 | Small gears | Mechanical | Small white plastic gears (assorted; includes 2 worm gears) | hoop | 72 |
| 95 | GT2 pulleys | Mechanical | GT2 timing-belt pulley (aluminum, flanged) | 1 | 48 |
| | | | GT2 timing-belt idler pulley (plastic, flanged) | 6 | 49 |
| | | | GT2 timing-belt pulley (nylon, flanged) | 2 | 48 |
| 96 | Belts, pulleys | Mechanical | Timing belt pulleys, black plastic (6 mm belt width) | 2 | 77 |
| | | | Timing belt loop (~150 mm), 6 mm width | 1 | 78 |
| | | | Timing belt loop (~250 mm), 6 mm width | 1 | 78 |
| 97 | Gears | Mechanical | Spur gear (black, plastic) | 1 | 51 |
| | | | Conical gear (funnel-shaped, plastic) | 1 | 50 |
| | | | Spur gear (translucent, plastic) | 1 | 51 |
| 98 | Gear, disk, tube | Mechanical | Aluminum disk (~43×43 mm rounded square) | 1 | 58 |
| | | | Spur gear (white, plastic) | 1 | 51 |
| | | | Stainless steel 304 tube (OD 12 mm, ID 10 mm, L 32 mm) | 1 | 79 |
| 99 | Bearing, coupling | Mechanical | Flexible shaft coupling | 2 | 55 |
| | | | Heatsink (17.25 × 16.86 mm) | 1 | 80 |
| | | | Pillow-block bearing units (8mm bore) | 2 | 3 |
| 100 | Tubing, nozzles | Mechanical | Brass 3D-printer nozzle tips (assorted) | 4 | 83 |
| | | | Flexible tubing (1.5 m, 0.8 mm ID, 1.6 mm OD) | 1 | 97 |
| | | | Small clear elastic bands | 8 | 96 |
| 103 | Drill stoppers | Fasteners | Drill-bit stoppers + flanges | hoop | 2 |
| 104 | Barrel nuts | Fasteners | Barrel nut / cross-dowel threaded connector (with spring ball detent) | hoop | 84 |
| 105 | Mounting hw | Fasteners | Assorted mounting hardware (nylon washers/spacers, hex standoffs female-female M3.5×26mm total / 20mm body, assorted bolts) | hoop | 53 |
| 106 | Screws <20 | Fasteners | Screws <20 mm length | hoop | 27 |
| 107 | Screws 20+ | Fasteners | Screws ≥20 mm length | hoop | 94 |
| 108 | 10 mm nuts | Fasteners | Like about the 10 mm nut and it's circular nut | hoop | 52 |
| 109 | M6 bolts+nuts | Fasteners | M6 bolts + M6 nuts | hoop | 28 |
| 110 | Small bolts | Fasteners | Small bolts (<=M5) + few M6 | hoop | 26 |
| 111 | Countersunk | Fasteners | Countersink bit (HSS 6, hex shank) | 1 | 1 |
| | | | M8 countersunk (flat-head) bolts (Acer All-in-One) | 3 | 85 |
| | | | M10 countersunk (flat-head) bolts | 2 | 86 |
| | | | M10 countersunk (flat-head) bolts | 5 | 87 |
| 112 | M3-M5 bolts | Fasteners | M3 bolts | 6 | 62 |
| | | | M4 bolt | 1 | 63 |
| | | | M5 bolts | 1 | 64 |
| 113 | M6-M8 bolts | Fasteners | M6 bolts (mixed head styles) | 4 | 65 |
| | | | Loose bolts (unidentified) | 4 | 26 |
| | | | M8 bolts | 3 | 66 |
| 114 | Taps, M2 | Fasteners | M2 nuts (52) + M1 nuts (2) | 54 | 67 |
| | | | M2×20 socket head cap screws (hex), grade 12.9, black, full thread | 100 | 89 |
| | | | Tap bits (6-piece set) | 6 | 1 |
| 115 | Taps, standoffs | Fasteners | M3 hex standoffs (female-female), incl. 2× M3 bolts | 2 | 82 |
| | | | M2 hex standoffs (metal, male-female) | 20 | 88 |
| | | | Tap bits (M2 + M2.5) | 4 | 1 |
| 116 | Lock washers | Fasteners | M2 lock washers (stainless) | 100 | 90 |
| | | | M5 washers | 1 | 38 |
| 117 | Nuts | Fasteners | Nut | 10 | 38 |
| 118 | Washers | Fasteners | Small flat washers | 1 | 38 |
| | | | Large flat washers (unidentified) | 3 | 38 |
| | | | Washer | 10 | 38 |

### Container 5 (dozen 121–150)

| Nieuwe doos | Etiket | Categorie | Onderdeel | Aantal | Oude doos |
|---|---|---|---|---|---|
| 121 | Aluminium | Raw material | Aluminum scraps (small pieces) | hoop | 60 |
| 122 | Brass | Raw material | Brass scraps (small pieces) | hoop | 59 |
| 123 | Copper wire | Raw material | Copper wire scraps (fine multi-strand) | hoop | 61 |
| 124 | PVA | Raw material | PVA flakes / granules | hoop | 128 |
| 125 | Foam | Raw material | Adhesive foam mounting strip for sensors | 1 | 93 |
| | | | Foam earplugs | 8 | 98 |
| 126 | Scrap metal | Raw material | Scrap metal parts (broken/snapped drill bits and taps) | hoop | 61 |
| 128 | Accessories | Tools | Assorted small tool accessories (hex/driver bits + retractable hook) | hoop | 68 |
| 129 | Hemming tape | Tools | Iron-on hemming tape (fabric) | hoop | 93 |
| 130 | Bit set | Tools | Small tools bit set | hoop | 20 |

## Leegruimvolgorde — per oude doos

Werk oude doos voor oude doos; elke regel zegt waar het onderdeel heen gaat.

| Oude doos | Onderdeel | Naar nieuwe doos |
|---|---|---|
| 1 | Countersink bit (HSS 6, hex shank) | **111** |
| 1 | Tap bits (6-piece set) | **114** |
| 1 | Tap bits (M2 + M2.5) | **115** |
| 2 | Drill-bit stoppers + flanges | **103** |
| 3 | Pillow-block bearing units (8mm bore) | **99** |
| 4 | Alligator clips | **71** |
| 4 | Alligator clips | **72** |
| 5 | INA219 current/voltage sensor | **10** |
| 5 | Vibration motor module | **42** |
| 6 | MQ gas sensors (MQ-7/MQ-3/MQ-135) | **5** |
| 7 | Heart-rate/BO sensor module | **7** |
| 7 | GUVA-S12SD UV sensor module | **12** |
| 7 | u-blox NEO-6M GPS module + patch antenna | **16** |
| 7 | 18650 Li-ion charger module | **34** |
| 7 | IR transmitter module | **56** |
| 7 | UART Wi-Fi module | **57** |
| 8 | Two-wire voltage sensor modules + 7-seg display | **6** |
| 8 | V meter with 7-seg display | **32** |
| 9 | Step-down converter | **35** |
| 9 | Step-up converter | **39** |
| 10 | USB-C USB-to-TTL serial adapter module | **21** |
| 10 | USB-C power meter module (OLED, purple) | **32** |
| 10 | 18650 charger module | **34** |
| 10 | USB-A power module (screw terminal + DIP) | **39** |
| 10 | Micro USB-C PD trigger module | **40** |
| 10 | Header pins (straight + 90°) | **74** |
| 10 | USB-C breakout boards | **79** |
| 10 | USB-C solder coupling | **79** |
| 11 | VEML7700 | **9** |
| 11 | audio-wave sensor | **11** |
| 11 | Capacitive touch sensor module | **11** |
| 11 | ENS160 + AHT2x air-quality sensor module | **12** |
| 11 | gyro+accelerometer (unknown) | **13** |
| 11 | MPU6050 | **14** |
| 11 | tilt sensor | **14** |
| 11 | HC-SR04 | **15** |
| 11 | TOF200C-VL53L0X | **15** |
| 11 | LM393 comparator module (AO/DO, trimpot) | **16** |
| 11 | 5-way navigation tactile switch breakout (UP/DOWN/LEFT/RIGHT/center) | **61** |
| 11 | I2C rotary encoder module (white breakout) | **67** |
| 12 | Pressure-sensitive strip | **8** |
| 12 | RD-03D | **15** |
| 12 | HX711 load-cell amplifier module | **21** |
| 12 | ADS1115 16-bit I2C ADC module (bi-sided, purple breakout) | **22** |
| 12 | ADS1115 16-bit I2C ADC module (linear, red breakout) | **22** |
| 12 | SKU7810 | **22** |
| 12 | ULN2003 | **29** |
| 13 | TMC2209 stepper driver | **29** |
| 14 | ESP32-C3 OLED module | **1** |
| 14 | XIAO ESP32-C6 microcontroller board | **1** |
| 14 | ESP8266MOD | **1** |
| 15 | Bits from Bytes stepper driver | **29** |
| 16 | 18650 modular holder | **34** |
| 16 | 4-pin LED strip connector | **52** |
| 17 | D2 push-in wire connectors set 1 | **76** |
| 18 | D2 push-in wire connectors set 2 | **77** |
| 19 | Rectangular LEDs (R/G/Y/B) | **53** |
| 20 | Small tools bit set | **130** |
| 21 | Limit switches (roller-lever microswitches) | **62** |
| 21 | Limit switch (SIWIG microswitch, no lever) | **64** |
| 22 | XY-MOS MOSFET module | **27** |
| 23 | XY-MOS MOSFET module | **27** |
| 23 | LR7843 MOSFET power switch module | **27** |
| 23 | Solid state relay (SSR) module | **30** |
| 23 | Solar charge module (outdoor lights) | **33** |
| 24 | XT60 connector (male/female mixed) | **81** |
| 25 | Terminal blocks (kroonsteentjes) | **75** |
| 26 | Small bolts (<=M5) + few M6 | **110** |
| 26 | Loose bolts (unidentified) | **113** |
| 27 | Screws <20 mm length | **106** |
| 28 | M6 bolts + M6 nuts | **109** |
| 29 | HW-070 PWM controller (black) | **25** |
| 29 | Red DC motor speed controller | **26** |
| 30 | Assorted mechanical parts (mixed, uncounted; includes brackets, rails, misc hardware) | **93** |
| 31 | Linear slide switch (large) | **64** |
| 31 | Linear slide switch (small) | **64** |
| 31 | 6-pin ON-OFF-ON toggle switch | **65** |
| 31 | DPDT latching pushbutton switch (push-on/push-off), 6-pin PCB mount | **65** |
| 32 | USB-C PD trigger module (switchable) | **40** |
| 33 | 2-pin key lock toggle switch | **63** |
| 33 | Key for key lock toggle | **63** |
| 34 | Panel-mount rotary potentiometer (unknown value) | **66** |
| 34 | Potentiometer module w/ knob + screw terminals | **68** |
| 35 | 12V 40mm 2-wire fan 0.10A | **48** |
| 36 | 1-cell lithium-ion charger modules (USB-C, 600mA) | **36** |
| 36 | 2S lithium-ion charger module | **37** |
| 36 | 3S lithium-ion charger module | **37** |
| 37 | DC barrel connector (male) | **89** |
| 38 | DC barrel connector (female) | **88** |
| 38 | M5 washers | **116** |
| 38 | Nut | **117** |
| 38 | Small flat washers | **118** |
| 38 | Large flat washers (unidentified) | **118** |
| 38 | Washer | **118** |
| 39 | Hall sensor module | **13** |
| 39 | Hall sensor module (HW-477) | **13** |
| 39 | Vibration switch module | **14** |
| 39 | 555 timer LED flasher module | **54** |
| 39 | RGB SMD LED board | **54** |
| 40 | Micro stepper motor | **47** |
| 40 | Mini stepper motor (4-wire / 4-pole), 0.75 mm shaft, ~1.85 mm gear | **49** |
| 41 | Rotary encoder module (KY-040, push-button) | **67** |
| 41 (nieuwe doos) | AC/DC converter module (5V, 3.5W) | **31** |
| 41 (nieuwe doos) | AC/DC converter module (5V, 2A) | **31** |
| 42 | Small brushed DC motor | **41** |
| 42 | Small brushed DC motor with pinion gear | **41** |
| 42 | Micro DC gear motor | **43** |
| 42 | Micro DC gear motor w/ gearbox + encoder board | **43** |
| 42 | SG90 9g micro servo kit | **43** |
| 43 | IR receiver module | **9** |
| 43 | Magnetic switch | **10** |
| 43 | Reed sensor | **10** |
| 43 | DC-DC buck converter module (CC/CV, max 35V) | **38** |
| 43 | MT3608 DC-DC step-up (boost) converter module | **39** |
| 44 | CR6030L DC-DC buck converter module (1A max) | **37** |
| 45 | TC1508A dual DC motor driver module (2-channel H-bridge) | **28** |
| 46 | Traffic-light LED module (Red/Yellow/Green + GND, 4-pin) | **54** |
| 47 | COB LED light bar | **51** |
| 47 | COB LED filament (3V, 6500K, white) | **51** |
| 48 | GT2 timing-belt pulley (aluminum, flanged) | **95** |
| 48 | GT2 timing-belt pulley (nylon, flanged) | **95** |
| 49 | GT2 timing-belt idler pulley (plastic, flanged) | **95** |
| 50 | Conical gear (funnel-shaped, plastic) | **97** |
| 51 | Spur gear (black, plastic) | **97** |
| 51 | Spur gear (translucent, plastic) | **97** |
| 51 | Spur gear (white, plastic) | **98** |
| 52 | Like about the 10 mm nut and it's circular nut | **108** |
| 53 | Assorted mounting hardware (nylon washers/spacers, hex standoffs female-female M3.5×26mm total / 20mm body, assorted bolts) | **105** |
| 54 | AAA batteries (brand new) | **40** |
| 55 | Flexible shaft coupling | **99** |
| 56 | Alligator clip jumper wires (red, green) | **73** |
| 57 | Alligator clip jumper wire (red) | **73** |
| 58 | Aluminum disk (~43×43 mm rounded square) | **98** |
| 59 | Brass scraps (small pieces) | **122** |
| 60 | Aluminum scraps (small pieces) | **121** |
| 61 | Copper wire scraps (fine multi-strand) | **123** |
| 61 | Scrap metal parts (broken/snapped drill bits and taps) | **126** |
| 62 | M3 bolts | **112** |
| 63 | M4 bolt | **112** |
| 64 | M5 bolts | **112** |
| 65 | M6 bolts (mixed head styles) | **113** |
| 66 | M8 bolts | **113** |
| 67 | M2 nuts (52) + M1 nuts (2) | **114** |
| 68 | Assorted small tool accessories (hex/driver bits + retractable hook) | **128** |
| 69 | DC-DC step-down (buck) converter modules (Mini-360 / HW-187) | **35** |
| 70 | DC-DC step-down (buck) converter modules (MP1584) | **35** |
| 71 | Coil-type vibration sensors (spring vibration switch modules) | **4** |
| 71 | 12V relay module | **28** |
| 71 | 5V relay module | **28** |
| 72 | Small white plastic gears (assorted; includes 2 worm gears) | **94** |
| 73 | Medium white plastic gears (assorted) | **92** |
| 74 | Large white plastic gears (assorted) | **91** |
| 77 | Timing belt pulleys, black plastic (6 mm belt width) | **96** |
| 78 | Timing belt loop (~150 mm), 6 mm width | **96** |
| 78 | Timing belt loop (~250 mm), 6 mm width | **96** |
| 79 | Stainless steel 304 tube (OD 12 mm, ID 10 mm, L 32 mm) | **98** |
| 80 | Heatsink (17.25 × 16.86 mm) | **99** |
| 82 | M3 hex standoffs (female-female), incl. 2× M3 bolts | **115** |
| 83 | Brass 3D-printer nozzle tips (assorted) | **100** |
| 84 | Laser sensor receiver module | **9** |
| 84 | Laser diode module | **58** |
| 84 | Barrel nut / cross-dowel threaded connector (with spring ball detent) | **104** |
| 85 | M8 countersunk (flat-head) bolts (Acer All-in-One) | **111** |
| 86 | M10 countersunk (flat-head) bolts | **111** |
| 87 | M10 countersunk (flat-head) bolts | **111** |
| 88 | M2 hex standoffs (metal, male-female) | **115** |
| 89 | M2×20 socket head cap screws (hex), grade 12.9, black, full thread | **114** |
| 90 | M2 lock washers (stainless) | **116** |
| 93 | Adhesive foam mounting strip for sensors | **125** |
| 93 | Iron-on hemming tape (fabric) | **129** |
| 94 | Screws ≥20 mm length | **107** |
| 95 | CD/DVD drive optical head carriage with 4-wire stepper motor | **46** |
| 96 | Small clear elastic bands | **100** |
| 97 | Flexible tubing (1.5 m, 0.8 mm ID, 1.6 mm OD) | **100** |
| 98 | Foam earplugs | **125** |
| 99 | Potentiometer knob (loose) | **68** |
| 100 | BME280 Environmental Sensor | **17** |
| 100 | XT60 connector (female, loose) | **81** |
| 102 | Micro servo kit (SG90 9g + horns) | **44** |
| 103 | Micro servo kit (SG90 9g + horns) | **45** |
| 104 | COB LED module | **52** |
| 105 | Panel-mount rotary potentiometer (small body) | **66** |
| 105 | Linear slide potentiometer (PCB-mount) | **66** |
| 106 | DC barrel plug adapters (same input, 8 assorted output sizes) | **87** |
| 107 | HDMI male-only dongle (4K UHD branded) | **78** |
| 107 | Micro HDMI male to HDMI female adapter | **78** |
| 107 | Mini HDMI male to HDMI female adapter | **78** |
| 107 | USB-A to USB-C adapter | **79** |
| 108 | Retractable RJ-45 cable reel | **80** |
| 108 | RJ-45 connector (single) | **80** |
| 110 | Electronic candle light module | **12** |
| 111 | Walkie-talkie earpiece (in-ear bud) | **59** |
| 112 | 3.5 mm audio plug adapter (male-to-male) | **80** |
| 114 | Bar load cell (0.5 kg) | **8** |
| 114 | Bar load cell (100 g) | **8** |
| 115 | Illuminated panel-mount metal pushbutton switch | **67** |
| 116 | MPS20N0040D pressure sensor module | **17** |
| 117 | PD65W step-down fast-charge module (USB-C + DC5521) | **38** |
| 120 | I2C OLED display module (0.96", 128×64, white) | **55** |
| 122 | PCM1808 I2S stereo ADC module | **23** |
| 123 | IEC panel-mount AC power inlet (3-pin) | **82** |
| 124 | IEC panel-mount AC power inlet (3-pin) | **82** |
| 125 | XT60 panel-mount connector | **81** |
| 126 | XT60 panel-mount connector | **81** |
| 127 | Li-ion battery level indicator module (4-LED) | **36** |
| 128 | PVA flakes / granules | **124** |
