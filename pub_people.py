import paho.mqtt.client as mqtt
import time
import random

client = mqtt.Client()
client.connect("localhost", 1883, 60)

student_id = "12220444"

while True:
    people = random.randint(0, 15)
    message = f"People Count: {people} | ID: {student_id}"
    client.publish("sensors/people", message)
    print("Published:", message)
    time.sleep(2)
