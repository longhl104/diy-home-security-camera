# ESP32 firmware

PlatformIO project for drive, sensors, gimbal (after Slice 6), and dock detect.

## Bring-up

1. Install PlatformIO
2. Open this folder
3. Flash an ESP32 DevKit
4. Serial monitor 115200

Slice 6 starts with a serial command: `{"cmd":"drive","l":0.3,"r":0.3}` and a stop if ultrasonics are close.

`platformio.ini` is ready for a DevKit. Source lands in `src/` when we start that slice.
