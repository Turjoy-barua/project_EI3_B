#from sensors import dht11
#from sensors import light_sensor
#from sensors import sound_sensor

import sys
sys.path.insert(0, "/dashboard")
from dashboard.database import recuperer_dernieres_mesures



dic_valeurs = recuperer_dernieres_mesures()

print(dic_valeurs)

def av_temp(n):
    if len(dic_valeurs) < n:
        return None
    else:
        somme_temp = sum([valeur[0] for valeur in dic_valeurs[-n:]])
        return somme_temp / n
    
def av_humi(n):
    if len(dic_valeurs) < n:
        return None
    else:
        somme_humi = sum([valeur[1] for valeur in dic_valeurs[-n:]])
        return somme_humi / n
    
def av_light(n):
    if len(dic_valeurs) < n:
        return None
    else:
        somme_light = sum([valeur[2] for valeur in dic_valeurs[-n:]])
        return somme_light / n

def av_sound(n):
    if len(dic_valeurs) < n:
        return None
    else:
        somme_sound = sum([valeur[3] for valeur in dic_valeurs[-n:]])
        return somme_sound / n

def av_all(n):
    if len(dic_valeurs) < n:
        return None
    else:
        somme_temp = sum([valeur[0] for valeur in dic_valeurs[-n:]])
        somme_humi = sum([valeur[1] for valeur in dic_valeurs[-n:]])
        somme_light = sum([valeur[2] for valeur in dic_valeurs[-n:]])
        somme_sound = sum([valeur[3] for valeur in dic_valeurs[-n:]])
        return (somme_temp / n, somme_humi / n, somme_light / n, somme_sound / n)






