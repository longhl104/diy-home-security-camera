# DIY Home Security Camera

A mobile indoor camera robot you can finish in stages:

- almost or full **360° camera pan**
- **Android** live view and remote drive/pan control
- **self-docking** to a charging station
- **AWS** live streaming, command channel, and time-range cloud video

This repo is the project skeleton. Hardware buy-list, architecture, and the phased plan are in `docs/`. While Phase 1 parts ship, run the PC simulator in `robot/pi`. Hardware bring-up starts when the parts arrive.

## Start here

1. Read [docs/shopping-list.md](docs/shopping-list.md) and buy **Phase 1** only.
2. Read [docs/architecture.md](docs/architecture.md) for the dual-brain design (Pi + ESP32).
3. Follow [docs/roadmap.md](docs/roadmap.md). Do not buy the chassis, battery, or dock until Phase 1 streams video.
4. Follow [docs/safety.md](docs/safety.md) before any lithium-battery work.

## Layout

```
docs/                 shopping list, architecture, AWS, wiring, safety, roadmap
robot/pi/             Raspberry Pi camera + AWS agent (Python)
firmware/esp32/       motors, pan/tilt, sensors, dock detect (PlatformIO)
android/              Kotlin app notes and later Android Studio project
cloud/                AWS IoT, Kinesis Video Streams, Cognito, retention
hardware/             mechanical notes for pan head, chassis, dock
config/               example device config (no secrets)
```

## Recommended first purchase (Phase 1)

Buy in Australia. Current start-now kit: Raspberry Pi 4 Model B **2GB** (1GB is usually out of stock), Camera Module 3, 32GB microSD, official Pi 4 USB-C PSU, pan-tilt kit with servos. About **AUD $218** including Core Electronics shipping. Exact cart: [docs/shopping-list.md](docs/shopping-list.md).

## Cloud default

| Job | AWS service |
| --- | --- |
| Device identity and MQTT commands | AWS IoT Core |
| Live video + stored time range | Amazon Kinesis Video Streams |
| Phone login | Amazon Cognito |
| Clip export / later snapshots | Amazon S3 |
| Alerts and cleanup | AWS Lambda + Amazon SNS |
| Logs | Amazon CloudWatch |

Details and a cost sketch: [docs/aws.md](docs/aws.md).
