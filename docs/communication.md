# Communication Interfaces

| Interface | Topology | Typical speed | Wires | Good for |
|---|---|---|---|---|
| UART | Point-to-point | 9.6 kbps–3+ Mbps | TX, RX, GND | Debug console, GPS modules, point-to-point sensor links |
| I2C | Multi-drop bus | 100 kHz (standard), 400 kHz (fast) | SDA, SCL, GND | Multiple low-speed sensors on one bus, addressable devices |
| SPI | Point-to-point (per device, shared clock) | Multi-MHz, often 10+ MHz | SCLK, MOSI, MISO, CS (one per device) | Displays, SD cards, fast ADCs/DACs |
| BLE (Bluetooth Low Energy) | Wireless, short range | ~1 Mbps air rate | — | Battery-powered sensor nodes, phone pairing |
| Wi-Fi (802.11 b/g/n) | Wireless, local network | Tens of Mbps (application-limited) | — | Cloud/dashboard connectivity, OTA updates |
| LoRa | Wireless, long range, low power | ~0.3–50 kbps | — | Long-range, low-data-rate telemetry (km range) |
| CAN | Multi-drop bus, differential | up to 1 Mbps | CAN_H, CAN_L | Automotive/industrial, noisy environments, multi-node |

## Practical notes

- **I2C pull-ups:** required on both SDA and SCL; too-weak pull-ups cause
  slow rise times and bus errors at higher clock speeds, too-strong
  pull-ups waste power and can overshoot. 4.7 kΩ is a common default for a
  3.3 V, short-bus, few-device setup — recompute for longer buses or more
  devices per I2C-bus specification guidance.
- **SPI CS lines:** each device needs its own chip-select; CS is
  active-low on the large majority of SPI peripherals, but check the
  datasheet rather than assume.
- **BLE vs. Wi-Fi for battery projects:** BLE's active current is
  substantially lower than Wi-Fi's, and it has no AP-association overhead
  per packet — prefer it for sensor nodes that only need to report to a
  phone or gateway nearby. Reach for Wi-Fi when you need the sensor to post
  directly to the internet (e.g. an MQTT broker or REST endpoint) without
  an intermediate BLE gateway.
- **LoRa duty cycle:** many regional ISM bands cap LoRa transmit duty cycle
  (e.g. 1% in the EU 868 MHz band under ETSI rules) — check your region's
  regulations before designing a high-frequency-transmission LoRa node.

## Level-shifting between 3.3 V and 5 V devices

- UART/I2C/SPI signals from a 5 V device into a 3.3 V MCU input: use a
  dedicated level shifter IC (e.g. TXB0108, or I2C-specific shifters for
  I2C's open-drain signaling) rather than a plain resistor divider on I2C,
  since I2C relies on open-drain pull-ups that a divider disrupts.
- 3.3 V device driving a 5 V input: usually tolerated as a valid logic-high
  if the 5 V device's datasheet specifies VIH below 3.3 V (common on many
  5 V parts), but confirm per-datasheet rather than assume.
