import time
from smbus2 import SMBus

bus = SMBus(1)
address = 0x08
channel = 2  

print("Detecting sound...")


while True:
    data = bus.read_i2c_block_data(address, 0x10 + channel, 2)
    value = data[0] | (data[1] << 8)

    print(f"Sound value: {value} mV")
    time.sleep(0.3)