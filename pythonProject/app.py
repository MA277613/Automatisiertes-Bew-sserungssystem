from flask import Flask, render_template, jsonify
from sensors import FuellstandSensor, Pumpe, BME280Sensor
import main

app = Flask(__name__)


@app.route('/')
def home():
    return render_template("homeseite.html")


@app.route('/htmlseite')
def htmlseite():
    water_level = main.fuellstand_sensor.get_water_level()
    temperature, humidity, pressure = main.bme280_sensor.read_bme280_data()

    print("Soil Moisture:", main.pumpe.is_soil_notwet())
    print("Water Level:", main.fuellstand_sensor.is_water_low())

    if main.pumpe.is_soil_notwet() and main.fuellstand_sensor.is_water_low():
        print("Activating pump...")
        main.pumpe.water_plant()
        print("Pump activated!")

    response_data = {
        'water_level': water_level,
        'temperature': temperature,
        'humidity': humidity,
        'pressure': pressure,
        'is_soil_not_wet': main.pumpe.is_soil_notwet(),
        'pumpe_status': main.pumpe.get_pump_status()
    }

    return jsonify(response_data)


@app.route('/toggle_pumpe', methods=['POST'])
def toggle_pumpe():
    return jsonify({'message': 'This endpoint is not used for automatic pump control.'})


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)



Pumpe.cleanup_gpio()