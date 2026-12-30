import math # Inutile
import sys
import time
from grove.adc import ADC
from sensors.test import GroveSoundSensor

def read_sound(channel=2, address=0x08):
    sensor = GroveSoundSensor(channel=channel, address=address)
    return sensor.sound

def sound_sensor():
    if len(sys.argv) < 2:
        print('Usage: {} adc_channel'.format(sys.argv[0]))
        sys.exit(1)

    sensor = GroveSoundSensor(int(sys.argv[1]))

    print('Detecting sound...')
    while True:
        print('Sound value: {0}'.format(sensor.sound))
        time.sleep(.3)