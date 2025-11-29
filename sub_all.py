import paho.mqtt.client as mqtt

def on_message(client, userdata, msg):
    print(f"Received from {msg.topic}: {msg.payload.decode()}")

client = mqtt.Client()
client.on_message = on_message

client.connect("localhost", 1883, 60)
client.subscribe("sensors/#")

print("Listening to all topics...")
client.loop_forever()
