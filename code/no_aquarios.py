#Importação da biblioteca MQTT (comunicação com o broker), time (para medir o tempo de transmissão de mensagens) e random (para gerar valores aleatórios de atraso, próximo valor de parâmetro)
import paho.mqtt.client as mqtt
import time
import random

#Ficheiros do projeto: config (parâmetros do sistema)
import config

#Definir atraso de rede para um aquário no local A ou B
def atraso_wifi_s(local):
    #Define o mínimo, média e máximo, consoante o registado no WIFI_MS do config.py
    minimo, media, maximo = config.WIFI_MS[local]
    #Criação de atraso aleatório exponencial. A diferença entre a média e o mínimo é quanto um atraso fica acima do mínimo. Impede também que haja valores abaixo do mínimo.
    atraso_ms = minimo + random.expovariate(1 / (media - minimo))
    return atraso_ms / 1000

#Leitura completa já com atraso do wi-fi
def ler_e_enviar(no_aquario, numero, local, parametro, valor_atual):
    tempo_inicio = time.perf_counter_ns()
    #O tempo que o sensor de determinado parâmetro demora a medir
    time.sleep(config.LEITURA_S[parametro])
    # o ESP32 processa a leitura
    time.sleep(config.PROCESSAMENTO_S[parametro])
    #Limites desse parâmetro, para a espécie deste aquário
    minimo, maximo = config.limites(numero, parametro)
    #A velocidade de mudança dos valores do parâmetro
    passo = (maximo - minimo) * config.PASSO_VALOR[parametro]
    #Geração aleatória do próximo valor, se vai aumentar ou diminuir
    valor_atual[parametro] = valor_atual[parametro] + random.uniform(-passo, passo)
    #Arredondamento a duas casas decimais
    valor = round(valor_atual[parametro], 2)
    #Atraso simulado baseado em testes reais de latências de Wi-fi
    time.sleep(atraso_wifi_s(local))
    topico = f"aquario/{numero:03d}/{parametro}"
    mensagem = str(valor) + ";" + str(tempo_inicio)
    no_aquario.publish(topico, mensagem, qos=config.QOS)

#Um nó de aquário, que corre durante x tempo ou para sempre (duracao_s = X ou duracao_s = None)
def correr_no_aquario(numero, local, duracao_s):
    #Cria o cliente MQTT deste nó, com nome de identificação distinto
    no_aquario = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, client_id = f"aquario{numero:03d}")
    no_aquario.connect(config.BROKER, config.PORTA)
    #Arranca a função que trata de enviar e receber mensagens.
    no_aquario.loop_start()
    #Guarda a hora de arranque em segundos
    inicio = time.perf_counter()
    #Configura para cada parâmetro o próximo envio
    proxima = {}
    for parametro in config.PERIODO_S:
        proxima[parametro] = inicio
    #Definição do valor atual de cada parâmetro (é o valor médio dos seus limites)    
    valor_atual = {}
    #Lista de valores forçados neste nó
    valores_forcados = []
    for parametro in config.PERIODO_S:
        minimo, maximo = config.limites(numero, parametro)
        valor_atual[parametro] = (minimo + maximo) / 2
    #Janela de paragem deste nó, se houver (None se este nó não pára)
    paragem = config.PARAGENS_NO.get(numero)
    #Diz se o nó está parado neste momento
    parado = False
    #Repete durante o tempo definido
    while duracao_s is None or time.perf_counter() - inicio < duracao_s:
        #Teste T4: dentro da janela de paragem o nó não lê nem envia
        #Verifica quanto tempo passou desde o arranque do nó
        decorrido = time.perf_counter() - inicio
        #Verifica se tem tempo de paragem definido
        if paragem is not None:
            #Separa em dois valores: o de início de paragem e fim de paragem/retoma
            para_em, retoma_em = paragem
            #Verifica se está dentro do tempo de paragem e se há retoma. O nó fica parado se o decorrido for inferior ao tempo de retoma ou se não houver tempo de retoma. 
            if decorrido >= para_em and (retoma_em is None or decorrido < retoma_em):
                #Verifica o estado da variável parado
                if not parado:
                    #Envia informação de paragem
                    print("Nó", numero, "parou de enviar")
                    #Troca o estado para parado, para enviar informação apenas uma vez
                    parado = True
                time.sleep(0.01)
                continue
            #Verifica se já chegou ao instante de retoma e reativa se o estado do nó for "parado"
            if parado:
                print("Nó", numero, "voltou a enviar")
                parado = False
                #Acertar a hora marcada
                for parametro in config.PERIODO_S:
                    proxima[parametro] = time.perf_counter()
        # Vê cada parâmetro, um de cada vez (como o ESP32, que lê à vez).
        for parametro in config.PERIODO_S:
            #Chegando ao período do parâmetro, lê o sensor e envia a leitura
            if time.perf_counter() >= proxima[parametro]:
                aq_numero = (numero, parametro)
                if aq_numero in config.EVENTOS_FORCADOS and aq_numero not in valores_forcados:
                    instante, valor_forcado = config.EVENTOS_FORCADOS[aq_numero]
                    if time.perf_counter() - inicio >= instante:
                        valor_atual[parametro] = valor_forcado
                        valores_forcados.append(aq_numero)
                ler_e_enviar(no_aquario, numero, local, parametro, valor_atual)
                #Define a hora da leitura seguinte somando o período à hora marcada anteriormente
                proxima[parametro] += config.PERIODO_S[parametro]
        time.sleep(0.01)
    #Termina a ligação
    no_aquario.disconnect()
    no_aquario.loop_stop()

# Teste: o aquário 7 (local B) corre durante 70 segundos.
if __name__ == "__main__":
    correr_no_aquario(7, "B", duracao_s=70)