# Handheld Scope

**A pocket-size two-channel oscilloscope with a built-in signal generator, a 3.5" screen and a roller knob set into the corner of the case.**

<img src="images/hero.png" width="720" alt="3D mock-up of a beige handheld oscilloscope. The screen shows a yellow sine wave and a blue square wave. Three BNC connectors stand on top, an orange knob lies on its side in a notch at the top right, six keys sit below it with CH1 lit yellow, CH2 lit blue and RUN lit orange, an orange power slider is on the left side, and a small charging light sits above the screen.">

> **Status: circuit board ordered on 31 December 2026, nothing built yet.** This repo has the CAD files of the case, a 3D mock-up, a script that checks whether the parts fit, the pin tables, the power supplies and the parts list. Five circuit boards (V1.2) are on order at JLCPCB, and two of them come with most parts of the back already soldered on. There is no firmware yet and nothing has been measured. The figures below come from datasheets and calculations or are design targets.

## Contents

- [Why](#why)
- [Planned features](#planned-features)
- [Specifications](#specifications)
- [Layout](#layout)
- [Circuit board](#circuit-board)
- [Keys](#keys)
- [Screen](#screen)
- [Pin use](#pin-use)
  - [Microcontroller (U1, RP2350B)](#microcontroller-u1-rp2350b)
  - [Port expander (U23, MCP23017)](#port-expander-u23-mcp23017)
- [Power supplies](#power-supplies)
- [Power slider and charging light](#power-slider-and-charging-light)
- [Two-piece case](#two-piece-case)
- [CAD files](#cad-files)
- [Machine assembly and hand soldering](#machine-assembly-and-hand-soldering)
  - [Mounted by JLCPCB](#mounted-by-jlcpcb)
  - [Soldered by hand](#soldered-by-hand)
- [Parts by JLCPCB library](#parts-by-jlcpcb-library)
  - [Extended library: 32 part types](#extended-library-32-part-types)
    - [Front of the board](#front-of-the-board)
    - [Back of the board](#back-of-the-board)
  - [Basic library](#basic-library)
- [Try the 3D mock-up](#try-the-3d-mock-up)
- [Check that the parts fit](#check-that-the-parts-fit)
- [Safety](#safety)
- [Next steps](#next-steps)

## Why

The goal is an oscilloscope small enough to hold in one hand that is still pleasant to use: a large screen, a real knob under the thumb, and a circuit board worth looking at.

## Planned features

- **Two channels**, 10-bit, each with its own converter
- **Signal generator** on its own BNC, up to about 1 MHz, plus a 1 kHz square wave for adjusting 10X probes
- **Four modes:** oscilloscope, FFT, voltmeter and signal generator
- **Roller knob:** roll it with your thumb, press it from the side
- **One USB-C port** for charging, firmware and waveform data
- **Firmware update by drag and drop:** hold a key while switching on, and the scope shows up as a USB drive
- **Key lights:** CH1 lights up yellow and CH2 blue while the channel is on, RUN lights up orange while the scope is running
- **Battery icon** on the screen
- **Power slider** on the left side. The charger sits ahead of it, so the battery still charges while the scope is off
- **RGB charging light** above the screen: red while charging, green when full. The charger chip drives it, so it also works while the scope is off

## Specifications

Worked out from the final schematic and the datasheets. Nothing here has been measured yet, and the values marked with * also depend on firmware that is not written.

| Oscilloscope | |
|---|---|
| Channels | 2, sampled at the same moment, one MS9280 converter each |
| Sampling rate* | Up to 35 MS/s on each channel, also with both on |
| Resolution | 10 bit (1024 steps), about 7.5 to 8 effective bits by the converter datasheet |
| Analog bandwidth (−3 dB) | About 6 MHz in the two large ranges and 4.5 MHz in the two small ones, calculated |
| Input ranges with a 1X probe | About 40, 11, 4 and 1.1 V peak to peak, ten times as much with a 10X probe |
| Smallest step | About 1.1 mV with a 1X probe |
| Input | 1 MΩ, roughly 15 pF, AC or DC coupling |
| Raw data rate | 350 Mbit/s per channel, 700 Mbit/s for both |
| Memory* | About 100,000 points per channel, 2.9 ms at full speed |
| Trigger* | Hardware comparator on CH1 or CH2 with adjustable level, rising or falling edge |

| Signal generator | |
|---|---|
| Resolution | 8 bit, MS9708 converter |
| Sine wave* | Up to about 1 MHz; the output filter ends at about 3.8 MHz (−3 dB), calculated |
| Output | Design target 5 V peak to peak without load, 47 Ω in series, resettable fuse |

| Other | |
|---|---|
| Processor | RP2350B, two cores, 520 KB memory, 16 MB flash |
| Screen* | 480 × 320, 8-bit parallel bus, target 50 pictures per second |
| USB | USB-C, full speed, 12 Mbit/s |

USB is much slower than the converters, so a computer gets finished recordings and not every sample live.

## Layout

| Front | Inside |
|---|---|
| <img src="images/front.png" width="400" alt="Front view with the screen on the left, six keys on the right and the knob above them"> | <img src="images/inside.png" width="400" alt="See-through view from the left showing the circuit board, USB-C port, power switch and screen"> |

| | |
|---|---|
| Case | 110 × 67 × 25 mm, 3D printed in two pieces (without the BNC connectors and feet) |
| Circuit board | 100 × 60 mm, with one corner cut away for the knob and a slot for the screen ribbon |
| Screen | Bare 3.5" panel, 84.9 × 55.4 mm, plugged straight into the circuit board |
| Front | Screen, charging light, keys: CH1, CH2, RUN, AUTO, MODE, TRIG |
| Top | CH1, CH2 and GEN BNC connectors |
| Left side | Power slider, USB-C, BOOT pinhole |
| Right side | Knob |

The screen has no metal bezel. A thin rim of the printed case covers its edge instead, so in this design the glass sits only 0.8 mm below the surface.

<img src="images/knob.png" width="480" alt="Close-up of the orange knob lying on its side in the notch at the top right corner">

## Circuit board

| Front | Back |
|---|---|
| <img src="images/board_front.png" width="400" alt="Drawing of the front of the circuit board: blue board with the six keys and their lights on the right, the flash chip, amplifiers and analog switches spread over the area behind the screen, and the slot for the screen ribbon left of the middle"> | <img src="images/board_back.png" width="400" alt="Drawing of the back of the circuit board: three BNC connectors along the top, the microcontroller turned by 45 degrees at the lower left, the two converters and the generator converter above it, the screen socket in the middle, and the power supplies, USB-C and the battery connector at the lower right"> |

Pictures from JLC EDA of the ordered board, V1.2: 253 parts on a four-layer board, 22 on the front and 231 on the back. Almost all small parts are on the back, which is the side that goes through [machine assembly](#machine-assembly-and-hand-soldering). The power supplies sit together in one corner, away from the inputs. Labels in the tightest spots are only 0.4 to 0.6 mm high and may print unclearly.

Eight test points on the back carry +5V, +3V3, +5VA, +3V3A, −5VA, VBAT, +1V1 and GND, so every supply can be measured before the case is closed. The battery connector J1 is marked with + and −. There is no protection against a reversed battery, and battery plugs are not all wired the same way, so check the plug with a multimeter before the first use.

The tracks run on the front, the back and one inner layer. The other inner layer is one solid ground area without any tracks. The free space on the other three layers is filled with ground as well, and vias join all four layers. Signal tracks are 0.2 mm wide and supply tracks up to 0.8 mm. A supply track keeps one width from one branch point to the next and never gets wider again on its way to the parts. The clock for the two converters splits right next to the microcontroller, so each converter has its own line with its own series resistor (R501, R551). All bends are 45 degrees. The coil of the 1.1 V core supply (L5) and its capacitors sit right next to the microcontroller, and the copper around the coil and its switching track is removed on all four layers. The rule check in JLC EDA, with its default rules, reports no errors and no open connections. The front picture shows the copper on the front and the back picture the copper on the back; the two inner layers are not drawn.

## Keys

<img src="images/keys.png" width="360" alt="Close-up of the six keys in two columns. CH1 is lit yellow, CH2 is lit blue and RUN is lit orange, while AUTO, MODE and TRIG are unlit.">

| Key | Press | Light |
|---|---|---|
| CH1 | Show only channel 1 | Yellow while channel 1 is on |
| CH2 | Show only channel 2 | Blue while channel 2 is on |
| CH1 + CH2 together | Show both channels | Yellow and blue |
| RUN | Start or stop | Orange while running |
| AUTO, MODE, TRIG | Automatic setup, change mode, trigger | A short white flash when pressed |

The menu opens with a press on the knob. The caps will be 3D printed in translucent plastic, with the names engraved and filled in black. RUN, AUTO, MODE and TRIG are square, 7.6 × 7.6 mm, and CH1 and CH2 are 7.6 × 5.4 mm.

## Screen

The screen is a bare **GMT035-03** panel (full name T350C9-C40-03-V2) made by GoldenMorning: 3.5", 480 × 320, IPS according to its datasheet, no touch panel. It is sold on blue breakout boards labelled ST7796, and the panel can be taken off that board. The model name is printed on the ribbon.

<img src="images/ribbon.png" width="560" alt="Back view with the cover and battery removed. The gold screen ribbon comes through a slot in the blue circuit board and plugs into a white 40-pin socket.">

The ribbon folds behind the panel, comes through a slot in the circuit board and plugs into a 40-pin socket on the back, so it can be connected after the board is in place. The contacts then face the back cover.

| Pins | Signal | Use in this design |
|---|---|---|
| 1–4 | Touch panel | Not connected |
| 5, 16, 37 | GND | Ground |
| 6, 7 | VDDI, VDDA | 3.3 V |
| 8 | TE | Not connected |
| 9 | CS | Ground |
| 10 | DC | Microcontroller |
| 11 | WR | Microcontroller |
| 12 | RD | 3.3 V |
| 13 | SPI data in | Not used, tied to ground |
| 14 | SPI data out | Not used, left open |
| 15 | RESET | Resistor and capacitor, resets at power-on |
| 17–24 | DB0–DB7 | Microcontroller, 8-bit parallel bus |
| 25–32 | DB8–DB15 | Not used, tied to ground |
| 33 | Backlight + | 5 V through a 20 Ω resistor, about 90 mA, always on |
| 34–36 | Backlight − | Ground |
| 38, 39, 40 | IM0, IM1, IM2 | 1, 1, 0 for the 8-bit parallel bus |

The datasheet is in this repo: [datasheet/GMT035-03.pdf](datasheet/GMT035-03.pdf), copied from the [manufacturer's product page](https://goldenmorninglcd.com/tft-display/3.5-inch-320x480-st7365p-g5-gmt035-03-t350c9-c40-03-v2/). It belongs to GoldenMorning. It names the ST7365P as the driver chip since version 2 of the panel, while sellers call it ST7796. The manuals of the two chips list the same parallel write timing and almost the same commands, so the same driver code is expected to work. That still has to be tried on the real panel.

## Pin use

Taken from the schematic. All signals are 3.3 V.

### Microcontroller (U1, RP2350B)

| GPIO | Signal | Direction | Use |
|---|---|---|---|
| GP0–GP7 | LCD_DB0–LCD_DB7 | Out | Screen data, 8-bit parallel bus |
| GP8 | LCD_WR | Out | Screen write strobe |
| GP9 | LCD_DC | Out | Screen command or data |
| GP10–GP19 | CH1_D9–CH1_D0 | In | Channel 1 converter data, highest bit on GP10 |
| GP20–GP29 | CH2_D9–CH2_D0 | In | Channel 2 converter data, highest bit on GP20 |
| GP30–GP37 | DAC_D0–DAC_D7 | Out | Signal generator data |
| GP38 | DAC_CLK | Out | Signal generator clock |
| GP39 | TRIG_SEL | Out | Trigger source: low = CH1, high = CH2 |
| GP40 | SDA | In/out | I²C data for U23 and U16 |
| GP41 | SCL | Out | I²C clock for U23 and U16 |
| GP42 | ENC_A | In | Knob, contact A |
| GP43 | ADC_CLK | Out | Clock for both converters |
| GP44 | TRIG | In | Trigger comparator |
| GP45 | VBAT_SNS | Analog in | Half of the battery voltage |
| GP46 | ENC_B | In | Knob, contact B |
| GP47 | – | – | Not connected |

47 of the 48 GPIO pins are in use. The screen data sits on GP0–GP7 in this order because the 8-bit bus for this chip in the Arduino_GFX library expects it there.

The three converters are ordered so that their tracks cross as little as possible. This is why the channel data runs backwards, from D9 down to D0. The PIO can reverse the bits while it reads, so this costs no processor time. One PIO block reaches either GP0–GP31 or GP16–GP47: both channels can be read in a single step by one block, while the converter clock on GP43 comes from a second block that is started together with it.

Other pins: USB D+ and D− go to the USB-C port, the six QSPI pins go to the flash chip U7, and the BOOT button pulls the flash select line low. RUN, SWDIO and SWCLK are not connected.

### Port expander (U23, MCP23017)

I²C address 0x20. All 16 pins are in use.

| Pin | Port | Signal | Direction | Use |
|---|---|---|---|---|
| 21 | GPA0 | KEY_RUN | In | RUN key |
| 22 | GPA1 | KEY_AUTO | In | AUTO key and its light |
| 23 | GPA2 | KEY_MODE | In | MODE key and its light |
| 24 | GPA3 | KEY_TRIG | In | TRIG key and its light |
| 25 | GPA4 | KEY_CH1 | In | CH1 key |
| 26 | GPA5 | KEY_CH2 | In | CH2 key |
| 27 | GPA6 | ENC_SW | In | Knob push |
| 28 | GPA7 | CH2_DC | Out | Channel 2 coupling: low = DC, high = AC |
| 1 | GPB0 | LED_CH1 | Out | CH1 light, low = on |
| 2 | GPB1 | CH1_GA | Out | Channel 1 gain, switch A |
| 3 | GPB2 | CH1_GB | Out | Channel 1 gain, switch B |
| 4 | GPB3 | LED_CH2 | Out | CH2 light, low = on |
| 5 | GPB4 | CH2_GA | Out | Channel 2 gain, switch A |
| 6 | GPB5 | CH2_GB | Out | Channel 2 gain, switch B |
| 7 | GPB6 | LED_RUN | Out | RUN light, low = on |
| 8 | GPB7 | CH1_DC | Out | Channel 1 coupling: low = DC, high = AC |

The keys and the knob push connect to ground, so the firmware has to switch on the pull-ups inside the expander. The AUTO, MODE and TRIG keys share one wire each with their light: pressing the key lights it directly.

The second chip on the I²C bus is U16, an MCP4728 that sets the position of both channels, the trigger level and the generator amplitude.

## Power supplies

Two sources feed the scope: USB-C (5 V) and one lithium battery cell. While USB is plugged in, the scope runs from USB and the battery charges. The voltages below are design values and have not been measured yet.

```mermaid
flowchart LR
  USB["USB-C, 5 V"] --> U2["U2 TP4056<br>charger"] --> BAT["Battery<br>3.0–4.2 V"]
  USB -- D3 --> SW["SW2<br>power slider"]
  BAT -- Q2 --> SW
  SW --> U4["U4 MT3608<br>+5 V"]
  U4 --> U3["U3 AMS1117<br>+3V3 digital"]
  U4 --> U5["U5 AMS1117<br>+3V3A analog"]
  U4 --> L4["L4 filter<br>+5VA"]
  U4 --> U6["U6 TPS60400<br>−5VA"]
  U3 --> U1["RP2350B, own converter<br>1.1 V core"]
```

| Net | Voltage | Made by | Used for |
|---|---|---|---|
| VCHG | 5 V | USB-C connector J2 | Charger U2, charging light, and the whole scope while USB is plugged in |
| VBAT | 3.0–4.2 V | Battery, charged by U2 (TP4056) at about 0.6 A | The scope without USB, battery level measurement |
| VSYS | USB minus the drop across D3, or the battery voltage | D3 and Q2, which pick the source | Input of the power switch |
| VSW | Same as VSYS while switched on | Power slider SW2, which carries the whole supply current (rated 1 A) | Boost converter U4 |
| +5V | About 5.1 V | U4 (MT3608 boost converter) with L2 and D7 | U3, U5 and U6, screen backlight (about 90 mA), lights of CH2, AUTO, MODE and TRIG |
| +5VA | About 5.1 V | +5V through the filter L4 | Positive supply of the amplifiers U10, U12 and U19 |
| −5VA | About −5 V | U6 (TPS60400 charge pump) with the filter L3 | Negative supply of the amplifiers and of the gain switches U11 and U13, so that they can handle signals below 0 V |
| +3V3 | 3.3 V | U3 (AMS1117-3.3) | Microcontroller U1, flash U7, port expander U23, screen logic, digital side of the converters U14, U15 and U18, coupling switches K1 and K2, lights of CH1 and RUN |
| +3V3A | 3.3 V | U5 (AMS1117-3.3) | Analog side of the converters U14, U15 and U18, gain switches U11 and U13, U16, trigger comparator U17, input protection |
| +1V1 | 1.1 V | Converter inside the RP2350B with L5 | Core of the microcontroller |

There are two 3.3 V supplies so that the fast switching of the microcontroller adds less noise to the measurement.

## Power slider and charging light

| Power slider | Charging light |
|---|---|
| <img src="images/switch.png" width="330" alt="Close-up of the ribbed orange power slider in a rounded opening on the left side"> | <img src="images/light.png" width="470" alt="The small light above the screen, shown in several colours"> |

The slider is a printed cap that moves a small surface-mount switch behind the case wall. A lip on the inside keeps the cap in place and hides the opening. The light is one RGB LED behind a clear insert in the front of the case.

## Two-piece case

<img src="images/open.png" width="560" alt="Exploded view from the back: the front shell with the circuit board and battery, then the back cover, four hex socket screws and four round rubber feet">

The front and the side walls are one printed piece, and the back cover is the other. Four M2.5 × 6 mm hex socket button head screws go through the cover into brass threaded inserts in the front piece. Each screw is hidden under a 7 mm rubber foot that sits in a shallow recess, so peel off the feet to open the case.

The slots for the BNC connectors, the USB-C port and the knob shaft are open toward the back, and the cover closes them. The screen goes in first, tilted, then the power slider. The finished circuit board goes in at a slight angle, right side first, while the screen ribbon is guided through its slot, and the ribbon is plugged in from the back. The battery goes in last. Posts on the cover press on the back of the board, and a strip of foam is needed between the board and the screen.

## CAD files

| Front | Back |
|---|---|
| <img src="images/cad_front.png" width="400" alt="CAD model from the front: beige case, three BNC connectors on top, orange knob at the top right, low CH1 and CH2 keys above four square keys"> | <img src="images/cad_back.png" width="400" alt="CAD model from the back: plain cover with four round rubber feet, and the power slider, USB-C opening and BOOT pinhole on the side"> |

The `cad` folder holds the case and all other parts, drawn in SolidWorks 2024. Open `cad/Handheld_scope.SLDASM` for the whole device.

| Folder | Content |
|---|---|
| `cad/print` | STL and STEP files of the 12 printed parts, in millimetres |
| `cad/parts` | The same 12 parts as SolidWorks files |
| `cad/bought` | Screws, threaded inserts, rubber feet, screen and battery |
| `cad/pcb` | The circuit board and its components, exported from JLCEDA |

Overlaps were checked in the CAD model, also with the keys, the slider and the knob moved and while the board, the screen and the cover go in. Nothing has been printed yet.

**Do not print the back cover yet.** The battery now planned is the FLY.984065 (3.7 V, 3000 mAh, LCSC C5358465, 65 × 40 × 9.8 mm, with a two-pin plug). The model in the CAD files is still an older guess of 60 × 40 × 6 mm, and the four corner ribs that hold it are too close together for the new battery. By the drawings about 67.5 mm of length is free, so it is a tight fit. The ribs will move once the real battery has been measured.

The USB-C socket now reaches the outside of the case, so the plastic body of the plug stays outside.

## Machine assembly and hand soldering

The order is for five boards. JLCPCB mounts parts on two of them, on the back only, and the other three come bare. Of the 253 parts on a board, the machine places 219 and 34 are soldered by hand.

| | Mounted by JLCPCB | Soldered by hand |
|---|---|---|
| Back | 219 parts, 56 types | 12 parts, 9 types |
| Front | None | 22 parts, 11 types |
| **Total** | **219 parts, 56 types** | **34 parts, 20 types** |

### Mounted by JLCPCB

All on the back. The part numbers are in the [parts lists](#parts-by-jlcpcb-library) below.

| Group | Ref |
|---|---|
| Microcontroller with crystal and coil | U1, X1, L5 |
| Converters | U14, U15, U16, U18 |
| Trigger comparator | U17 |
| Power supplies | U2–U6, Q2, D3, D7, D8, L3, L4 |
| Input protection | D9–D12 |
| Connectors | J2 (USB-C), J7 (screen) |
| Resistors and capacitors | All 194 |

### Soldered by hand

| Side | Ref | Part | Why it was left out |
|---|---|---|---|
| Back | J4–J6 | BNC connectors | Through-hole |
| Back | SW9 | Knob encoder | Through-hole |
| Back | SW1 | BOOT button | Through-hole |
| Back | SW2 | Power slider switch | Not possible in JLCPCB's economic assembly, large pads |
| Back | J1 | Battery connector | Large pads |
| Back | F1 | Resettable fuse, 1206 | Large pads |
| Back | L2 | Inductor for the boost converter | Large pads |
| Back | CT1, CT2 | Trimmers for the input dividers | Large pads |
| Back | U23 | Port expander, 28 pins | Wide pin spacing, 1.27 mm |
| Front | U7 | Flash memory | Front side is not machine assembled |
| Front | U10, U12, U19 | Amplifiers | Same |
| Front | U11, U13 | Analog switches | Same |
| Front | K1, K2 | Coupling switches | Same |
| Front | SW3–SW8 | The six keys | Same |
| Front | D14–D19 | Key lights | Same |
| Front | D5 | Charging light | Same |
| Front | D13 | Surge protection, optional | Same |

A board does nothing useful straight from the factory: without SW2 and L2 there is no 5 V supply, and without U7 there is no memory for the firmware.

## Parts by JLCPCB library

JLCPCB charges a fee for every *extended* part type it has to load, 20 yuan per type and order at the time of writing, and none for *basic* parts. The classes below come from the part data in the schematic (December 2026) and can change. The C numbers are LCSC part numbers.

### Extended library: 32 part types

The front is the side with the screen and the keys. The sides come from the board layout. No part type is used on both sides.

#### Front of the board

10 part types.

| Ref | Part | Use | LCSC |
|---|---|---|---|
| U10, U12, U19 | OPA2810IDR | Amplifiers for both channels and the generator | C1849413 |
| U11, U13 | 74HC4053D | Gain and trigger source switches | C5647 |
| K1, K2 | TLP172GM | AC/DC coupling switches | C261926 |
| D13 | SMAJ5.0CA | Surge protection at the generator output, optional | C908809 |
| D5 | S4-3528RGBTA-A | Charging light | C2827321 |
| D14 | XL-3216UYC, yellow | CH1 light | C965824 |
| D15 | XL-3216UBC, blue | CH2 light | C965827 |
| D16 | XL-3216UOC, orange | RUN light | C965823 |
| D17–D19 | NCD1206W1, white | AUTO, MODE and TRIG lights | C130718 |
| SW3–SW8 | SKPMAPE010 | The six keys | C110292 |

#### Back of the board

22 part types. A ✅ under *By hand* marks the 9 types that were left out of the JLCPCB assembly. They are easy to solder with an iron: through-hole parts, or parts with large pads that stay visible. This saves about 180 yuan in fees. The other 13 are mounted by JLCPCB.

| Ref | Part | Use | LCSC | By hand |
|---|---|---|---|:---:|
| **J4–J6** | **KH-BNC50-3511** | BNC connectors | C2837587 | ✅ |
| **SW1** | **TC-6615-5-260G** | BOOT button | C2845270 | ✅ |
| **SW9** | **ED08905M-FE13C7.3-C10-2053** | Knob encoder with push switch | C42414315 | ✅ |
| **J1** | **WAFER-PH2.0-2PWB** | Battery connector | C3029440 | ✅ |
| **SW2** | **MK-12C02-G015** | Power switch, rated 1 A at 6 V | C2911519 | ✅ |
| **F1** | **SMD1206P010TF, 100 mA** | Resettable fuse at the generator output | C20981 | ✅ |
| **L2** | **FXL0420-4R7-M, 4.7 µH** | Inductor for the boost converter | C167208 | ✅ |
| **CT1, CT2** | **STC3MA06-T1, 2–6 pF** | Trimmers for the input dividers | C22468120 | ✅ |
| **U23** | **MCP23017-E/SO** | Port expander for keys, lights and analog switches | C47023 | ✅ |
| D10, D12 | BAT54S | Protects the converter inputs | C47546 | |
| U1 | RP2350B | Microcontroller | C42415655 | |
| X1 | ABM8-272-T3, 12 MHz | Crystal for the microcontroller | C20625731 | |
| L5 | AOTA-B201610S3R3-101-T, 3.3 µH | Inductor for the 1.1 V core supply | C42411119 | |
| U14, U15 | MS9280 | 10-bit converter, one per channel | C1509021 | |
| U18 | MS9708 | 8-bit converter of the signal generator | C1509022 | |
| U16 | MCP4728 | Sets channel position, trigger level and generator amplitude | C478093 | |
| U17 | TLV3201 | Trigger comparator | C105188 | |
| U2 | TP4056 | Battery charger | C16581 | |
| U4 | MT3608 | 5 V boost converter | C84817 | |
| U6 | TPS60400 | Makes −5 V | C9839 | |
| J2 | GT-USB-7004B | USB-C connector | C5368946 | |
| J7 | FPC-05FB-40PH20 | 40-pin screen socket | C2856837 | |

The order was charged the fee for 12 of these 13 types. The free one is most likely the TP4056, which is listed as a *preferred* extended part.

### Basic library

| Ref | Part | Use | LCSC |
|---|---|---|---|
| U3, U5 | AMS1117-3.3 | Both 3.3 V regulators | C6186 |
| U7 | W25Q128JVSIQ, 16 MB | Flash memory | C97521 |
| D3, D7, D8 | SS34 | Schottky diodes in the power supplies | C8678 |
| D9, D11 | BAV99 | Input protection | C2500 |
| L3, L4 | GZ2012D601TF, 600 Ω | Ferrite beads that filter +5 V and −5 V | C1017 |
| Q2 | AO3401A | Power path transistor | C15127 |

The part data in the schematic gives no class for the AO3401A. A [public copy of the JLCPCB list](https://cdfer.github.io/jlcpcb-parts-database/) has it as basic.

All other resistors and capacitors are basic too: 194 parts of 38 types.

<details>
<summary>Resistors and capacitors from the basic library</summary>

| Value | Size | Ref | LCSC |
|---|---|---|---|
| 20 Ω | 1206 | R705 | C17955 |
| 22 Ω | 0402 | R20, R21 | C25092 |
| 33 Ω | 0402 | R22, R118, R218, R501, R551 | C25105 |
| 47 Ω | 0805 | R612 | C17714 |
| 100 Ω | 0402 | R604, R605 | C25076 |
| 200 Ω | 0402 | R107, R117, R207, R217 | C25087 |
| 220 Ω | 0402 | R809, R811 | C25091 |
| 390 Ω | 0603 | R810, R812–R814 | C23151 |
| 470 Ω | 0402 | R105, R205 | C25117 |
| 510 Ω | 0402 | R109, R113, R114, R119, R209, R213, R214, R219 | C25123 |
| 1 kΩ | 0402 | R6, R7, R18, R19, R104, R110, R204, R210, R581, R603, R606, R608, R610, R611, R702–R704 | C11702 |
| 1.5 kΩ | 0402 | R116, R216 | C25867 |
| 1.8 kΩ | 0603 | R106, R206, R602 | C4177 |
| 2 kΩ | 0402 | R5, R108, R208 | C4109 |
| 2.2 kΩ | 0402 | R1, R2 | C25879 |
| 3.3 kΩ | 0402 | R607, R609 | C25890 |
| 4.7 kΩ | 0402 | R115, R215, R601 | C25900 |
| 5.1 kΩ | 0402 | R16, R17 | C25905 |
| 10 kΩ | 0402 | R9, R15, R701 | C25744 |
| 75 kΩ | 0603 | R14 | C23242 |
| 100 kΩ | 0402 | R3, R4, R103, R111, R112, R203, R211, R212, R801 | C25741 |
| 300 kΩ | 0603 | R101, R102, R120, R201, R202, R220 | C23024 |
| 10 pF | 0402 | C110, C210 | C32949 |
| 10 pF | 0603 | C102, C202 | C1634 |
| 20 pF | 0603 | C114, C214 | C1648 |
| 100 pF | 0603 | C103, C203 | C14858 |
| 15 pF | 0402 | C47, C48 | C1548 |
| 22 pF | 0402 | C113, C213, C612 | C1555 |
| 47 pF | 0402 | C611 | C1567 |
| 330 pF | 0603 | C607, C608 | C1664 |
| 100 nF | 0402 | C3, C4, C13, C17, C19, C22, C27, C29, C30, C35–C46, C105, C107–C109, C111, C205, C207–C209, C211, C502, C503, C505–C507, C509, C552, C553, C555–C557, C559, C582–C584, C601–C603, C605, C606, C609, C610, C704, C706, C801 | C1525 |
| 100 nF | 0805 | C101, C201 | C28233 |
| 1 µF | 0402 | C504, C554, C581 | C52923 |
| 1 µF | 0603 | C23–C25 | C15849 |
| 4.7 µF | 0603 | C31–C34 | C19666 |
| 10 µF | 0603 | C2, C6, C18, C21, C26, C28, C104, C106, C112, C204, C206, C212, C501, C508, C551, C558, C604, C705 | C19702 |
| 10 µF | 0805 | C5 | C15850 |
| 22 µF | 0805 | C1, C8, C11, C14–C16, C20 | C45783 |

</details>

## Try the 3D mock-up

Download this repo and open `scope_3d.html` in a browser. You can rotate the model, open the back cover, look inside, see how the screen ribbon runs, move the power slider, step through the charging light colours, click the keys to see their lights, and roll or press the knob. It needs an internet connection to load three.js.

## Check that the parts fit

```
python layout_check.py
```

The script treats every part as a box and lists any overlaps and the smallest gaps. It also checks that the screen, the board and the back cover can be put in from the back. It needs only Python 3. The screen size comes from its datasheet, with 2.8 mm allowed for the thickness instead of 2.45 mm because the real panel measured 2.7 to 2.8 mm with a ruler. The board parts are placed as on the finished layout. The battery size comes from its datasheet.

## Safety

**Not for mains voltage.** The inputs are not isolated: both channels share one ground, and that ground is connected to your computer whenever USB is plugged in.

## Next steps

- [x] Case concept and part placement
- [x] Parts list
- [x] Identify the screen and get its datasheet
- [ ] Check the screen pins with a multimeter and light it up
- [ ] Measure the BNC connectors and the battery
- [x] Schematic
- [x] Part placement on the circuit board
- [x] Tracks on the circuit board
- [x] Ground area on the circuit board
- [x] CAD model of the case and print files
- [x] Order the circuit board
- [ ] Solder the remaining 34 parts by hand and measure the supplies at the test points
- [ ] Fit the back cover to the real battery
- [ ] Print the case and try it with the real parts
- [ ] Firmware
- [ ] Test against a bench oscilloscope
