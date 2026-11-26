import paho.mqtt.client as mqtt

no_aquario = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
no_aquario.connect("localhost", 1883)
no_aquario.loop_start()

info = no_aquario.publish("aquario/007/nivel", "80", qos=1)
info.wait_for_publish()
print("Leitura enviada")

no_aquario.disconnect()
no_aquario.loop_stop()