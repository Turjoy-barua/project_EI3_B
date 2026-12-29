from dashboard import database
from sensors import dht11, light_sensor, sound_sensor

SOUND_CHANNEL = 2


temp, humi = dht11.humidity_temperature_sensor()
light = light_sensor.light_sensor()
sound = sound_sensor.sound_sensor()

# Retirer les 3 lignes au-dessus



database.get_connection()
database.init_db()







for _ in range(20):

    humi, temp = dht11.humidity_temperature_sensor()
    light = light_sensor.light_sensor()
    sound = sound_sensor.read_sound(SOUND_CHANNEL)
    print(temp, humi, light, sound)
    """
    print(temp, humi, light, sound)
    # if temp is not None and humi is not None:
    database.inserer_mesure(temp, humi, light, sound)
    # time.sleep(1)
    """