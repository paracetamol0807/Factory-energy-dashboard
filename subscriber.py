import paho.mqtt.client as mqtt
import json
import csv
import os

THRESHOLD = 500  # watts

def on_message(client, userdata, msg):
    data = json.loads(msg.payload)
    power = data["power_w"]
    machine = data["machine"]

    # 1. Save to CSV
    file = "energy_log.csv"
    write_header = not os.path.exists(file)
    with open(file, "a", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["timestamp", "machine", "power_w"])
        if write_header:
            writer.writeheader()
        writer.writerow(data)

    # 2. Smart Alert  
    if power > THRESHOLD:
        print(f"⚠️  HIGH POWER ALERT: {power}W at {machine} — Immediate Action Required!")
    else:
        print(f"{machine}: {power}W — Normal")

client = mqtt.Client()
client.on_message = on_message
client.connect("localhost", 1883)
client.subscribe("factory/energy")
client.loop_forever()