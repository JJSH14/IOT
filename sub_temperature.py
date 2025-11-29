import paho.mqtt.client as mqtt

def on_message(client, userdata, msg):
    print("Temperature:", msg.payload.decode())

client = mqtt.Client()
client.on_message = on_message

client.connect("localhost", 1883, 60)
client.subscribe("sensors/temperature")

print("Listening to temperature...")
client.loop_forever()
