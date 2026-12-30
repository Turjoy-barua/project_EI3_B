from grove.adc import ADC
import time

adc = ADC(address=0x08)

def sound_sensor():
    sound = adc.read(2)
    print("Sound level:", sound)
    time.sleep(1)
    return sound

if __name__ == "__main__":
    while True:
        sound_sensor()
