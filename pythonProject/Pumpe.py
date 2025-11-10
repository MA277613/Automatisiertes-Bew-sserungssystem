import RPi.GPIO as GPIO
import time

class Pumpe:
    def __init__(self, pump_pin, sensor_pin):
        self.pump_pin = pump_pin
        self.sensor_pin = sensor_pin
        self.setup_gpio()

    def setup_gpio(self):
        GPIO.setmode(GPIO.BOARD)
        GPIO.setup(self.pump_pin, GPIO.OUT, initial=GPIO.LOW)
        GPIO.setup(self.sensor_pin, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)

    def is_soil_notwet(self):
        return GPIO.input(self.sensor_pin) == 1

    def water_plant(self):
        if self.is_soil_notwet():
            GPIO.output(self.pump_pin, GPIO.HIGH)
            time.sleep(1.5)
            GPIO.output(self.pump_pin, GPIO.LOW)

