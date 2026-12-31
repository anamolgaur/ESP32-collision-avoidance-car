# Parts list

Prices in Indian rupees, read from the shop pages on 30 December 2026. Check them before you order.

| Part | Where it goes | Qty | ₹ each | Shop | Note |
|---|---|---|---|---|---|
| ESP32 DevKit, 30 pins, USB-C (CH340C) | Across the two breadboards | 1 | 449 | [Probots](https://probots.co.in/esp32-wroom-32d-30-pin-devkit-ch340c-type-c.html) | Out of stock at this shop when checked |
| L298N motor driver | Under the plate | 1 | 149 | [Probots](https://probots.co.in/l298n-2a-dual-motor-driver-module.html) |  |
| Yellow TT gear motors with wheels, pair | Back of the car | 1 | 139 | [Robocraze](https://robocraze.com/products/300-rpm-dual-shaft-bo-motor-wheel-2-pcs) | Brackets and long bolts usually come with the chassis |
| Ball caster with screws | Front, under the plate | 1 | 21 | [Robocraze](https://robocraze.com/products/metal-ball-caster-wheel-with-screw-and-nut) |  |
| HC-SR04 distance sensor | Front breadboard | 1 | 78 | [Robocraze](https://robocraze.com/products/ultrasonic-sensor-hc-sr04) |  |
| Holder for two 18650 cells | On the plate, at the back | 1 | 29 | [Robocraze](https://robocraze.com/products/18650-2-cell-holder) |  |
| 18650 cell, 3.7 V 2600 mAh | In the holder | 2 | 159 | [Robocraze](https://robocraze.com/products/3-7v-2600mah-18650-battery) | No protection circuit: never short them or run them flat |
| Charger for 18650 cells | On your desk | 1 | 134 | [Robocraze](https://robocraze.com/products/universal-dual-slot-3-7v-li-ion-battery-charger-for-18650-batteries) |  |
| KCD11 rocker switch | Beside the battery | 1 | 15 | [Probots](https://probots.co.in/rocker-switch-mini-on-off-spst-2-pin-kcd11.html) |  |
| Half breadboard, 400 points | Under the ESP32 | 2 | 39 | [Robocraze](https://robocraze.com/products/half-breadboard) |  |
| Pre-cut breadboard jumper wire kit | Flat on the breadboards | 1 | - |  | Bent, pre-cut wires in several lengths. Not priced |
| Socket-to-pin jumper cables, 40 x 20 cm | Driver IN pins to the breadboard | 1 | 69 | [Probots](https://probots.co.in/male-to-female-jumper-wires-40-pcs-20cm.html) |  |
| 5 V active buzzer | Front breadboard | 1 | 13 | [Flyrobo](https://flyrobo.in/5v-active-electromagnetic-buzzer) | Stock not stated on the shop page |
| Resistors: 1 kΩ and 2 kΩ, quarter watt | Front breadboard | 1 | - |  | The values are the usual ones for this circuit. Check the colour bands on yours |
| Base plate, bolts, nuts, spacers, brackets | Everywhere | 1 | - |  | From the original car, not priced |

About ₹1,492 if everything is bought new, or about ₹1,043 without the ESP32.

## Tools
Small Phillips and flat screwdrivers, double-sided tape, a USB-C data cable, a laptop with the Arduino IDE.

## Choices in this build
The motor driver is an L298N, a ball caster sits at the front, the plate is about 124 x 110 mm and the resistors are 1 kΩ and 2 kΩ. Check the colour bands on yours.

## Battery safety
The 18650 cells in the list have no protection circuit. Never short them, charge them unattended, or run them flat. Fit them last. This project has not been safety-tested, so ask someone experienced to check the wiring before first power-up.
