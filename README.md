# ESP32 collision-avoiding robot car

A two-wheeled car that drives forward, listens for obstacles with an HC-SR04 ultrasonic sensor, and beeps, backs up and turns away before it hits them. This repository is the full beginner guide: parts, wiring, code, a real-size 3D simulator and the website.

I'm Anamol. I built this car on my own in September. It stopped working, so I took it apart and I'm rebuilding it, and this is the guide I wish I'd had when I started. The guide, code and simulator were made with help from Claude, an AI assistant.

**Status:** taken apart and being rebuilt. The wiring and code have not been tested on the real car yet.

## What's here

| Folder | What it holds |
|---|---|
| `website/` | The guide as a website (plain HTML, no build step) |
| `website/simulator/` | The 3D simulator: pull the car apart, click any part or wire |
| `firmware/collision_avoidance_car/` | The Arduino sketch |
| `simulator/original.html` | The untouched simulator export |
| `tools/sync_simulator.py` | Rebuilds the website's simulator page from the original |
| `PARTS.md` | Parts list with prices and links |

## Quick start
1. Buy the parts in [PARTS.md](PARTS.md).
2. Read the battery safety note there.
3. Wire it with the table below, or follow the website's build guide.
4. Install the ESP32 board package in the Arduino IDE, pick **ESP32 Dev Module**, and upload `firmware/collision_avoidance_car/collision_avoidance_car.ino`.

## Pins
| ESP32 | Goes to |
|---|---|
| D33, D25 | Driver IN1, IN2 (left motor) |
| D26, D27 | Driver IN3, IN4 (right motor) |
| D5 | Sensor Trig |
| D18 | Sensor Echo, through a 1 kΩ and 2 kΩ divider |
| D4 | Buzzer + |
| VIN | Driver +5V |

## All 23 wires
Wires 1 to 9 are bare wires in the driver's screw terminals, 12 to 15 are socket-to-pin jumper cables, and the rest are pre-cut flat jumper wires.

| # | Colour | From | To | Job |
|---|---|---|---|---|
| 1 | Red | Left motor, tab 1 | Driver OUT1 | Power for the left motor |
| 2 | Black | Left motor, tab 2 | Driver OUT2 | Swap wires 1 and 2 if that wheel spins backwards |
| 3 | Red | Right motor, tab 1 | Driver OUT3 | Power for the right motor |
| 4 | Black | Right motor, tab 2 | Driver OUT4 | Swap wires 3 and 4 if that wheel spins backwards |
| 5 | Red | Battery holder + | Switch, tab 1 | Battery plus to the switch |
| 6 | Red | Switch, tab 2 | Driver +12V | Switched battery power to the driver |
| 7 | Black | Battery holder − | Driver GND | Battery minus. Every ground meets here |
| 8 | Green | Driver +5V | Rear board + rail | 5 V from the driver, to power the ESP32 and the sensor |
| 9 | Black | Driver GND | Rear board − rail | Ground to the breadboard |
| 10 | Red | Rear board + rail | ESP32 VIN (rear e8) | 5 V into the ESP32 |
| 11 | Black | Rear board − rail | ESP32 GND (rear e9) | Ground into the ESP32 |
| 12 | White | Driver IN1 | ESP32 D33 | Left motor control |
| 13 | Yellow | Driver IN2 | ESP32 D25 | Left motor control |
| 14 | Orange | Driver IN3 | ESP32 D26 | Right motor control |
| 15 | Brown | Driver IN4 | ESP32 D27 | Right motor control |
| 16 | Green | Rear board + rail | Front board + rail | 5 V to the front board |
| 17 | Black | Rear board − rail | Front board − rail | Ground to the front board |
| 18 | Red | Front + rail | Sensor VCC (front c10) | Power for the distance sensor |
| 19 | Black | Front − rail | Sensor GND (front d13) | Ground for the sensor |
| 20 | Yellow | ESP32 D5 (front f15) | Sensor Trig (front c11) | The ESP32 asks the sensor to send a ping |
| 21 | Blue | Resistor middle point (front d17) | ESP32 D18 (front f16) | The echo, brought down to 3.3 V, goes to the ESP32 |
| 22 | Grey | ESP32 D4 (front f12) | Buzzer + (front f26) | The ESP32 switches the buzzer on |
| 23 | Black | Buzzer − (front f29) | Front − rail | Ground for the buzzer |

Keep the ENA, ENB and 5V-EN caps on the driver. Never connect the battery to the ESP32.

## Publish the website
Connect this repository to Vercel. The output folder is `website` (set in `vercel.json`).

## Update the progress page
Add an update with one command, from the repo folder:

```
python tools/add_update.py "Motors spin" "Both wheels turn the right way." --status "Wiring done, testing the code" --photo C:\pics\car.jpg
```

`--status` changes the status line on the home page, and `--photo` and `--status` are both optional. The updates are stored in `website/data/timeline.json`. Commit and push, and the site shows the new entry.

## Licence
MIT. See [LICENSE](LICENSE).
