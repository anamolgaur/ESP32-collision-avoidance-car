/*
  Collision-avoidance car
  Parts: ESP32 DevKit (30 pin), L298N motor driver, HC-SR04 distance sensor,
         active buzzer, 2 motors, 2 x 18650 batteries.

  What it does:
  - Drives forward.
  - If something is closer than 20 cm, it beeps, backs up a little,
    turns right, and then drives on.

  You only need to change the numbers in "Settings you can change".
*/

// ----- Pins (these match the wiring diagram) -----
const int IN1 = 33;    // L298N IN1  (left motor)
const int IN2 = 25;    // L298N IN2  (left motor)
const int IN3 = 26;    // L298N IN3  (right motor)
const int IN4 = 27;    // L298N IN4  (right motor)
const int TRIG = 5;    // HC-SR04 Trig
const int ECHO = 18;   // HC-SR04 Echo (through the two resistors)
const int BUZZER = 4;  // buzzer + leg

// ----- Settings you can change -----
const int STOP_DISTANCE_CM = 20;  // how close something can get before the car turns away
const int BACK_UP_MS = 400;       // how long it reverses (milliseconds)
const int TURN_MS = 450;          // how long it turns (milliseconds)

void setup() {
  Serial.begin(115200);

  pinMode(IN1, OUTPUT);
  pinMode(IN2, OUTPUT);
  pinMode(IN3, OUTPUT);
  pinMode(IN4, OUTPUT);
  pinMode(TRIG, OUTPUT);
  pinMode(ECHO, INPUT);
  pinMode(BUZZER, OUTPUT);

  stopCar();
  beep(100);     // one short beep means "I'm ready"
  delay(2000);   // 2 seconds to put the car on the floor
}

void loop() {
  int distance = readDistanceCm();
  Serial.print("Distance: ");
  Serial.print(distance);
  Serial.println(" cm");

  if (distance > STOP_DISTANCE_CM) {
    forward();
  } else {
    stopCar();
    beep(150);
    backward();
    delay(BACK_UP_MS);
    turnRight();
    delay(TURN_MS);
    stopCar();
    delay(100);
  }

  delay(60);
}

// Sends a sound pulse and times the echo. Returns the distance in cm.
int readDistanceCm() {
  digitalWrite(TRIG, LOW);
  delayMicroseconds(2);
  digitalWrite(TRIG, HIGH);
  delayMicroseconds(10);
  digitalWrite(TRIG, LOW);

  unsigned long echoTime = pulseIn(ECHO, HIGH, 30000);  // give up after 30 ms
  if (echoTime == 0) {
    return 999;  // no echo came back: nothing in front
  }
  return echoTime / 58;  // microseconds to centimetres
}

// HIGH/LOW for IN1, IN2, IN3, IN4
void setMotors(int a, int b, int c, int d) {
  digitalWrite(IN1, a);
  digitalWrite(IN2, b);
  digitalWrite(IN3, c);
  digitalWrite(IN4, d);
}

void forward()   { setMotors(HIGH, LOW, HIGH, LOW); }
void backward()  { setMotors(LOW, HIGH, LOW, HIGH); }
void turnRight() { setMotors(HIGH, LOW, LOW, HIGH); }  // left wheel forward, right wheel back
void stopCar()   { setMotors(LOW, LOW, LOW, LOW); }

void beep(int ms) {
  digitalWrite(BUZZER, HIGH);
  delay(ms);
  digitalWrite(BUZZER, LOW);
}
