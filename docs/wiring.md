# Complete wiring

## Power and ground

```text
+12V -> sensor brown wires
+12V -> NE555 pin 8
+12V -> Q3 collector 4.7k pull-up
+12V -> Q4 collector 4.7k pull-up
+12V -> DIR- 4.7k pull-up
+12V -> DM542 DIR+
+12V -> NE555 timing 100k resistor

GND -> sensor blue wires
GND -> Q1, Q2, Q3, Q4, Q5 emitters
GND -> NE555 pin 1
GND -> DM542 PUL-
```

## Forward channel

```text
Forward sensor A brown -> +12V
Forward sensor A blue  -> GND
Forward sensor A black -> F switch -> 10k -> F_NODE
F_NODE -> D_F anode
D_F cathode/stripe -> RUN_OR
F_NODE -> 2.2k -> Q2 base
Q2 base -> 15k -> GND
Q2 collector -> B_NODE
Q2 emitter -> GND
```

## Backward channel

```text
Backward sensor brown -> +12V
Backward sensor blue  -> GND
Backward sensor black -> B switch -> 10k -> B_NODE
B_NODE -> D_B anode
D_B cathode/stripe -> RUN_OR
B_NODE -> 2.2k -> Q1 base
Q1 base -> 15k -> GND
Q1 collector -> F_NODE
Q1 emitter -> GND
```

## Direction

```text
B_NODE -> 4.7k -> Q5 base
Q5 base -> 10k -> GND
Q5 emitter -> GND
Q5 collector -> DIR-
DIR- -> 4.7k -> +12V
DM542 DIR+ -> +12V
DM542 DIR- -> Q5 collector
```

Backward: Q5 on, `DIR-` low. Forward: Q5 off, `DIR-` high.

## RESET logic

```text
RUN_OR -> 10k -> Q3 base
Q3 base -> 15k -> GND
Q3 emitter -> GND
Q3 collector -> /RUN
/RUN -> 4.7k -> +12V

/RUN -> 10k -> Q4 base
Q4 base -> 15k -> GND
Q4 emitter -> GND
Q4 collector -> RESET
RESET -> 4.7k -> +12V
RESET -> NE555 pin 4
```

## NE555 and DM542 pulse input

```text
NE555 pin 8 VCC   -> +12V
NE555 pin 1 GND   -> GND
NE555 pin 4 RESET -> RESET node
NE555 pin 2 TRIG  -> TIMING node
NE555 pin 6 THRES -> TIMING node
NE555 pin 3 OUT   -> DM542 PUL+
NE555 pin 5 CTRL  -> 100nF -> GND
NE555 pin 7 DISCH -> no connection

TIMING -> 100k -> +12V
TIMING -> 47k potentiometer -> GND
TIMING -> 10nF -> GND

DM542 PUL+ -> NE555 pin 3
DM542 PUL- -> GND
DM542 ENA+ / ENA- -> no connection
DM542 motor supply -> separate motor power supply
```

Tie the potentiometer wiper to one end so it works as a variable resistor.
