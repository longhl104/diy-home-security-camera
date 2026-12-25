# AWS plan

Use AWS for identity, commands, live video, and the stored time range. Keep always-on servers off the bill: no EC2 for v1.

## Services

| Service | Use |
| --- | --- |
| **Amazon Cognito** | Android sign-in |
| **AWS IoT Core** | Device certificate, MQTT commands and telemetry |
| **Amazon Kinesis Video Streams** | Ingest live H.264, WebRTC live view, retention window |
| **Amazon S3** | Exported clips, later snapshots |
| **AWS Lambda** | Retention helpers, motion event fan-out |
| **Amazon SNS** | Push/email alerts later |
| **Amazon CloudWatch** | Device and Lambda logs |
| **IAM** | Least-privilege roles for Pi, app, Lambda |

KVS **data retention hours** is the stored time range. Start at 24. Increase after you see a real bill.

## Stream settings (start here)

- 1280×720, H.264, 15 fps, ~1–1.5 Mbps
- Audio off for v1
- Record on motion or while the app is open
- Live view: KVS WebRTC, HLS for recordings

## Cost sketch (us-east-1 list prices, one camera)

Kinesis Video Streams, approximate:

- ingest $0.0085 / GB
- consume $0.0085 / GB ($0.0119 / GB for HLS)
- hot storage $0.023 / GB-month
- WebRTC: $0.03 per active signaling channel / month, plus TURN minutes if the peer-to-peer path fails

**Motion / on-demand, ~1 hour recorded per day at 1.5 Mbps**

- ~0.7 GB/day → ~20 GB/month ingest ≈ **$0.20**
- 24h retention keeps storage tiny
- watching is extra consume + possible internet egress

**24/7 record at 1.5 Mbps**

- ~16 GB/day → ~480 GB/month ingest ≈ **$4**
- 7-day hot storage ~110 GB-month ≈ **$2.60**
- phone playback and egress can exceed ingest if you watch a lot

Cognito, IoT MQTT, Lambda, and CloudWatch for one device are usually cents to a few dollars unless you leave debug logs on high volume.

Internet egress from AWS to the phone is the sneaky cost. Prefer WebRTC direct/peer paths; expect TURN relay on some mobile networks.

Check current prices before you enable 24/7 recording: [Kinesis Video Streams pricing](https://aws.amazon.com/kinesis/video-streams/pricing/).

## Security rules

- Pi authenticates with an IoT device certificate, not a root access key
- Android uses Cognito; the app never ships AWS secret keys
- IoT policy: this device may publish its telemetry and subscribe to its own command topic only
- KVS producer role: put media on one stream
- Rotate certs if the SD card image is copied
- Do not commit `.pem`, `.env`, or `config/device.yaml`

## Setup order (later slice)

1. Create AWS account, set a billing alarm
2. Cognito user pool + Android app client
3. IoT thing `homecam-01`, cert, policy
4. KVS stream `homecam-01` with 24h retention
5. IAM role/policy for the Pi producer
6. Put non-secret IDs in `config/device.yaml`; keep keys and certs off git
