from dashboard import database
from sensors import dht11
from sensors import light_sensor
from sensors import sound_sensor




temp, humi = dht11.humidity_temperature_sensor()
light = light_sensor.light_sensor()
sound = sound_sensor.sound_sensor()




database.get_connection()
database.init_db()


source .venv/bin/activate




for x in range(20):
    print(temp, humi, light, sound)
    database.inserer_mesure(temp, humi, light, sound)