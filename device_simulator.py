import paho.mqtt.client as mqtt
import psutil
import time
import json

BROKER = "192.168.178.55"
PORT = 1885
TOPIC = "fabbrica/raspberry/telemetria"

def get_temp():
    temps = psutil.sensors_temperatures().get("cpu_thermal")
    return temps[0].current if temps else 0

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, client_id="raspberry-pi")

print("Pubblicando dati ogni 5 secondi...")
while True:
    try:
        if not client.is_connected():
            client.connect(BROKER, PORT)
            client.loop_start()
        payload = {
            "cpu": psutil.cpu_percent(),
            "ram": psutil.virtual_memory().percent,
            "temp": get_temp()
        }
        client.publish(TOPIC, json.dumps(payload))
        print(payload)
    except Exception as e:
        print(f"Errore: {e}")
    time.sleep(5)
