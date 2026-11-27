# ---- Broker ----
BROKER = "localhost"
PORTA = 1883
QOS = 1                      # QoS das leituras (decisão da Fase I)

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

# ---- Valores simulados de cada leitura: (mínimo, máximo) ----
# Suposição minha: valores normais de um aquário de água doce
VALORES = {"nivel": (70, 90), "temperatura": (23, 26), "ph": (6.8, 7.6)}