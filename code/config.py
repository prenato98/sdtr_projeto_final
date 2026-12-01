# ---- Broker ----
BROKER = "localhost"
PORTA = 1883
QOS = 1                      # QoS das leituras (decisão da Fase I)
#QOS = 0                      # QoS Teste 9
#QOS = 2                      # QoS Teste 9

# ---- Aquários ----
NUM_AQUARIOS = 10
AQUARIOS_LOCAL_A = [1, 2, 3]                # 3 aquários junto ao router
AQUARIOS_LOCAL_B = [4, 5, 6, 7, 8, 9, 10]   # 7 aquários com Wi-Fi mais fraco

# ---- Período de cada leitura (segundos) ----
PERIODO_S = {"nivel": 5, "temperatura": 30, "ph": 60}

# ---- Quanto demora o sensor a medir (segundos) ----
LEITURA_S = {"nivel": 0.060, "temperatura": 0.750, "ph": 1.0}

# ---- Atraso do Wi-Fi em ms (arredondado às décimas): (mínimo, média, máximo), medido na Fase I ----
WIFI_MS = {"A": (2.1, 16.7, 26.7), "B": (1.9, 29.4, 126.0)}

# ---- Prazo D de cada parâmetro (segundos), da tabela da Fase I ----
PRAZO_S = {"nivel": 3, "temperatura": 5, "ph": 30}

# ---- Nó em silêncio: quantos períodos sem mensagem ----
PERIODOS_SILENCIO = 3

# ---- Cada nó arranca num momento aleatório entre 0 e este valor (segundos) ----
ARRANQUE_MAX_S = 5

# ---- Tempo de processamento do ESP32 por leitura (segundos), da Tabela 4 da Fase I ----
PROCESSAMENTO_S = {"nivel": 0.030, "temperatura": 0.060, "ph": 0.100}

# ---- Resto da cadeia (s), da Tabela 3 da Fase I (estimativa) ----
REDE_BROKER_CENTRAL_S = 0.050
PROCESSAMENTO_CENTRAL_S = {"nivel": 0.030, "temperatura": 0.040, "ph": 0.060}
NOTIFICACAO_S = 0.400

# Limites de alarme por espécie (mínimo, máximo). Temperatura e pH: zooplus.pt (artigo "Peixes de aquário: as dez espécies favoritas"); Nível: suposição, porque o artigo não o refere.
LIMITES_ESPECIE = {
    "guppy":     {"nivel": (75, 95), "temperatura": (24, 27), "ph": (6.0, 7.5)},
    "neon":      {"nivel": (75, 95), "temperatura": (20, 26), "ph": (5.0, 6.8)},
    "platy":     {"nivel": (75, 95), "temperatura": (22, 28), "ph": (7.0, 8.0)},
    "molly":     {"nivel": (75, 95), "temperatura": (24, 28), "ph": (7.2, 8.2)},
    "corydora":  {"nivel": (75, 95), "temperatura": (22, 28), "ph": (7.0, 8.0)},
    "disco":     {"nivel": (75, 95), "temperatura": (26, 30), "ph": (5.0, 7.8)},
    "betta":     {"nivel": (75, 95), "temperatura": (24, 30), "ph": (6.0, 7.5)},
    "anjo":      {"nivel": (75, 95), "temperatura": (24, 30), "ph": (6.0, 7.5)},
    "ramirezi":  {"nivel": (75, 95), "temperatura": (24, 28), "ph": (5.0, 7.0)},
    "zebra":     {"nivel": (75, 95), "temperatura": (20, 26), "ph": (6.0, 7.8)},
}

# Espécie de cada aquário (a distribuição é escolha tua)
ESPECIE_AQUARIO = {1: "guppy", 2: "neon", 3: "platy", 4: "molly", 5: "corydora",
                   6: "disco", 7: "betta", 8: "anjo", 9: "ramirezi", 10: "zebra"}

# Devolve (mínimo, máximo) de um parâmetro para um dado aquário
def limites(numero, parametro):
    especie = ESPECIE_AQUARIO[numero]
    return LIMITES_ESPECIE[especie][parametro]

# Quanto o valor pode variar de uma leitura para a seguinte: 10% (nível) e 5% (temperatura e pH) da diferença entre os limites máximo e mínimo (Nível: 2 pontos percentuais, Temperatura: entre 0.15ºC e 0.3ºC, pH: entre 0.05 e 0.14). Suposição de simulação: a temperatura e o pH mudam devagar, o nível muda mais depressa.
PASSO_VALOR = {"nivel": 0.10, "temperatura": 0.05, "ph": 0.05}

# Eventos forçados para o teste T3: (aquário, parâmetro): (instante da simulação em s, valor forçado)
#EVENTOS_FORCADOS = {}
EVENTOS_FORCADOS = {(1,"nivel"):(20,60.0),(2,"nivel"):(25,60.0),(3,"nivel"):(30,60.0),(4,"nivel"):(35,60.0),(5,"nivel"):(40,60.0),(6,"nivel"):(45,60.0),(7,"nivel"):(50,60.0),(8,"nivel"):(55,60.0),(9,"nivel"):(60,60.0),(10,"nivel"):(65,60.0)}

# Margem de histerese: o valor só é dado como normal quando volta para dentro dos limites por uma margem de segurança (5% da diferença entre os limites máximo e mínimo - Nível: 1 ponto percentual, Temperatura: entre 0.15ºC e 0.3ºC, pH: entre 0.05 e 0.14)
HISTERESE = 0.05

# Tempo de verificação de nós silenciosos
VERIFICACAO_S = 5

# Teste T4: aquário que deixa de enviar: (instante em que pára, instante em que volta a enviar), em segundos desde o arranque do nó. Com None, nunca volta a enviar.
PARAGENS_NO = {}
#PARAGENS_NO = {10: (10, None)}