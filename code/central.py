#Importação da biblioteca MQTT
import paho.mqtt.client as mqtt

#Importação da biblioteca MQTT
def on_connect(client, userdata, flags, reason_code, properties):
    print("Central ligada ao broker:", reason_code)
    client.subscribe("aquario/+/nivel", qos=1)
    client.subscribe("aquario/+/ph", qos=1)
    client.subscribe("aquario/+/temperatura", qos=1)

def on_message(client, userdata, msg):
    print("Recebido:", msg.topic, msg.payload.decode())

central = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
central.on_connect = on_connect
central.on_message = on_message
central.connect("localhost", 1883)

try:
    central.loop_forever()
except KeyboardInterrupt:
    pass