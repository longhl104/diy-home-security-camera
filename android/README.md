# Android app

Kotlin + Jetpack Compose. Not generated yet; Slice 2 creates the Android Studio project here.

## Screens (planned)

1. Sign in (Cognito) — after Slice 3; Slice 2 can be LAN-only
2. Live view
3. Pan/tilt pad, later drive joystick
4. Recordings for the cloud time range
5. Dock / battery status

## Rules

- No AWS secret keys in the APK
- Stream player talks to the Pi on LAN first, then KVS
- Package name reserved: `com.homecam.app`
