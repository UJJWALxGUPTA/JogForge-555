# Bench testing and troubleshooting

## Before motor power

1. Check for solder shorts, especially +12 V to GND.
2. Confirm transistor pinout and diode stripe direction.
3. Confirm common GND: sensor blue wires, transistor emitters, NE555 pin 1, and DM542 `PUL-`.
4. Power the logic first and measure node voltages before connecting motor power.
5. Set DM542 current for the actual motor and start at low speed.

## Expected states

| State | DIR- | RESET | NE555 pulses |
| --- | --- | --- | --- |
| No button | High | Low | No |
| F held, forward sensor clear | High | About 12 V | Yes |
| B held, backward sensor clear | Low | About 12 V | Yes |
| Limit detected in commanded direction | Direction state may remain | Low | No |
| Both buttons held | Depends on node balance | Low | No |

## Forward-only fault under investigation

Observed on 2026-12-26:

- B held: `DIR-` goes low and the motor spins backwards.
- F held: `DIR-` stays high, which is correct for forward, but the motor does not move.

That points to the forward pulse-enable path rather than the direction stage.

Hold **F** with sensor A away from metal. Keep the multimeter black probe on common GND and measure:

| Point | Expected |
| --- | ---: |
| Sensor A black pin | About 12.5 V |
| `F_NODE`, after the 10 kΩ resistor | About 2.6 V |
| `RUN_OR`, after the diode | About 1.9 V |
| `RESET`, NE555 pin 4 | About 12 V |

Interpretation:

- Sensor A black pin falls much below 12.5 V when F is pressed: the sensor high is weak under the 10 kΩ load and needs buffering or a different interface.
- `F_NODE` low while A stays high: F switch/10 kΩ path is open, or Q1 is shunting `F_NODE`.
- `F_NODE` about 2.6 V but `RUN_OR` low: forward diode is reversed, open, or badly connected.
- `RUN_OR` about 1.9 V but `RESET` low: check Q3/Q4 wiring, pinout, and collector pull-ups.
- `RESET` about 12 V but no motor movement: check NE555 pin 3 pulses, DM542 `PUL+`/`PUL-`, driver current, and motor wiring.

## Sensor note

The sensors are labelled NPN NO. With brown at +12 V, blue at GND, and black measured unloaded, the black wire was about 12.5 V with no metal and 0.7 V with metal detected. Because this circuit draws current from the black-wire high through the jog switch and 10 kΩ resistor, the loaded voltage is the decisive measurement.
