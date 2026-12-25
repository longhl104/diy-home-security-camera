# Shopping list

The builder is in **Australia**. Phase 1 prices below are **AUD including GST**, checked **24 Dec 2026**. Recheck stock at checkout. Later phases still use cheaper overseas modules when Australian shops do not stock them.

Buy the Raspberry Pi and camera from an **approved Australian reseller**: [Core Electronics](https://core-electronics.com.au/) or [Pi Australia](https://piaustralia.com.au/). Skip lidar, mecanum wheels, and ESP32-CAM as the main camera.

## Australia Phase 1 cart — buy this now

Pi 4 **1GB** is the original cheap board, but it is out of stock at Core Electronics, Pi Australia, and Pakronics. Start with the in-stock **Pi 4 2GB**. Same camera port, same 3A PSU, same software.

| Qty | Part | Where | AUD inc GST | Stock on 24 Dec 2026 |
| --- | --- | --- | --- | --- |
| 1 | [Raspberry Pi 4 Model B 2GB](https://core-electronics.com.au/raspberry-pi-4-model-b-2gb.html) | Core Electronics | 109.33 | In stock |
| 1 | [Camera Module 3 Standard](https://core-electronics.com.au/raspberry-pi-camera-3.html) | Core Electronics | 48.50 | In stock |
| 1 | [Official Pi 4 USB-C PSU 5.1V 3A](https://core-electronics.com.au/raspberry-pi-4-official-power-supply-usb-c-5v-15w-black.html) | Core Electronics | 12.05 | In stock |
| 1 | [SparkFun Pan/Tilt Kit with 2 servos](https://core-electronics.com.au/pan-tilt-bracket-kit-single-attachment.html) | Core Electronics | 22.35 | In stock |
| 1 | [Male-female jumper wires, 20cm, 40pcs](https://core-electronics.com.au/male-female-jumper-wire-40-20cm.html) | Core Electronics | 3.93 | In stock |
| 1 | SanDisk 32GB Ultra microSDHC | [Officeworks SD cards](https://www.officeworks.com.au/shop/officeworks/c/technology/hard-drives-data-storage/sd-cards) | 15.00 | Listed |
| | Core Electronics parts | | **196.16** | |
| | Core standard shipping | | **from 7.00** | |
| | **Phase 1 total** | | **about 218** | |

Camera Module 3 already includes the Pi 4 ribbon. Skip the Pi 4 4GB at $162.20. Skip Jaycar 9g servos at $11.95 each.

If you can wait for a Pi 4 1GB restock, [Core lists it at $64.88](https://core-electronics.com.au/raspberry-pi-4-model-b-1gb.html) and [Pakronics at $61.60](https://www.pakronics.com.au/products/raspberry-pi-4-model-b-1gb-rpi-sc0192). That drops Phase 1 by about $45. Do not import a 1GB board unless local restock stays empty and the overseas checkout total beats the local 2GB.

Christmas: some shops pause dispatch until January. Core still showed same-day dispatch on 24 Dec if ordered before 2PM AEST.

## Buy in this order

| Phase | What you can do after it | Approx. extra cost |
| --- | --- | --- |
| 1 | Desk camera, pan/tilt, later Android live view on LAN | AUD $218 start-now in Australia |
| 2 | True or near-360° pan | USD $12–20, often AliExpress |
| 3 | Drive around a room | USD $25–40, often AliExpress |
| 4 | Battery, dock, self-charge | USD $40–55 |
| **Full kit** | All requested features | Recheck when Phase 1 works |

Phase 1 is enough to start software. Mobility and docking can wait.

## Phase 1 — camera brain (buy now)

Use the Australia cart above. Original part reasons:

| Qty | Part | Why this one |
| --- | --- | --- |
| 1 | Raspberry Pi 4 Model B **1GB**, or **2GB** if 1GB is out of stock | Hardware H.264, CSI camera, Wi-Fi |
| 1 | Raspberry Pi Camera Module 3 **Standard** | 12MP, autofocus. Wide is optional |
| 1 | microSD 32GB | Pi OS Lite + local buffer |
| 1 | Official USB-C 5.1V 3A PSU | Required for Pi 4. Skip if you already have one |
| 1 | Pan-tilt kit with 2× 180° micro servos | Cheap first gimbal. Pan is ~180°, which plus robot spin is “almost 360” |
| 1 | Male-female jumper wires | Servo leads are female; Pi GPIO pins are male |

Optional Phase 1: small heatsink. Camera Module 3 already includes a 200mm ribbon that fits Pi 4.

**Cheaper but worse:** Pi Zero 2 W + Zero camera cable. 512MB RAM makes AWS streaming and the Android path harder. Prefer Pi 4.

**Do not use as the main brain:** ESP32-CAM kits. Fine for a toy stream, weak for security video, AWS, and docking.

## Phase 2 — 360° camera pan

Keep the Phase 1 tilt servo. Replace the pan axis.

| Qty | Part | Why this one | Est. USD |
| --- | --- | --- | --- |
| 1 | 28BYJ-48 stepper + ULN2003 driver **or** MG90S **360° continuous** servo | Stepper gives known angle. Continuous servo is cheaper but needs the encoder below. | 2–4 |
| 1 | 6-wire 12.5mm capsule slip ring | Lets the camera spin forever without twisting the ribbon/USB cable. | 3–6 |
| 1 | AS5600 magnetic encoder | Absolute pan angle for “go to 270°” and patrol sweeps. | 2 |
| 1 | Longer camera ribbon or slip-ring-friendly USB camera fallback | CSI ribbons do not like tight twist. A 15–30cm ribbon plus slip ring is the usual DIY fix. | 3–6 |
| | **Phase 2 total** | | **12–20** |

If the slip ring or ribbon routing becomes painful, stay on Phase 1 pan (~180°) and rotate the robot in place. That still covers a room.

## Phase 3 — move around the house

| Qty | Part | Why this one | Est. USD |
| --- | --- | --- | --- |
| 1 | 2WD robot chassis kit (2× TT motors, wheels, caster, deck) | Cheapest indoor base. Encoder motors (~$15–22) help docking later. | 8–15 |
| 1 | ESP32 DevKit | Real-time motors/sensors. Pi 4 stays on video and AWS. | 3–4 |
| 1 | TB6612FNG motor driver | Efficient, cheap, better than L298N. | 1–2 |
| 2–3 | HC-SR04 ultrasonic | Front/side obstacle stop | 2–4 |
| 2 | TCRT5000 or analog IR cliff sensors | Stop at stairs. Buy these if your home has steps. | 2 |
| 3 | Microswitch bumpers | Last-resort collision stop | 1–2 |
| 1 | MPU-6050 IMU (optional) | Helps heading hold; skip for v1 drive | 2 |
| 1 | Breadboard or protoboard + headers | Mount electronics | 4 |
| | **Phase 3 total** | | **25–40** |

A 2WD base can spin in place, which covers 360° look-around even before Phase 2.

## Phase 4 — battery and charging dock

| Qty | Part | Why this one | Est. USD |
| --- | --- | --- | --- |
| 2 | Name-brand 18650 cells (Samsung 30Q, Sony/Murata VTC6, Molicel). Buy from a reputable cell seller. | 2S pack. **Do not buy no-name “9900mAh” cells.** | 10–16 |
| 1 | 2×18650 holder | Pack | 1–2 |
| 1 | 2S balance BMS (~10A) | Over-charge / over-discharge / short protection | 1–3 |
| 1 | 5V 3A+ buck converter | Pi 4 needs a solid 5V rail | 2–3 |
| 1 | 2S CC/CV charger board **or** dock that outputs a current-limited 8.4V | Safe charging | 3–5 |
| 1 | INA219 | Battery voltage/current so the robot can decide to dock | 2 |
| 1 | Power switch + fuse holder + 18–22 AWG wire | Safety | 4 |
| 4 | Spring contacts or pogo pins | Robot and dock charge pads | 3–6 |
| 2 | 38kHz IR receivers (TSOP38238 or cheaper equivalent) | Find the dock beacon | 1–2 |
| 2–3 | IR LEDs + resistors | Dock beacon, left/right | 1 |
| 1 | 9–12V 2A DC adapter for the dock | Keep mains in a certified brick, not a homemade mains circuit | 8 |
| 1 | Scrap wood / 3D print / plastic box | Dock body | 0–5 |
| | **Phase 4 total** | | **40–55** |

Until Phase 4, run the Pi from the wall PSU and motors from a USB power bank.

## Tools (only if you do not already have them)

| Tool | Est. USD |
| --- | --- |
| Soldering iron + solder | 15–25 |
| Multimeter | 10–20 |
| Screwdrivers, side cutters | 8–15 |

A 3D printer is optional. Cardboard, standoffs, and zip ties are enough for the first chassis.

## What not to buy yet

- Raspberry Pi 5, unless Pi 4 boards stay unavailable and you accept a 27W PSU plus a Pi 5 camera cable
- Raspberry Pi 4 4GB or 8GB
- RPLidar / depth cameras
- Official HQ camera
- 4WD or mecanum kits
- Cloud cameras or a second SBC
- Cheap lithium packs from unknown sellers

## Where to shop

- **Pi + Camera Module 3:** Core Electronics or Pi Australia.
- **Phase 1 pan-tilt, PSU, jumpers:** Core Electronics, so the order ships once.
- **microSD:** Officeworks is cheaper than Core for a 32GB card.
- **ESP32, drivers, chassis, sensors, slip ring, BMS:** Australian maker shops if you want parts this week; AliExpress if you can wait and want the lowest module price.
- **18650 cells:** a known battery vendor, not a random marketplace listing.

Re-check prices at checkout. Shipping can exceed the cost of the small modules if you order them one at a time, so batch Phase 1, then batch Phases 2–4.
