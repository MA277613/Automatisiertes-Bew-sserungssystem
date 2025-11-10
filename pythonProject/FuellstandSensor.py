import RPi.GPIO as GPIO

class FuellstandSensor:
    def __init__(self, pin):
        self.pin = pin
        GPIO.setup(self.pin, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)

    def get_water_level(self):
        return GPIO.input(self.pin)

    def is_water_low(self):
        return self.get_water_level() == 0
