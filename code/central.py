#Importação da biblioteca MQTT (comunicação com o broker), time (para medir o tempo de transmissão de mensagens), csv (para registar cada envio de mensagens), threading (para correr 10 nós ao mesmo tempo), datetime (para incorporar as timestamps nas notificações) e queue (para simular o tempo de envio entre broker e central e processamentos da central)
import paho.mqtt.client as mqtt
import time
import csv
import threading
from datetime import datetime
import queue

#Ficheiros do projeto: config (parâmetros do sistema)
import config

#Ficheiro com o histórico das leituras recebidas
ficheiro_csv = open("results/medicoes_qos1.csv", "w", newline="", encoding="utf-8")
escritor_csv = csv.writer(ficheiro_csv)
escritor_csv.writerow(["aquario", "especie", "local", "parametro", "valor", "latencia_ms", "fora_dos_limites", "alarme"])

#Ficheiro com o histórico das notificações (alarmes)
ficheiro_alarmes = open("results/alarmes_qos1.csv", "w", newline="", encoding="utf-8")
escritor_alarmes = csv.writer(ficheiro_alarmes)
escritor_alarmes.writerow(["id", "hora", "aquario", "especie", "parametro", "valor", "tipo", "latencia_ate_notificacao_ms"])
#Número da próxima notificação
contador_alarmes = 0

#Variável para guardar o estado dos alarmes (histerese)
alarme_on = {}

#Instante da última mensagem recebida de cada sensor (em ns) e estado de silêncio de cada um
ultima_rececao = {}
silencioso = {}

#Fila onde as mensagens esperam pela vez de serem processadas pela central
fila_mensagens = queue.Queue()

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
        #Nos alarmes de valor conta-se desde o início da leitura; nos nós parados, desde a última mensagem
    referencia = "desde o início da leitura"
    if tipo == "no_parado":
        referencia = "desde a última mensagem"
    print(f"NOTIFICAÇÃO #{id_alarme}: aquário {numero} ({especie}), {parametro} = {valor}, {hora} [{latencia_ms:.0f} ms {referencia}]")
    #Inserção da notificação enviada no CSV
    escritor_alarmes.writerow([id_alarme, hora, numero, especie, parametro, valor, tipo, round(latencia_ms, 3)])
    ficheiro_alarmes.flush()

#Corre numa thread à parte: de 5 em 5 segundos verifica se há sensores em silêncio e quais
def ciclo_verificacao():
    global contador_alarmes
    while True:
        #Delay de 5 segundos
        time.sleep(config.VERIFICACAO_S)
        #Definição de variável do instante atual
        agora = time.perf_counter_ns()
        #Cria uma lista temporária para receber todas as últimas receções
        for aq_parametro in list(ultima_rececao):
            #Separação dos dados em "número de aquário" e "nome do parâmetro"
            numero, parametro = aq_parametro
            #Cálculo do tempo de silêncio do nó
            silencio_s = (agora - ultima_rececao[aq_parametro]) / 1000000000
            #Tempo máximo de silêncio (3*período do parâmetro)
            limite_s = config.PERIODOS_SILENCIO * config.PERIODO_S[parametro]
            #Condição: passaram 3 períodos sem mensagem e ainda não foi enviado aviso
            if silencio_s > limite_s and not silencioso.get(aq_parametro, False):
                silencioso[aq_parametro] = True
                especie = config.ESPECIE_AQUARIO[int(numero)]
                #Alerta de nó silencioso
                print(f"NÓ PARADO: aquário {numero} ({especie}), {parametro} sem mensagens há {silencio_s:.1f} s")
                #Cria id de notificação
                contador_alarmes = contador_alarmes + 1
                #A notificação é enviada após o atraso do serviço de notificação, sem parar o funcionamento da central
                threading.Timer(config.NOTIFICACAO_S, enviar_notificacao, args=(contador_alarmes, numero, especie, parametro, "-", "no_parado", ultima_rececao[aq_parametro])).start()

#Ativa quando recebe uma mensagem
def tratar_mensagem(msg):
    global contador_alarmes
    #Instante em que a central termina de receber e processar a mensagem (inclui a rede e o processamento simulados)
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

    #Criação de identificador número de aquário-parametro
    aq_parametro = (numero, parametro)
    #Guarda a hora desta mensagem
    ultima_rececao[aq_parametro] = tempo_rececao
    #Se o sensor estava em silêncio, volta a receber
    if silencioso.get(aq_parametro, False):
        silencioso[aq_parametro] = False
        print(f"RETOMOU: aquário {numero}, {parametro} voltou a enviar")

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

#Chega do broker: simula a rede broker-central e põe a mensagem na fila
def on_message(client, userdata, msg):
    threading.Timer(config.REDE_BROKER_CENTRAL_S, fila_mensagens.put, args=(msg,)).start()

#Processa as mensagens da fila, uma de cada vez, como a central real
def processar_mensagens():
    while True:
        msg = fila_mensagens.get()
        parametro = msg.topic.split("/")[2]
        time.sleep(config.PROCESSAMENTO_CENTRAL_S[parametro])
        tratar_mensagem(msg)

# Cria o cliente MQTT: é a central de alarmes.
central = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
# Diz à biblioteca quais as funções a chamar em cada situação.
central.on_connect = on_connect
central.on_message = on_message
#Liga central ao broker, no mesmo computador
central.connect("localhost", 1883)

#Fica sempre à espera de mensagens e permite interromper com Ctrl+C sem mostrar erros
try:
    #Arranca o processamento de mensagens numa thread à parte (daemon: termina com o programa)
    threading.Thread(target=processar_mensagens, daemon=True).start()
    #Arranca a verificação dos nós em silêncio numa thread à parte (daemon: termina com o programa)
    threading.Thread(target=ciclo_verificacao, daemon=True).start()
    central.loop_forever()
except KeyboardInterrupt:
    pass

ficheiro_csv.close()
ficheiro_alarmes.close()