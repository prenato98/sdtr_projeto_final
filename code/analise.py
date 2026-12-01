import csv
import glob
import statistics
import config

#Calcula as estatísticas de uma lista de latências
def estatisticas(valores):
    ordenados = sorted(valores)
    minimo = ordenados[0]
    maximo = ordenados[-1]
    media = statistics.mean(ordenados)
    #Percentil 99: o valor abaixo do qual ficam 99% das medições
    p99 = ordenados[int(0.99 * (len(ordenados) - 1))]
    #Jitter: desvio padrão das latências (o quanto variam em torno da média)
    jitter = statistics.pstdev(ordenados)
    return minimo, media, p99, maximo, jitter

#T1: junta as medições de todas as corridas, por parâmetro e por local (A ou B)
latencias = {}
for ficheiro in sorted(glob.glob("results/medicoes?.csv")):
    with open(ficheiro, newline="") as f:
        for linha in csv.DictReader(f):
            chave = (linha["parametro"], linha["local"])
            if chave not in latencias:
                latencias[chave] = []
            latencias[chave].append(float(linha["latencia_ms"]))

print("T1: latência até à central (ms) e prazos cumpridos")
for parametro in config.PERIODO_S:
    for local in ["A", "B"]:
        valores = latencias[(parametro, local)]
        minimo, media, p99, maximo, jitter = estatisticas(valores)
        prazo_ms = config.PRAZO_S[parametro] * 1000
        cumpridos = 0
        for v in valores:
            if v <= prazo_ms:
                cumpridos = cumpridos + 1
        percentagem = 100 * cumpridos / len(valores)
        print(parametro, local, "n =", len(valores),
              "min =", round(minimo), "media =", round(media),
              "p99 =", round(p99), "max =", round(maximo),
              "jitter =", round(jitter, 1),
              "prazo", prazo_ms, "ms cumprido em", round(percentagem, 1), "%")

#T3: tempo desde o início da leitura até à notificação, só dos alarmes de limite
tempos_t3 = {"A": [], "B": []}
for ficheiro in sorted(glob.glob("results/alarmes?.csv")):
    with open(ficheiro, newline="") as f:
        for linha in csv.DictReader(f):
            if linha["tipo"] == "limite":
                if int(linha["aquario"]) in config.AQUARIOS_LOCAL_A:
                    local = "A"
                else:
                    local = "B"
                tempos_t3[local].append(float(linha["latencia_ate_notificacao_ms"]))

print()
print("T3: tempo até à notificação (ms)")
for local in ["A", "B"]:
    valores = tempos_t3[local]
    minimo, media, p99, maximo, jitter = estatisticas(valores)
    print(local, "n =", len(valores), "min =", round(minimo), "media =", round(media),
          "p99 =", round(p99), "max =", round(maximo))

#T4: nó 010 parado, tempo desde a última mensagem até à notificação
print()
print("T4: nó 010 parado, tempo até à notificação (ms)")
with open("results/alarmes_t4.csv", newline="") as f:
    for linha in csv.DictReader(f):
        if linha["tipo"] == "no_parado" and linha["aquario"] == "010":
            print(linha["parametro"], round(float(linha["latencia_ate_notificacao_ms"])), "ms")