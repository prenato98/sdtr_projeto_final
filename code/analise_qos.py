import csv
import statistics

#Compara a latência do nível até à central para cada nível de QoS
for qos in [0, 1, 2]:
    valores = []
    with open("results/medicoes_qos" + str(qos) + ".csv", newline="") as f:
        for linha in csv.DictReader(f):
            if linha["parametro"] == "nivel":
                valores.append(float(linha["latencia_ms"]))
    valores.sort()
    #Percentil 99: o valor abaixo do qual ficam 99% das medições
    p99 = valores[int(0.99 * (len(valores) - 1))]
    print("QoS", qos, "nivel n =", len(valores),
          "min =", round(valores[0]),
          "media =", round(statistics.mean(valores)),
          "p99 =", round(p99),
          "max =", round(valores[-1]),
          "jitter =", round(statistics.pstdev(valores), 1))