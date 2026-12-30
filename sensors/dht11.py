import time
import seeed_dht

sensor = seeed_dht.DHT("22", 5)
# print("DHT22 reading every second, Ctrl+C to quit")

def humidity_temperature_sensor():
    humi, temp = sensor.read()
    temp = round(temp, 2)
    print(f"DHT11  Humidity {humi:.1f}%  Temperature {temp:.1f}°C")
    time.sleep(1)
    return (humi, temp)