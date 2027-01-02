#from sensors import dht11
#from sensors import light_sensor
#from sensors import sound_sensor
from dashboard import database



dic_valeurs = database.recuperer_dernieres_mesures()

print(dic_valeurs)


def av_temp(n):
    """
    Fonction qui calcule la moyenne des n dernières mesures de température.
    """
    if len(dic_valeurs) < n:
        return None  # Pas assez de mesures pour calculer la moyenne
    temp_sum = sum(mesure['temperature'] for mesure in dic_valeurs[-n:])
    return temp_sum / n
    
    
def av_hum(n):
    """
    Fonction qui calcule la moyenne des n dernières mesures d'humidité.
    """
    if len(dic_valeurs) < n:
        return None  # Pas assez de mesures pour calculer la moyenne
    hum_sum = sum(mesure['humidity'] for mesure in dic_valeurs[-n:])
    return hum_sum / n
    
    
def av_light(n):
    """
    Fonction qui calcule la moyenne des n dernières mesures de luminosité.
    """
    if len(dic_valeurs) < n:
        return None  # Pas assez de mesures pour calculer la moyenne
    light_sum = sum(mesure['light'] for mesure in dic_valeurs[-n:])
    return light_sum / n
    
    
def av_sound(n):
    """
    Fonction qui calcule la moyenne des n dernières mesures de bruit.
    """
    if len(dic_valeurs) < n:
        return None  # Pas assez de mesures pour calculer la moyenne
    sound_sum = sum(mesure['sound'] for mesure in dic_valeurs[-n:])
    return sound_sum / n

def av_all(n):
    """
    Fonction qui calcule la moyenne des n dernières mesures pour toutes les valeurs.
    """
    if len(dic_valeurs) < n:
        return None  # Pas assez de mesures pour calculer la moyenne
    temp_sum = sum(mesure['temperature'] for mesure in dic_valeurs[-n:])
    hum_sum = sum(mesure['humidity'] for mesure in dic_valeurs[-n:])
    light_sum = sum(mesure['light'] for mesure in dic_valeurs[-n:])
    sound_sum = sum(mesure['sound'] for mesure in dic_valeurs[-n:])
    
    return {
        'temperature': temp_sum / n,
        'humidity': hum_sum / n,
        'light': light_sum / n,
        'sound': sound_sum / n
    }
    
    
def get_last_measure():
    """
    Fonction qui retourne la dernière mesure enregistrée.
    """
    if not dic_valeurs:
        return None  # Aucune mesure disponible
    return dic_valeurs[-1]
