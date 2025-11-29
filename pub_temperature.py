import paho.mqtt.client as mqtt
import time
import random

client = mqtt.Client()
client.connect("localhost", 1883, 60)

student_id = "12220444"

while True:
    temp = random.randint(20, 35)
    message = f"Temp: {temp}C | ID: {student_id}"
    client.publish("sensors/temperature", message)
    print("Published:", message)
    time.sleep(2)
