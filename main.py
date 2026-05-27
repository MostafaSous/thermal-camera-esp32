import serial
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation

# Change this to your ESP32 port (e.g. COM3 on Windows)
COM_PORT = "/dev/cu.usbserial-0001"
BAUD_RATE = 115200

ser = serial.Serial(COM_PORT, BAUD_RATE, timeout=2)

fig, ax = plt.subplots(figsize=(10, 8))
dummy = np.zeros((24, 32))
img = ax.imshow(dummy, cmap='inferno', interpolation='bicubic', vmin=20, vmax=40)
plt.colorbar(img, ax=ax, label='Temperature (°C)')
ax.set_title('MLX90640 Live Thermal Camera', fontsize=14)
temp_text = ax.text(0.02, 0.95, '', transform=ax.transAxes,
                    color='white', fontsize=11, verticalalignment='top')

def read_frame():
    while True:
        line = ser.readline().decode('utf-8', errors='ignore').strip()
        if line == "FRAME_START":
            data_line = ser.readline().decode('utf-8', errors='ignore').strip()
            end_line = ser.readline().decode('utf-8', errors='ignore').strip()
            if end_line == "FRAME_END":
                values = [float(x) for x in data_line.split(',')]
                if len(values) == 768:
                    return np.array(values).reshape(24, 32)
    return None

def update(frame):
    data = read_frame()
    if data is not None:
        img.set_data(data)
        img.set_clim(vmin=data.min(), vmax=data.max())
        temp_text.set_text(f'Min: {data.min():.1f}°C  Max: {data.max():.1f}°C  Avg: {data.mean():.1f}°C')
    return img, temp_text

ani = animation.FuncAnimation(fig, update, interval=100, blit=False)
plt.tight_layout()
plt.show()

ser.close()
