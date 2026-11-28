# Reference project: Blinking LED with Button

The simplest complete example in this repo: a button press toggles an
LED. Deliberately small, so the wiring/bring-up pattern is easy to follow
and reuse in a larger project.

## Circuit

See [`schematic.svg`](schematic.svg). An LED with a current-limiting
resistor is driven from one GPIO; a pushbutton (with a pull-down resistor,
or using the MCU's internal pull-up/pull-down if available) is read on a
second GPIO.

**LED resistor sizing:** for a 5 V supply, a red LED with ~1.8–2.0 V
forward voltage, and a target current around 15 mA:

```
R = (V_supply - V_f) / I = (5 - 1.9) / 0.015 ≈ 207 ohm
```

330 Ω (a very common stocked value) gives a slightly more conservative
~9.4 mA, trading a little brightness for a safety margin against LED
forward-voltage variation between parts. Recompute for your specific LED
and supply voltage rather than assuming 330 Ω is universally correct — see
[`docs/connectors-passives.md`](../../docs/connectors-passives.md) for
passive-selection notes.

## Bill of materials

See [`bom.csv`](bom.csv).

## Build steps

1. Wire the circuit per `schematic.svg` on a breadboard first — no need
   to commit to a PCB for a circuit this simple.
2. Flash the firmware below.
3. Confirm the LED toggles on each button press, debounced in software
   (see the firmware's `debounceDelay`).

## Firmware (Arduino-style C++)

```cpp
const int LED_PIN = 7;
const int BUTTON_PIN = 2;
const unsigned long DEBOUNCE_DELAY_MS = 30;

bool ledState = false;
bool lastButtonReading = LOW;
bool debouncedButtonState = LOW;
unsigned long lastDebounceTime = 0;

void setup() {
  pinMode(LED_PIN, OUTPUT);
  pinMode(BUTTON_PIN, INPUT); // use INPUT_PULLUP instead if omitting R2
  digitalWrite(LED_PIN, LOW);
}

void loop() {
  bool reading = digitalRead(BUTTON_PIN);

  if (reading != lastButtonReading) {
    lastDebounceTime = millis();
  }

  if ((millis() - lastDebounceTime) > DEBOUNCE_DELAY_MS) {
    if (reading != debouncedButtonState) {
      debouncedButtonState = reading;
      if (debouncedButtonState == HIGH) {
        ledState = !ledState;
        digitalWrite(LED_PIN, ledState ? HIGH : LOW);
      }
    }
  }

  lastButtonReading = reading;
}
```

## Bring-up / verification

- Measure voltage across the LED's resistor with a multimeter while the
  LED is on; `V / R` should match the target current within component
  tolerance.
- Confirm the button input reads HIGH/LOW as expected (not floating)
  with the button unpressed, before trusting the debounce logic — a
  missing pull resistor shows up here as noisy, inconsistent readings.

## Taking this to a PCB

If you move this past breadboard stage: follow
[`docs/pcb-routing.md`](../../docs/pcb-routing.md) for decoupling
placement and [`docs/debugging-programming.md`](../../docs/debugging-programming.md)
for breaking out a programming header before finalizing the layout.
