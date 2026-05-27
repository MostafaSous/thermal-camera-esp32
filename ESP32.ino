// ESP32 reads MLX90640 frames from the GY-MCU90640 module over UART
// Wiring: sensor TX -> GPIO 4, sensor RX -> GPIO 2, VIN -> 5V, PS -> 3.3V

#include <HardwareSerial.h>

HardwareSerial sensorSerial(1);

#define RX_PIN 4
#define TX_PIN 2

uint8_t buf[4000];

void setup() {
  Serial.begin(115200);
  sensorSerial.begin(9600, SERIAL_8N1, RX_PIN, TX_PIN);
  delay(1000);
  Serial.println("READY");
}

void loop() {
  // Request a frame from the sensor
  uint8_t cmd[] = {0xA5, 0x15, 0x01, 0x00, 0x01, 0x00, 0xBB};
  sensorSerial.write(cmd, sizeof(cmd));

  unsigned long start = millis();
  int bytesRead = 0;

  while (millis() - start < 2000) {
    while (sensorSerial.available()) {
      buf[bytesRead++] = sensorSerial.read();
    }
  }

  if (bytesRead > 10) {
    Serial.println("FRAME_START");
    for (int i = 0; i < 768; i++) {
      int idx = 4 + i * 2;
      if (idx + 1 < bytesRead) {
        int16_t raw = (buf[idx] << 8) | buf[idx + 1];
        float temp = raw / 100.0;
        Serial.print(temp, 1);
      } else {
        Serial.print("0.0");
      }
      if (i < 767) Serial.print(",");
    }
    Serial.println();
    Serial.println("FRAME_END");
  }

  delay(100);
}
