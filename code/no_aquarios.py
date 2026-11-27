#Importação da biblioteca MQTT (comunicação com o broker) e time (para medir o tempo de transmissão de mensagens)
import paho.mqtt.client as mqtt
import time

#Cria o cliente MQTT do nó do aquário
no_aquario = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
#Liga o nó ao broker alojado localmente na porta 1883
no_aquario.connect("localhost", 1883)
# Arranca a função que trata de enviar e receber mensagens.
no_aquario.loop_start()

#Variável que guarda o instante de envio
tempo_envio = time.perf_counter_ns()
#Publica a leitura, em QoS1 de valores de nível no tópico do aquário 007, com informação do instante de envio
info = no_aquario.publish("aquario/007/nivel", "80;" + str(tempo_envio), qos=1)
# Espera até o broker confirmar que recebeu (é a confirmação do QoS 1).
info.wait_for_publish()
print("Leitura enviada")

#Termina a ligação
no_aquario.disconnect()
no_aquario.loop_stop()