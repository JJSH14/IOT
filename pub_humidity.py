import paho.mqtt.client as mqtt
import time
import random

client = mqtt.Client()
client.connect("localhost", 1883, 60)

student_id = "12220444"

while True:
    humidity = random.randint(40, 90)
    message = f"Humidity: {humidity}% | ID: {student_id}"
    client.publish("sensors/humidity", message)
    print("Published:", message)
    time.sleep(2)
