import math # Inutile
import sys
import time
from grove.adc import ADC


class GroveSoundSensor:

    def __init__(self, channel): # , address=0x08):
        self.channel = channel
        self.adc = ADC()  # ADC(address=address)

    @property
    def sound(self):
        value = self.adc.read(self.channel)
        return value
    
    #def sound(self):
     #   return int(self.adc.read(self.channel))

Grove = GroveSoundSensor

        """
def read_sound(channel=2, address=0x08):
    sensor = GroveSoundSensor(channel=channel, address=address)
    return sensor.sound
        """

def sound_sensor():
    if len(sys.argv) < 2:
        print('Usage: {} adc_channel'.format(sys.argv[0]))
        sys.exit(1)

    sensor = GroveSoundSensor(int(sys.argv[1]))

    print('Detecting sound...')
    while True:
        print('Sound value: {0}'.format(sensor.sound))
        time.sleep(.3)

if __name__ == '__main__':
    sound_sensor() # Entrée du programme, si le fichier est exécuté directement, 
    #on appelle la fonction sound_sensor() pour démarrer la détection du son.

