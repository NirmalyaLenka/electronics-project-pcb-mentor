# Sensors

| Sensor | Measures | Interface | Typical supply | Notes | Datasheet |
|---|---|---|---|---|---|
| DHT22/AM2302 | Temperature, humidity | Single-wire proprietary | 3.3–5.5 V | ±0.5 °C, ±2–5% RH; 0.5 Hz max sample rate | [DHT22 datasheet](https://www.sparkfun.com/datasheets/Sensors/Temperature/DHT22.pdf) |
| SHT31 | Temperature, humidity | I2C | 2.4–5.5 V | ±0.2 °C, ±2% RH; much faster and more accurate than DHT22 | [SHT3x datasheet](https://sensirion.com/media/documents/213E6A3B/63A5A569/Datasheet_SHT3x_DIS.pdf) |
| BME280 | Temperature, humidity, pressure | I2C/SPI | 1.71–3.6 V | Adds barometric pressure/altitude estimation | [BME280 datasheet](https://www.bosch-sensortec.com/media/boschsensortec/downloads/datasheets/bst-bme280-ds002.pdf) |
| MPU-6050 | 3-axis accel + 3-axis gyro | I2C | 2.375–3.46 V | Classic IMU, onboard DMP for sensor fusion | [MPU-6050 datasheet](https://invensense.tdk.com/wp-content/uploads/2015/02/MPU-6000-Datasheet1.pdf) |
| HC-SR04 | Distance (ultrasonic) | Trigger/Echo digital pins | 5 V | ~2–400 cm range, ~15° beam angle | [HC-SR04 datasheet](https://cdn.sparkfun.com/datasheets/Sensors/Proximity/HCSR04.pdf) |
| VL53L0X | Distance (time-of-flight laser) | I2C | 2.6–3.5 V | Up to ~2 m, much narrower beam than ultrasonic | [VL53L0X datasheet](https://www.st.com/resource/en/datasheet/vl53l0x.pdf) |
| MQ-series (e.g. MQ-135) | Gas concentration | Analog (resistive) | 5 V | Needs a burn-in/warm-up period and per-unit calibration; not a calibrated absolute sensor out of the box | [MQ-135 datasheet](https://www.olimex.com/Products/Components/Sensors/SNS-MQ135/resources/SNS-MQ135.pdf) |
| Soil moisture (capacitive) | Soil moisture | Analog | 3.3–5 V | Capacitive versions resist corrosion better than resistive probes | manufacturer-specific |

## Wiring notes

- **I2C sensors** need pull-up resistors on SDA/SCL (typically 4.7 kΩ to
  the logic-supply rail) unless the breakout board already includes them —
  check before stacking two breakouts with onboard pull-ups on the same bus.
- **Analog sensors** (MQ-series, resistive soil moisture, HC-SR04's analog
  variants) should be read with the MCU's ADC reference matched to the
  sensor's output swing; an ESP32's ADC is non-linear near its rails, so
  keep signals within roughly the middle 80% of the ADC range where
  possible.
- **Single-wire sensors** (DHT-series) are timing-sensitive; disable
  interrupts or use a dedicated library during the read, and don't poll
  faster than the datasheet's minimum interval (2 s for DHT22).

## Example: reading an I2C sensor (SHT31, Arduino-style)

```cpp
#include <Wire.h>

#define SHT31_ADDR 0x44

void setup() {
  Wire.begin();
  Serial.begin(115200);
}

void loop() {
  Wire.beginTransmission(SHT31_ADDR);
  Wire.write(0x2C);
  Wire.write(0x06); // high-repeatability measurement command
  Wire.endTransmission();
  delay(15);

  Wire.requestFrom(SHT31_ADDR, 6);
  if (Wire.available() == 6) {
    uint16_t rawTemp = (Wire.read() << 8) | Wire.read();
    Wire.read(); // CRC, unchecked in this minimal example
    uint16_t rawHum = (Wire.read() << 8) | Wire.read();
    Wire.read(); // CRC, unchecked in this minimal example

    float tempC = -45 + 175 * (rawTemp / 65535.0);
    float humRH = 100 * (rawHum / 65535.0);

    Serial.print(tempC); Serial.print(" C, ");
    Serial.print(humRH); Serial.println(" %RH");
  }
  delay(2000);
}
```

Conversion formulas are from the SHT3x datasheet's "Conversion of Signal
Output" section. A production read should validate the CRC byte rather
than discard it.
