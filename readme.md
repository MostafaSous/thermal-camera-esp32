# Thermal Camera — ESP32 + MLX90640 (GY-MCU90640)

Live 24×32 thermal heatmap using an ESP32 and a GY-MCU90640 sensor module. The ESP32 requests frames over UART, then forwards the data to a Python script which renders the heatmap.

## Wiring
| GY-MCU90640 | ESP32 |
|-------------|-------|
| VIN | 5V (not 3.3V — module won't respond otherwise) |
| GND | GND |
| TX | GPIO 4 (ESP32 RX) |
| RX | GPIO 2 (ESP32 TX) |
| PS | 3.3V (enables UART output mode) |
| NC | leave unconnected |

## Files
- `ESP32.ino` — requests frames from sensor, forwards them over USB serial
- `main.py` — receives frames and renders live heatmap

## Setup

**Arduino:** Flash `ESP32.ino` with ESP32 Dev Module selected in Arduino IDE.

**Python:**
```bash
pip install pyserial matplotlib numpy
python main.py
```

Update `COM_PORT` in `main.py` to your ESP32's port (e.g. `/dev/cu.usbserial-0001` on Mac, `COM3` on Windows).

## Notes
- Sensor resolution: 32×24 pixels (768 readings per frame)
- Temperature range: ~-40°C to +300°C
- The PS pin **must** be on 3.3V or the sensor stays silent
- If you see all 0.0 readings, check VIN is 5V and swap TX/RX if needed
