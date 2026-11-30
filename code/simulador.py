#Bibliotecas: random (para gerar atraso aleatório no arranque), threading (para correr 10 nós ao mesmo tempo), time (para criar esperas)
import random
import threading
import time

#Ficheiros do projeto: config (parâmetros do sistema) e no_aquarios (o nó de cada aquário)
import config
import no_aquarios

# Diz se o aquário está no local A ou no B, a partir das listas do config.
def local_do_aquario(numero):
    if numero in config.AQUARIOS_LOCAL_A:
        return "A"
    return "B"

# O que cada nó faz: espera um pouco (cada ESP32 arranca no seu momento) e depois corre o ciclo do nó.
def arrancar_no(numero, duracao_s):
    #Delay aleatório de arranque entre nós
    time.sleep(random.uniform(0, config.ARRANQUE_MAX_S))
    local = local_do_aquario(numero)
    #Função dos nós a trabalhar do "no_aquarios.py"
    no_aquarios.correr_no_aquario(numero, local, duracao_s)

#Simulação
if __name__ == "__main__":
    #Duração da Simulação
    duracao_s = 120
    #Lista para guardar todos os 10 nós
    nos_aquario = []

    # Cria e arranca um nó por aquário, todos ao mesmo tempo.
    for numero in range(1, config.NUM_AQUARIOS + 1):
        no = threading.Thread(target=arrancar_no, args=(numero, duracao_s))
        no.start()
        nos_aquario.append(no)

    # Espera que todos terminem.
    for no in nos_aquario:
        no.join()

    print("Simulação terminada")