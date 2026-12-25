"""Pan/tilt limits and clamping shared by the Pi agent and the PC simulator."""

from __future__ import annotations

from dataclasses import dataclass

PAN_MIN = 0.0
PAN_MAX = 180.0
TILT_MIN = 0.0
TILT_MAX = 90.0
PAN_HOME = 90.0
TILT_HOME = 45.0


def clamp(value: float, low: float, high: float) -> float:
    return max(low, min(high, value))


@dataclass
class GimbalPose:
    pan: float = PAN_HOME
    tilt: float = TILT_HOME

    def as_dict(self) -> dict[str, float]:
        return {"pan": round(self.pan, 1), "tilt": round(self.tilt, 1)}


def apply_gimbal_command(pose: GimbalPose, payload: dict) -> GimbalPose:
    pan = pose.pan if "pan" not in payload else float(payload["pan"])
    tilt = pose.tilt if "tilt" not in payload else float(payload["tilt"])
    return GimbalPose(
        pan=clamp(pan, PAN_MIN, PAN_MAX),
        tilt=clamp(tilt, TILT_MIN, TILT_MAX),
    )
