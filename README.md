# Handheld Scope

**A pocket-size two-channel oscilloscope with a built-in signal generator, a 3.5" screen and a roller knob set into the corner of the case.**

<img src="images/hero.png" width="720" alt="3D mock-up of a beige handheld oscilloscope. The screen shows a yellow sine wave and a blue square wave. Three BNC connectors stand on top, an orange knob lies on its side in a notch at the top right, six keys sit below it with CH1 lit yellow, CH2 lit blue and RUN lit orange, an orange power slider is on the left side, and a small charging light sits above the screen.">

> **Status: early design.** So far this repo has a 3D mock-up, a script that checks whether the parts fit, and a parts shortlist. The schematic, circuit board and firmware do not exist yet, and nothing has been built or measured. All performance figures below are design targets.

## Why

The goal is an oscilloscope small enough to hold in one hand that is still pleasant to use: a large screen, a real knob under the thumb, and a circuit board worth looking at.

## Planned features

- **Two channels**, 12-bit: 40 MSPS with one channel on, 20 MSPS each with both on
- **Signal generator** on its own BNC, up to about 1 MHz, plus a 1 kHz square wave for adjusting 10X probes
- **Four modes:** oscilloscope, FFT, voltmeter and signal generator
- **Roller knob:** roll it with your thumb, press it from the side
- **Two USB-C ports, both charge the battery:** one for firmware and waveform data, one for serial debugging
- **Firmware update by drag and drop:** hold a key while switching on, and the scope shows up as a USB drive
- **Key lights:** CH1 lights up yellow and CH2 blue while the channel is on, RUN lights up orange while the scope is running
- **Battery icon** on the screen
- **microSD card** for saving waveforms
- **Power slider** on the left side. The charger sits ahead of it, so the battery still charges while the scope is off
- **RGB charging light** above the screen: orange while charging, green when full, red for a charging fault. The charger chip drives it, so it also works while the scope is off

## Layout

| Front | Inside |
|---|---|
| <img src="images/front.png" width="400" alt="Front view with the screen on the left, six keys on the right and the knob above them"> | <img src="images/inside.png" width="400" alt="See-through view from the left showing the battery, circuit board, USB-C ports and screen"> |

| | |
|---|---|
| Case | 110 × 67 × 24 mm, 3D printed in two pieces (without the BNC connectors and feet) |
| Circuit board | 100 × 60 mm, with one corner cut away for the knob and a slot for the screen ribbon |
| Screen | Bare 3.5" panel, 84.9 × 55.4 mm, plugged straight into the circuit board |
| Front | Screen, charging light, keys: CH1, CH2, RUN, AUTO, MODE, TRIG |
| Top | CH1, CH2 and GEN BNC connectors |
| Left side | Power slider, USB-C for data, BOOT pinhole, USB-C for serial |
| Right side | Knob, microSD in a small finger recess |

The screen has no metal bezel. A thin rim of the printed case covers its edge instead, so in this design the glass sits only 0.8 mm below the surface.

<img src="images/knob.png" width="480" alt="Close-up of the orange knob lying on its side in the notch at the top right corner">

## Keys

<img src="images/keys.png" width="360" alt="Close-up of the six keys in two columns. CH1 is lit yellow, CH2 is lit blue and RUN is lit orange, while AUTO, MODE and TRIG are unlit.">

| Key | Press | Light |
|---|---|---|
| CH1 | Show only channel 1 | Yellow while channel 1 is on |
| CH2 | Show only channel 2 | Blue while channel 2 is on |
| CH1 + CH2 together | Show both channels | Yellow and blue |
| RUN | Start or stop | Orange while running |
| AUTO, MODE, TRIG | Automatic setup, change mode, trigger | A short white flash when pressed |

The menu opens with a press on the knob. The caps will be 3D printed in translucent plastic, with the names engraved and filled in black.

## Screen

The screen is a bare **GMT035-03** panel (full name T350C9-C40-03-V2) made by GoldenMorning: 3.5", 480 × 320, IPS according to its datasheet, no touch panel. It is sold on blue breakout boards labelled ST7796, and the panel can be taken off that board. The model name is printed on the ribbon.

<img src="images/ribbon.png" width="560" alt="Back view with the cover and battery removed. The gold screen ribbon comes through a slot in the circuit board and plugs into a white 40-pin socket next to the microcontroller.">

The ribbon folds behind the panel, comes through a slot in the circuit board and plugs into a 40-pin socket on the back, so it can be connected after the board is in place. The contacts then face the back cover.

| Pins | Signal | Use in this design |
|---|---|---|
| 1–4 | Touch panel | Not connected |
| 5, 16, 37 | GND | Ground |
| 6, 7 | VDDI, VDDA | 3.3 V |
| 8 | TE | Optional, for tear-free updates |
| 9 | CS | Ground |
| 10 | DC | Microcontroller |
| 11 | WR | Microcontroller |
| 12 | RD | 3.3 V |
| 13 | SPI data in | Not used, tied to ground |
| 14 | SPI data out | Not used, left open |
| 15 | RESET | Microcontroller |
| 17–32 | DB0–DB15 | Two fast 8-bit shift registers |
| 33 | Backlight + | Backlight driver, about 3.2 V and 120 mA |
| 34–36 | Backlight − | Backlight driver |
| 38, 39, 40 | IM0, IM1, IM2 | 0, 1, 0 for the 16-bit parallel bus |

The datasheet is in this repo: [datasheet/GMT035-03.pdf](datasheet/GMT035-03.pdf), copied from the [manufacturer's product page](https://goldenmorninglcd.com/tft-display/3.5-inch-320x480-st7365p-g5-gmt035-03-t350c9-c40-03-v2/). It belongs to GoldenMorning. It names the ST7365P as the driver chip since version 2 of the panel, while sellers call it ST7796. The manuals of the two chips list the same 16-bit write timing and almost the same commands, so the same driver code is expected to work. That still has to be tried on the real panel.

## Power slider and charging light

| Power slider | Charging light: charging, full, fault |
|---|---|
| <img src="images/switch.png" width="330" alt="Close-up of the ribbed orange power slider in a rounded opening on the left side"> | <img src="images/light.png" width="470" alt="The small light above the screen, shown in orange, green and red"> |

The slider is a printed cap that moves a small surface-mount switch behind the case wall. A lip on the inside keeps the cap in place and hides the opening. The light is one RGB LED behind a clear insert in the front of the case.

## Two-piece case

<img src="images/open.png" width="560" alt="Exploded view from the back: the front shell with the circuit board and battery, then the back cover, four hex socket screws and four round rubber feet">

The front and the side walls are one printed piece, and the back cover is the other. Four M2.5 × 6 mm hex socket button head screws go through the cover into brass threaded inserts in the front piece. Each screw is hidden under a 7 mm rubber foot that sits in a shallow recess, so peel off the feet to open the case.

The slots for the BNC connectors and the knob shaft are open toward the back. The screen goes in first, tilted, then the power slider. The finished circuit board drops straight in while the screen ribbon is guided through its slot, and the ribbon is plugged in from the back. The battery goes in last. Posts on the cover press on the back of the board, and a strip of foam is needed between the board and the screen.

## Main parts

This is a shortlist and may still change. The C numbers are LCSC part numbers.

| Job | Part |
|---|---|
| Microcontroller | RP2354B |
| Analog-to-digital converter | 2 × AD9235BCPZ-40 (C653327), sharing one bus through 3 × SN74CBTLV3257PWR (C7637) |
| Signal generator | MS9708 8-bit DAC (C1509022) |
| Screen | GMT035-03 bare panel, 3.5", 480 × 320, ST7365P or ST7796 driver, without touch panel |
| Screen socket | X05A20H40G (C528055) or FPC-05FB-40PH20 (C2856837): 40 pins, 0.5 mm pitch, 2 mm high, contacts on both sides |
| Screen data | 2 fast 8-bit shift registers, part still to be chosen |
| Backlight driver | About 3.2 V and 120 mA, part still to be chosen |
| Knob | ALPS EC11E15244B2 encoder with push switch (C470754) |
| Battery charging | BQ25185DLHR (C19725033), LM66200DRLR to combine the two USB ports (C3235556) |
| USB to serial | CH343P (C2846043) |
| Keys and analog switches | TCA9535PWR (C130204) |
| Power switch | MSK12C02 slide switch, 50 mA (C431540). It only turns the main regulator on and off and does not carry the full current |
| Charging light | XL-1615RGBC-RF common-anode RGB LED, 1.6 × 1.5 mm (C965840), driven by the STAT1 and STAT2 pins of the charger |
| Connectors | BNC-KWE-6 (C20415789), TYPE-C-31-M-12 (C165948) |

## Try the 3D mock-up

Download this repo and open `scope_3d.html` in a browser. You can rotate the model, open the back cover, look inside, see how the screen ribbon runs, move the power slider, step through the charging light colours, click the keys to see their lights, and roll or press the knob. It needs an internet connection to load three.js.

## Check that the parts fit

```
python layout_check.py
```

The script treats every part as a box and lists any overlaps and the smallest gaps. It also checks that the screen, the board and the back cover can be put in from the back. It needs only Python 3. The screen size comes from its datasheet, with 2.8 mm allowed for the thickness instead of 2.45 mm because the real panel measured 2.7 to 2.8 mm with a ruler. Some other sizes, such as the battery, are still estimates.

## Safety

**Not for mains voltage.** The inputs are not isolated: both channels share one ground, and that ground is connected to your computer whenever USB is plugged in.

## Next steps

- [x] Case concept and part placement
- [x] Parts shortlist
- [x] Identify the screen and get its datasheet
- [ ] Check the screen pins with a multimeter and light it up
- [ ] Measure the BNC connectors and the battery
- [ ] Schematic
- [ ] Circuit board
- [ ] Printable case
- [ ] Firmware
- [ ] Test against a bench oscilloscope
