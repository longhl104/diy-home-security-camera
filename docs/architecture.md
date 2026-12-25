# Architecture

Two computers on the robot, one phone app, AWS in the middle.

```
 Android app
     |  Cognito login
     |  KVS WebRTC / HLS playback
     |  IoT MQTT commands
     v
 AWS (IoT Core, Kinesis Video Streams, Cognito, S3, Lambda)
     ^
     |  Wi-Fi
 Raspberry Pi 4 1GB ---- CSI Camera Module 3
     |  USB serial JSON lines
 ESP32 ---- TB6612 motors, servos/stepper, ultrasonics, IR, charge detect
     |
 2S battery <---- spring contacts <---- dock (IR beacon + 8.4V charger)
```

## Why two brains

| Board | Owns | Why |
| --- | --- | --- |
| Raspberry Pi 4 1GB | Camera, H.264, AWS IoT, Kinesis producer, high-level “go dock” | Linux + hardware video encode |
| ESP32 | PWM motors, pan/tilt, sensor loop, bumper/cliff stop, dock contact detect | Real-time and cheap; if Linux stalls, motors still stop |

The Pi never bit-bangs motor PWM. The ESP32 never talks to AWS.

## 360° look-around

Requested feature: camera movement of exactly or almost 360°.

1. **v1 (almost):** pan ~180°, tilt ~90°. Robot can spin in place. Combined coverage is a full circle.
2. **v2 (true pan):** slip ring + encoder + stepper or continuous servo. Camera yaw 0–360° without twisting cable.

Tilt stays ~90°. A full spherical 360 camera is a different (and more expensive) product.

## Live view and remote control

**On home Wi-Fi (Phase 1 software):** Pi serves a low-latency stream; Android app drives pan and, later, wheels.

**Away from home:**

- Live video: **Kinesis Video Streams WebRTC** (lower latency than HLS). HLS is the fallback for recorded playback.
- Commands: **AWS IoT Core MQTT** (`drive`, `gimbal`, `dock`, `record`).
- Login: **Amazon Cognito**. No open RTSP port on the home router.

## Cloud recording window

Kinesis Video Streams retention is the time range. Start with **24 hours**, then 7 days if the bill is fine.

Default policy to save battery and AWS cost:

- live stream only while the app is open
- record to KVS on motion or on a schedule
- optional 24/7 record later

See [aws.md](aws.md).

## Self-docking (no lidar)

Affordable homing, same idea as a cheap robot vacuum:

1. Battery low or user taps Dock.
2. Robot searches for the dock **38kHz IR beacon**.
3. Left/right IR difference steers toward the dock.
4. Bump or charge-contact voltage confirms seat.
5. Charger enables; robot reports `docked`.

This works in one floor/room first. Multi-room mapping is a later upgrade, not a first purchase.

## Software split

| Folder | Runtime |
| --- | --- |
| `robot/pi` | Raspberry Pi OS Lite, Python, `picamera2` / GStreamer |
| `firmware/esp32` | PlatformIO, Arduino framework |
| `android` | Kotlin, Jetpack Compose |
| `cloud` | AWS IoT policy, KVS stream, Cognito app client |

Serial link: newline-delimited JSON at 115200 baud. Topic names: [../cloud/mqtt-topics.md](../cloud/mqtt-topics.md).

## Power budget (rough)

- Pi 4 1GB + camera + Wi-Fi: about 3–5 W
- Motors while driving: several extra watts, peaks higher
- 2× 3000–3500 mAh 18650 in series: roughly 22–25 Wh

Expect a few hours of mixed idle/patrol, less if you stream constantly. Dock often. That is why self-charging is in the plan.
