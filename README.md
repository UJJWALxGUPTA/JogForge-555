# JogForge-555

**A discrete-logic stepper jog controller with limit sensors, mutual exclusion, and NE555 pulse generation.**

JogForge-555 drives a DM542 stepper driver from two momentary jog switches and two inductive limit sensors. The logic is built from transistors and diodes instead of logic ICs: cross-coupled transistor shunts prevent forward and backward commands from winning at the same time, a diode OR enables the NE555 only for a valid jog command, and a transistor stage sets the DM542 direction input.

![JogForge-555 schematic](schematic/jogforge-555-schematic.svg)

## Project status

- Physical perfboard assembled and powered.
- Backward jog confirmed: pressing **B** pulls `DIR-` low and the motor spins backwards.
- Forward direction state confirmed: pressing **F** leaves `DIR-` high.
- Forward motion is still being debugged: the motor does not yet move in forward, so the forward pulse-enable path is under test.
- Next measurements while holding **F** with sensor A clear of metal: sensor A black pin, `F_NODE`, `RUN_OR`, and NE555 pin 4 `RESET`.

Expected forward readings:

| Test point | Expected |
| --- | ---: |
| Sensor A black pin | about 12.5 V clear |
| `F_NODE` after 10 kΩ | about 2.6 V |
| `RUN_OR` after diode | about 1.9 V |
| `RESET` / NE555 pin 4 | about 12 V |

## How it works

1. Each sensor black output feeds its jog switch, then a 10 kΩ resistor into `F_NODE` or `B_NODE`.
2. Q1 and Q2 provide mutual exclusion. A high `B_NODE` turns Q1 on and shunts `F_NODE`; a high `F_NODE` turns Q2 on and shunts `B_NODE`.
3. The two diodes form an OR gate into `RUN_OR`.
4. Q3 and Q4 convert a valid jog command into a high NE555 `RESET` level. No valid command keeps `RESET` low and stops pulses.
5. The NE555 timing network is 100 kΩ + 47 kΩ potentiometer + 10 nF.
6. NE555 pin 3 drives DM542 `PUL+`; DM542 `PUL-` is common GND.
7. Q5 drives DM542 `DIR-`. Backward turns Q5 on and pulls `DIR-` low; forward leaves Q5 off and `DIR-` high through its 4.7 kΩ pull-up to +12 V.

## Wiring summary

| Connection | Wiring |
| --- | --- |
| Sensor brown | +12 V |
| Sensor blue | Common GND |
| Sensor black | Jog switch, then 10 kΩ to `F_NODE` / `B_NODE` |
| NE555 pin 8 | +12 V |
| NE555 pin 1 | GND |
| NE555 pin 4 | Q4 collector / `RESET` |
| NE555 pin 3 | DM542 `PUL+` |
| DM542 `PUL-` | GND |
| DM542 `DIR+` | +12 V |
| DM542 `DIR-` | Q5 collector |
| DM542 `ENA+` / `ENA-` | No connection |
| DM542 motor supply | Separate motor power supply |

See [docs/wiring.md](docs/wiring.md) for the complete connection list, [docs/bom.md](docs/bom.md) for parts, and [docs/testing.md](docs/testing.md) for bench checks.

## Repository contents

- `schematic/jogforge-555-schematic.pdf` — final schematic PDF
- `schematic/jogforge-555-schematic.svg` — web-viewable schematic
- `schematic/jogforge-555-schematic.png` — schematic image
- `schematic/make_schematic.py` — schematic generator
- `simulation/jogforge-555-falstad.txt` — Falstad/CircuitJS import text
- `docs/wiring.md` — complete wiring
- `docs/bom.md` — bill of materials
- `docs/testing.md` — bench-test and troubleshooting notes
- `images/board-top.jpg` — assembled perfboard photo
- `images/handwritten-diagram.jpg` — original handwritten circuit diagram

## Safety notes

- Test logic voltages before connecting motor power.
- Set DM542 current for the actual motor and start at low speed.
- Confirm transistor pinout for the exact package used.
- The sensor black-wire high must be checked under load; an unloaded multimeter reading near 12.5 V does not prove it can drive the 10 kΩ input path.

## License

MIT. See [LICENSE](LICENSE).
