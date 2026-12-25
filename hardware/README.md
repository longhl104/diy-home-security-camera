# Hardware

Mechanical work is incremental.

## v1 pan-tilt

Mount the Camera Module 3 on a cheap 2-axis bracket. Keep the ribbon loose. This is Slice 1.

## v2 360 pan

Put a slip ring on the yaw axis. Camera and tilt servo sit on the rotating head. Pi and battery stay on the chassis. See `docs/wiring.md`.

## Chassis

Use the 2WD kit deck. Stack:

1. motors / battery low
2. ESP32 + TB6612
3. Pi 4
4. pan head on top

Keep the caster free. Leave front space for ultrasonics and later dock contacts.

## Dock

A low tray the robot can drive onto. Two spring contacts on the robot belly or rear. IR LEDs on the dock face, left and right, 38kHz later. Print or build only after the robot can drive.
