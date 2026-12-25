# Safety

This project mixes mains adapters, lithium cells, and a robot that can drive off a step.

## Lithium cells

- Use matched name-brand 18650 cells and a **2S BMS**
- Never charge a bare cell without a proper CC/CV charger
- Stop using any cell that is dented, hot, swollen, or unknown
- Do not buy “high capacity” no-name cells
- First power-up: current-limited bench supply or fused pack, watch temperature
- Charge on a non-flammable surface, not on a bed or sofa

## Dock

- Dock electronics stay **low-voltage DC**
- Mains stays inside a certified wall adapter
- Contacts should be recessed or only live when the robot is detected, so a coin or pet cannot short them easily
- Fuse the pack

## Robot in a home

- Fit cliff sensors if there are stairs
- Cap speed indoors
- Keep hair, curtains, and cables away from wheels
- Do not leave a driving robot unattended around toddlers until bump/cliff stops work

## Privacy

- This is a camera that can move through private rooms
- Use Cognito auth before any remote viewing
- Put a physical camera shutter or unplug when you want it off
- Cloud retention is a time window; set it on purpose (start at 24 hours)
