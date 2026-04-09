# simulator.py — core logic
import random, time
from datetime import datetime

MACHINES = ['Machine_1','Machine_2','Machine_3','Machine_4','Machine_5']

def generate_reading(machine_id):
    power = round(random.uniform(200, 700), 2)
    ts    = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    return {"machine": machine_id, "power_w": power, "timestamp": ts}

while True:
    for m in MACHINES:
        data = generate_reading(m)
        print(data)   # we'll replace this with MQTT publish next
    time.sleep(2)