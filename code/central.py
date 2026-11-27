#Importação da biblioteca MQTT (comunicação com o broker) e time (para medir o tempo de transmissão de mensagens)
import paho.mqtt.client as mqtt
import time

#Corre quando a ligação ao broker fica estabelecida. A subscrição é feita aqui para ser refeita se a ligação se perder e voltar.
def on_connect(client, userdata, flags, reason_code, properties):
    print("Central ligada ao broker:", reason_code)
    #Subscrição da central a qualquer aquário ("+") para receber o nível, ph e temperatura da água 
    client.subscribe("aquario/+/nivel", qos=1)
    client.subscribe("aquario/+/ph", qos=1)
    client.subscribe("aquario/+/temperatura", qos=1)

#Ativa quando recebe uma mensagem
def on_message(client, userdata, msg):
    #recebe informação do tempo antes do resto da função, para o tempo de processamento da função não ter influência no resultado
    tempo_rececao = time.perf_counter_ns()
    #Conteúdo chega em bytes e é decodificado para string. O split separa os valores do tempo, para ambas poderem ser trabalhadas. [0] é o valor e [1] é o instante de envio. 
    partes = msg.payload.decode().split(";")
    valor = partes[0]
    #Latência = tempo de chegada de informação - tempo de envio. O resultado é dividido por 1 milhão para converter de nano para milissegundos.
    latencia_ms = (tempo_rececao - int(partes[1]))/ 1000000
    #Mostra o tópico, o valor e a latência
    print("Recebido:", msg.topic, valor, f"({latencia_ms:.3f} ms)")

# Cria o cliente MQTT: é a central de alarmes.
central = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
# Diz à biblioteca quais as funções a chamar em cada situação.
central.on_connect = on_connect
central.on_message = on_message
#Liga central ao broker, no mesmo computador
central.connect("localhost", 1883)

#Fica sempre à espera de mensagens e permite interromper com Ctrl+C sem mostrar erros
try:
    central.loop_forever()
except KeyboardInterrupt:
    pass