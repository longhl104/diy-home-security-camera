# Wiring notes

These are pin **roles**, not a frozen pin map. Lock the map when Slice 1 and Slice 6 start.

## Phase 1 — Pi only

- Camera Module 3 → Pi 4 CSI (blue side of the ribbon toward the Ethernet/USB on Pi 4; confirm against the Pi 4 docs)
- Pan servo signal → a Pi PWM-capable GPIO, servo **5V from a separate 5V rail**, common GND
- Tilt servo same
- Do not power two servos from the Pi 3.3V pin

USB PSU powers the Pi. Servos can share that 5V if the PSU is 3A and the cable is decent.

## Phase 3 — add ESP32

Pi USB → ESP32 USB for power + serial during bring-up. Later the ESP32 can be powered from the 5V buck.

Typical ESP32 roles:

| Function | Notes |
| --- | --- |
| UART TX/RX | To Pi USB-serial or Pi GPIO UART |
| TB6612 PWMA/AIN1/AIN2, PWMB/BIN1/BIN2, STBY | Motor driver |
| Pan / tilt PWM | Servos or stepper driver |
| HC-SR04 trig/echo | Echo is 5V; use a divider into ESP32 |
| Cliff IR | Analog or digital |
| Bumpers | INPUT_PULLUP |
| Charge detect | Voltage divider from dock contacts |
| IR receivers | 38kHz demodulated output |

TB6612 VM = battery/motor voltage. VCC = 3.3V logic. Common ground across Pi, ESP32, driver, buck.

## Phase 4 — power tree

```
Dock 8.4V current-limited
    → robot charge pads
    → 2S BMS
    → 2S pack
    → fuse + switch
    → TB6612 VM (motors)
    → 5V buck → Pi, ESP32, servos
```

Measure 5V at the Pi under camera load. Brownouts look like random reboots and SD corruption.

## Slip ring (Phase 2)

Route **only** the camera signals (and maybe servo tilt) through the slip ring. Do not put motor current through a cheap capsule ring. Keep a little service loop so the ribbon is never yanked at 0° or 360°.
