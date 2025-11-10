import smbus2
import bme280
import time

class BME280Sensor:
    def __init__(self, port, address):
        self.port = port
        self.address = address
        self.bus = smbus2.SMBus(self.port)
        self.calibration_params = bme280.load_calibration_params(self.bus, self.address)

    def read_bme280_data(self):
        data = bme280.sample(self.bus, self.address, self.calibration_params)
        temperature = data.temperature
        humidity = data.humidity
        pressure = data.pressure
        return temperature, humidity, pressure
