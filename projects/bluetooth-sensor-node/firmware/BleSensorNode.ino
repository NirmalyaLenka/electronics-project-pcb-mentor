#include <Arduino.h>
#include <Wire.h>
#include <math.h>
#include <esp_sleep.h>
#include <BLEDevice.h>
#include <BLEServer.h>
#include <BLEUtils.h>
#include <BLE2902.h>

// SHT31 default I2C address. Change to 0x45 if the ADDR pin is high.
static constexpr uint8_t SHT31_ADDR = 0x44;
static constexpr uint64_t SLEEP_SECONDS = 50;
static constexpr uint32_t ADVERTISING_WINDOW_MS = 10000;

// Bluetooth SIG Environmental Sensing service and standard characteristics.
static constexpr char SERVICE_UUID[] = "0000181a-0000-1000-8000-00805f9b34fb";
static constexpr char TEMPERATURE_UUID[] = "00002a6e-0000-1000-8000-00805f9b34fb";
static constexpr char HUMIDITY_UUID[] = "00002a6f-0000-1000-8000-00805f9b34fb";

RTC_DATA_ATTR uint32_t bootCount = 0;

static uint8_t sht31Crc(const uint8_t *data, size_t length) {
  uint8_t crc = 0xFF;
  for (size_t i = 0; i < length; ++i) {
    crc ^= data[i];
    for (uint8_t bit = 0; bit < 8; ++bit) {
      crc = (crc & 0x80) ? static_cast<uint8_t>((crc << 1) ^ 0x31)
                         : static_cast<uint8_t>(crc << 1);
    }
  }
  return crc;
}

static bool readSht31(float &temperatureC, float &relativeHumidityPct) {
  // Single-shot, high-repeatability measurement with clock stretching.
  Wire.beginTransmission(SHT31_ADDR);
  Wire.write(0x2C);
  Wire.write(0x06);
  if (Wire.endTransmission() != 0) {
    return false;
  }
  delay(20); // SHT31 conversion time; allow margin over the typical value.

  const uint8_t expectedBytes = 6;
  const size_t received = Wire.requestFrom(SHT31_ADDR, expectedBytes);
  if (received != expectedBytes) {
    while (Wire.available()) (void)Wire.read();
    return false;
  }

  uint8_t data[6];
  for (uint8_t i = 0; i < expectedBytes; ++i) {
    data[i] = static_cast<uint8_t>(Wire.read());
  }
  if (sht31Crc(&data[0], 2) != data[2] || sht31Crc(&data[3], 2) != data[5]) {
    return false;
  }

  const uint16_t rawTemperature = (static_cast<uint16_t>(data[0]) << 8) | data[1];
  const uint16_t rawHumidity = (static_cast<uint16_t>(data[3]) << 8) | data[4];
  temperatureC = -45.0f + (175.0f * static_cast<float>(rawTemperature) / 65535.0f);
  relativeHumidityPct = 100.0f * static_cast<float>(rawHumidity) / 65535.0f;
  return isfinite(temperatureC) && isfinite(relativeHumidityPct) &&
         relativeHumidityPct >= 0.0f && relativeHumidityPct <= 100.0f;
}

static void advertiseReading(float temperatureC, float humidityPct) {
  BLEDevice::init("PCB-Mentor-Sensor");
  BLEServer *server = BLEDevice::createServer();
  BLEService *service = server->createService(SERVICE_UUID);

  BLECharacteristic *temperature = service->createCharacteristic(
      TEMPERATURE_UUID, BLECharacteristic::PROPERTY_READ | BLECharacteristic::PROPERTY_NOTIFY);
  BLECharacteristic *humidity = service->createCharacteristic(
      HUMIDITY_UUID, BLECharacteristic::PROPERTY_READ | BLECharacteristic::PROPERTY_NOTIFY);
  temperature->addDescriptor(new BLE2902());
  humidity->addDescriptor(new BLE2902());

  // Bluetooth SIG format: temperature is sint16 in 0.01 °C units;
  // humidity is uint16 in 0.01 % units. ESP32 is little-endian.
  const int16_t temperatureCentiC = static_cast<int16_t>(lroundf(temperatureC * 100.0f));
  const uint16_t humidityCentiPct = static_cast<uint16_t>(lroundf(humidityPct * 100.0f));
  temperature->setValue(reinterpret_cast<uint8_t *>(&temperatureCentiC), sizeof(temperatureCentiC));
  humidity->setValue(reinterpret_cast<uint8_t *>(&humidityCentiPct), sizeof(humidityCentiPct));

  service->start();
  BLEAdvertising *advertising = BLEDevice::getAdvertising();
  advertising->addServiceUUID(SERVICE_UUID);
  advertising->setScanResponse(true);
  advertising->start();

  // This is a connectable GATT example: the phone must connect during this
  // window to read the characteristic values. Increase the window for testing.
  delay(ADVERTISING_WINDOW_MS);
  advertising->stop();
  BLEDevice::deinit(true);
}

static void sleepForNextCycle() {
  // Approximate a 60-second cycle after allowing about 10 seconds for BLE.
  // Startup and sensor conversion add some extra time; measure real timing.
  esp_sleep_enable_timer_wakeup(SLEEP_SECONDS * 1000000ULL);
  Serial.flush();
  esp_deep_sleep_start();
}

void setup() {
  Serial.begin(115200);
  delay(50);
  ++bootCount;
  Serial.printf("Boot #%lu\n", static_cast<unsigned long>(bootCount));

  // Default pins depend on the exact ESP32-C3 board. Set board-specific pins
  // here if Wire.begin() defaults do not match your wiring.
  Wire.begin();

  float temperatureC = NAN;
  float humidityPct = NAN;
  if (!readSht31(temperatureC, humidityPct)) {
    Serial.println("SHT31 read failed (I2C or CRC); skipping BLE advertising.");
    sleepForNextCycle();
    return;
  }

  Serial.printf("Temperature: %.2f C, humidity: %.2f %%RH\n", temperatureC, humidityPct);
  advertiseReading(temperatureC, humidityPct);
  sleepForNextCycle();
  return;
}

void loop() {
  // The device reboots from deep sleep; setup() runs after each wake.
}
