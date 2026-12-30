from sensors import dht11
from sensors import light_sensor
from sensors import sound_sensor
from dashboard import database



dic_valeurs = database.recuperer_dernieres_mesures()

print(dic_valeurs)

def av_temp(n):
    pass