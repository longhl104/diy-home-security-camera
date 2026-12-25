# MQTT topics

Device id example: `homecam-01`.

| Topic | Direction | Payload |
| --- | --- | --- |
| `homecam/homecam-01/cmd/gimbal` | app → device | `{"pan": 90, "tilt": 20}` degrees |
| `homecam/homecam-01/cmd/drive` | app → device | `{"l": -1..1, "r": -1..1}` |
| `homecam/homecam-01/cmd/dock` | app → device | `{"action": "start"}` |
| `homecam/homecam-01/cmd/record` | app → device | `{"enabled": true}` |
| `homecam/homecam-01/state` | device → app | `{"mode":"idle","battery_v":7.6,"docked":false}` |
| `homecam/homecam-01/telemetry` | device → app | sensors, pan angle, errors |

QoS 1 for commands. Device publishes state on change and every few seconds while awake.
