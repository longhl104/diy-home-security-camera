# Roadmap

Finish one slice before starting the next. Each slice should be demoable.

## Slice 0 — project setup (done)

- Repo, shopping list, architecture, safety notes
- No robot required

## Slice 1 — camera on the desk

**Buy:** Phase 1 parts  
**Build:** Pi OS Lite, Camera Module 3 preview, pan/tilt from a local web page or SSH  
**While waiting:** run the PC simulator in `robot/pi` (`python -m homecam.simulate`)  
**Done when:** you can pan/tilt and see live video on the same Wi-Fi

## Slice 2 — Android live view on LAN

**Build:** Kotlin app with stream player + pan/tilt pad  
**Done when:** phone can watch and aim the camera at home

## Slice 3 — AWS account wiring

**Build:** Cognito user, IoT thing + certs, KVS stream with 24h retention  
**Done when:** phone login works and a test MQTT command reaches the Pi  
**Docs:** [aws.md](aws.md)

## Slice 4 — remote live view + cloud time range

**Build:** KVS producer on the Pi, WebRTC or HLS in the app, playback of the last N hours  
**Done when:** you can watch from mobile data and scrub recent cloud video

## Slice 5 — 360° pan

**Buy:** Phase 2 parts  
**Done when:** camera yaw can move through a full circle, or you accept 180° pan + later robot spin

## Slice 6 — rolling chassis

**Buy:** Phase 3 parts  
**Build:** ESP32 drive firmware, Pi serial bridge, app joystick, ultrasonic/bumper stop  
**Done when:** you can drive the robot from the phone in one room

## Slice 7 — battery + manual dock charge

**Buy:** Phase 4 battery parts, skip IR homing first  
**Done when:** robot runs untethered and charges when you park it on the contacts

## Slice 8 — self-dock

**Build:** IR beacon on the dock, search/align/seat routine, auto-dock on low battery  
**Done when:** robot leaves the dock, drives, and returns to charge without being placed by hand

## Later, only if you want

- Motion alerts via SNS / Firebase
- Person detection on snapshots (Lambda or on-device)
- Multi-room waypoints
- Night vision (Camera Module 3 NoIR + IR LEDs)

## Suggested next session

Buy the Australia Phase 1 cart in `docs/shopping-list.md`. Then implement Slice 1: flash the Pi, verify the camera, and wire the pan-tilt servos.
