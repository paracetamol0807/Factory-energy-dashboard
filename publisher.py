import paho.mqtt.client as mqtt
import random, time, json

client = mqtt.Client()
client.connect("localhost", 1883)

while True:
    for i in range(1, 4):
        payload = json.dumps({
            "machine": f"Machine #{i}",
            "power_w": round(random.uniform(300, 700), 2),
            "timestamp": time.time()
        })
        client.publish("factory/energy", payload)
    time.sleep(2)