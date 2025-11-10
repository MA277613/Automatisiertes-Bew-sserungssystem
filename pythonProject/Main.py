import RPi.GPIO as GPIO
import time
from FuellstandSensor import FuellstandSensor
from Pumpe import Pumpe
from BME280Sensor import BME280Sensor

GPIO.setmode(GPIO.BOARD)

fuellstand_sensor = FuellstandSensor(pin=10)
pumpe = Pumpe(pump_pin=7, sensor_pin=8)
bme280_sensor = BME280Sensor(port=1, address=0x76)


while True:
    water_level = fuellstand_sensor.get_water_level()
    if water_level == 1:
        print("Wasserstand ist normal.")
    else:
        print("Wasserstand ist niedrig. Bitte auffüllen.")

    if pumpe.is_soil_notwet():
        print(" pflanze ist Trocken. ")

    if not pumpe.is_soil_notwet():
        print(" pflanzeboden ist feucht. ")

    pumpe.setup_gpio()
    if pumpe.is_soil_notwet() and water_level == 1:
        print(" Pumpe wird aktiviert.")
        pumpe.water_plant()

    temperature, humidity, pressure = bme280_sensor.read_bme280_data()
    print("---------")
    print("Temperatur: {:.2f} °C".format(temperature))
    print("Luftfeuchtigkeit: {:.2f} %".format(humidity))
    print("Luftdruck: {:.2f} hPa".format(pressure))
    print("---------")
    time.sleep(3)


