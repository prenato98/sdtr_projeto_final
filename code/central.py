#Importação da biblioteca MQTT (comunicação com o broker), time (para medir o tempo de transmissão de mensagens), csv (para registar cada envio de mensagens), threading (para correr 10 nós ao mesmo tempo) e datetime (para incorporar as timestamps nas notificações)
import paho.mqtt.client as mqtt
import time
import csv
import threading
from datetime import datetime

#Ficheiros do projeto: config (parâmetros do sistema)
import config

#Ficheiro com o histórico das leituras recebidas
ficheiro_csv = open("results/medicoes.csv", "w", newline="", encoding="utf-8")
escritor_csv = csv.writer(ficheiro_csv)
escritor_csv.writerow(["aquario", "especie", "local", "parametro", "valor", "latencia_ms", "fora_dos_limites", "alarme"])

#Ficheiro com o histórico das notificações (alarmes)
ficheiro_alarmes = open("results/alarmes.csv", "w", newline="", encoding="utf-8")
escritor_alarmes = csv.writer(ficheiro_alarmes)
escritor_alarmes.writerow(["id", "hora", "aquario", "especie", "parametro", "valor", "tipo", "latencia_ate_notificacao_ms"])
#Número da próxima notificação
contador_alarmes = 0

#Variável para guardar o estado dos alarmes (histerese)
alarme_on = {}

#Corre quando a ligação ao broker fica estabelecida. A subscrição é feita aqui para ser refeita se a ligação se perder e voltar.
def on_connect(client, userdata, flags, reason_code, properties):
    print("Central ligada ao broker:", reason_code)
    #Subscrição da central a qualquer aquário ("+") para receber o nível, ph e temperatura da água 
    client.subscribe("aquario/+/nivel", qos=1)
    client.subscribe("aquario/+/ph", qos=1)
    client.subscribe("aquario/+/temperatura", qos=1)

#Envia a notificação (corre depois do atraso simulado do serviço de notificação)
def enviar_notificacao(id_alarme, numero, especie, parametro, valor, tipo, tempo_inicio_ns):
    #Tempo desde o início da leitura até a notificação sair da central
    latencia_ms = (time.perf_counter_ns() - tempo_inicio_ns) / 1000000
    #Hora atribuída pela central
    hora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    #Output da notificação
    print(f"NOTIFICAÇÃO #{id_alarme}: aquário {numero} ({especie}), {parametro} = {valor}, {hora} [{latencia_ms:.0f} ms desde o início da leitura]")
    #Inserção da notificação enviada no CSV
    escritor_alarmes.writerow([id_alarme, hora, numero, especie, parametro, valor, tipo, round(latencia_ms, 3)])
    ficheiro_alarmes.flush()

#Ativa quando recebe uma mensagem
def on_message(client, userdata, msg):
    global contador_alarmes
    #recebe informação do tempo antes do resto da função, para o tempo de processamento da função não ter influência no resultado
    tempo_rececao = time.perf_counter_ns()
    #Conteúdo chega em bytes e é decodificado para string. O split separa os valores do tempo, para ambas poderem ser trabalhadas. [0] é o valor e [1] é o instante de envio. 
    partes = msg.payload.decode().split(";")
    #O valor passa a número, para poder ser comparado com os limites
    valor = float(partes[0])
    #Latência = tempo de chegada de informação - tempo de envio. O resultado é dividido por 1 milhão para converter de nano para milissegundos.
    latencia_ms = (tempo_rececao - int(partes[1]))/ 1000000
    #Separação do texto do tópico para obter informação isolada relativamente à espécie que está no aquário
    partes_topico = msg.topic.split("/")
    numero = partes_topico[1]
    parametro = partes_topico[2]
    #Mostra o tópico, o valor e a latência
    print("Recebido:", msg.topic, valor, f"({latencia_ms:.3f} ms)")
    #Vai buscar os limites de parâmetro para cada espécie
    minimo, maximo = config.limites(int(numero), parametro)
    #Vai buscar a espécie correspondente ao número do aquário
    especie = config.ESPECIE_AQUARIO[int(numero)]

    #Criação de identificador múmero de aquário-parametro
    aq_parametro = (numero, parametro)
    fora_dos_limites = valor < minimo or valor > maximo
    margem_histerese = (maximo - minimo) * config.HISTERESE
    normalizar_hist = valor >= minimo + margem_histerese and valor <= maximo - margem_histerese

    #Verificação de ativação de alarme
    alarme_ativo = alarme_on.get(aq_parametro, False)
    #Deteção se houve ou não alarme - para CSV
    alarme_novo = "nao"
    #Ativar alarme se estiver fora dos limites e o alarme não estiver ativo
    if fora_dos_limites and not alarme_ativo:
        alarme_on[aq_parametro] = True
        alarme_novo = "sim"
        print(f"ALARME: aquário {numero} ({especie}), {parametro} = {valor} fora dos limites ({minimo} a {maximo}) [{latencia_ms:.0f} ms desde o início da leitura]")
        contador_alarmes += 1
        #A notificação é enviada após o atraso do serviço de notificação, sem parar o funcionamento da central
        threading.Timer(config.NOTIFICACAO_S, enviar_notificacao, args=(contador_alarmes, numero, especie, parametro, valor, "limite", int(partes[1]))).start()

    #Valores voltaram a estar dentro dos limites
    if normalizar_hist and alarme_ativo:
        alarme_on[aq_parametro] = False
        print(f"NORMAL: aquário {numero} ({especie}), {parametro} = {valor} voltou aos limites")

    #Deteção do local - para CSV
    local = "B"
    if int(numero) in config.AQUARIOS_LOCAL_A:
        local = "A"
    #Deteção dos limites - para CSV
    fora = "nao"
    if fora_dos_limites:
        fora = "sim"
    escritor_csv.writerow([numero, especie, local, parametro, valor, round(latencia_ms, 3), fora, alarme_novo])
    ficheiro_csv.flush()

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

ficheiro_csv.close()
ficheiro_alarmes.close()