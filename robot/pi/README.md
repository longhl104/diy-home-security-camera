# Raspberry Pi agent

Runs on Raspberry Pi OS Lite (64-bit).

## Intended modules

- `camera.py` — Camera Module 3, H.264
- `gimbal.py` — pan/tilt commands (local servos in Slice 1; later forward to ESP32)
- `serial_link.py` — JSON lines to ESP32
- `iot.py` — AWS IoT MQTT
- `kvs.py` — Kinesis Video Streams producer
- `main.py` — bring-up loop

## While waiting for parts (PC simulator)

No Pi, camera, or servos required. From this folder:

```powershell
$env:PYTHONPATH = "src"
python -m homecam.simulate
```

Open http://127.0.0.1:8080/ . Allow the webcam if the browser asks. If there is no webcam, the page draws a synthetic room. Pan 0–180°, tilt 0–90°. Commands use the same JSON as MQTT `cmd/gimbal`.

## Slice 1 bring-up (when the Pi arrives)

```bash
sudo apt update
sudo apt install -y python3-picamera2 python3-venv
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
libcamera-hello
```

Copy `config/device.example.yaml` to `config/device.yaml` and edit. Do not commit the real file.
