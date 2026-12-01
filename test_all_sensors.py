from dashboard import database
from sensors import test_dht11
from sensors import test_light_sensor
from sensors import test_sound_sensor




temp, humi = test_dht11.humidity_temperature_sensor()
light = test_light_sensor.light_sensor()
sound = test_sound_sensor.sound_sensor()

print(temp, humi, light, sound)

database.get_connection()
database.init_db()

for x in range(20):
    database.inserer_mesure(temp, humi, light, 100)
    

