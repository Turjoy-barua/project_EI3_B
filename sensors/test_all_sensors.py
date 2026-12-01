from dashboard import database
import test_dht11
import test_light_sensor
import test_sound_sensor




temp, humi = test_dht11.humidity_temperature_sensor()
light = test_light_sensor.light_sensor()
sound = test_sound_sensor.sound_sensor()

print(temp, humi, light, sound)

database.init_db()

for x in range(20):
    database.inserer_mesure(temp, humi, light, sound)
    

