import time
import seeed_dht

sensor = seeed_dht.DHT("22", 5)
# print("DHT22 reading every second, Ctrl+C to quit")

def humidity_temperature_sensor():

    try:
        humi, temp = sensor.read()
        if humi is None or temp is None:
            return None, None
        return humi, temp
    except Exception as e:
        print(f"Erreur de lecture du capteur : {e}")
        return None, None

if __name__ == "__main__":
    print("DHT reading every second, Ctrl+C to quit")
    try:
        while True:
            humi, temp = humidity_temperature_sensor()
            if humi is None:
                print("Lecture impossible, nouvel essai...")
            else:
                print(f"Humidité {humi:.1f}%  Température {temp:.1f}°C")
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nSensor stopped !!")