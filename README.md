# Handheld Scope

**A pocket-size two-channel oscilloscope with a built-in signal generator, a 3.5" screen and a roller knob set into the corner of the case.**

<img src="images/hero.png" width="720" alt="3D mock-up of a beige handheld oscilloscope. The screen shows a yellow sine wave and a blue square wave. Three BNC connectors stand on top, an orange knob lies on its side in a notch at the top right, and six keys sit below it.">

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
- **microSD card** for saving waveforms

## Layout

| Front | Inside |
|---|---|
| <img src="images/front.png" width="400" alt="Front view with the screen on the left, six keys on the right and the knob above them"> | <img src="images/inside.png" width="400" alt="See-through view from the left showing the battery, circuit board, USB-C ports and screen"> |

| | |
|---|---|
| Case | 108 × 66 × 24 mm, 3D printed (without the BNC connectors and feet) |
| Circuit board | 100 × 60 mm, with one corner cut away for the knob |
| Top | CH1, CH2 and GEN BNC connectors |
| Left side | USB-C for data, USB-C for serial, BOOT pinhole |
| Right side | Knob, microSD |
| Keys | RUN, AUTO, MODE, TRIG, MENU, CH |

The screen has no metal bezel. A thin rim of the printed case covers its edge instead, so in this design the glass sits only 0.8 mm below the surface.

<img src="images/knob.png" width="480" alt="Close-up of the orange knob lying on its side in the notch at the top right corner">

## Main parts

This is a shortlist and may still change. The C numbers are LCSC part numbers.

| Job | Part |
|---|---|
| Microcontroller | RP2354B |
| Analog-to-digital converter | 2 × AD9235BCPZ-40 (C653327), sharing one bus through 3 × SN74CBTLV3257PWR (C7637) |
| Signal generator | MS9708 8-bit DAC (C1509022) |
| Screen | ER-TFT035IPS-6, 3.5" IPS, 480 × 320, ILI9488, without touch panel |
| Screen connector | FPC-05F-50PH20, 50 pins, 0.5 mm (C2856813) |
| Knob | ALPS EC11E15244B2 encoder with push switch (C470754) |
| Battery charging | BQ25185DLHR (C19725033), LM66200DRLR to combine the two USB ports (C3235556) |
| USB to serial | CH343P (C2846043) |
| Key and switch control | TCA9535PWR (C130204) |
| Connectors | BNC-KWE-6 (C20415789), TYPE-C-31-M-12 (C165948) |

## Try the 3D mock-up

Download this repo and open `scope_3d.html` in a browser. You can rotate the model, look inside, and roll or press the knob. It needs an internet connection to load three.js.

## Check that the parts fit

```
python layout_check.py
```

The script treats every part as a box, then lists any overlaps and the smallest gaps. It needs only Python 3. The screen size comes from its datasheet, but some other sizes, such as the battery, are still estimates.

## Safety

**Not for mains voltage.** The inputs are not isolated: both channels share one ground, and that ground is connected to your computer whenever USB is plugged in.

## Next steps

- [x] Case concept and part placement
- [x] Parts shortlist
- [ ] Measure the real screen, BNC connectors and battery
- [ ] Schematic
- [ ] Circuit board
- [ ] Printable case
- [ ] Firmware
- [ ] Test against a bench oscilloscope
