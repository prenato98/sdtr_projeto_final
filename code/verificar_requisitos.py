import csv
import glob
import math
import config

#R1 e R2: cada aquário enviou os 3 parâmetros, o número esperado de vezes numa corrida de 120 s
for ficheiro in sorted(glob.glob("results/medicoes?.csv")):
    contagem = {}
    with open(ficheiro, newline="") as f:
        for linha in csv.DictReader(f):
            chave = (linha["aquario"], linha["parametro"])
            contagem[chave] = contagem.get(chave, 0) + 1
    erros = 0
    for aquario in range(1, 11):
        for parametro in config.PERIODO_S:
            esperado = math.ceil(120 / config.PERIODO_S[parametro])
            obtido = contagem.get((f"{aquario:03d}", parametro), 0)
            if obtido != esperado:
                erros = erros + 1
                print(ficheiro, "aquário", aquario, parametro, "esperado", esperado, "obtido", obtido)
    if erros == 0:
        print(ficheiro, "R1 e R2: OK")
    else:
        print(ficheiro, "R1 e R2:", erros, "erros")

#R5: cada notificação tem id, hora, aquário, parâmetro e valor, e os ids não se repetem
for ficheiro in sorted(glob.glob("results/alarmes?.csv")):
    ids = []
    vazios = 0
    with open(ficheiro, newline="") as f:
        for linha in csv.DictReader(f):
            ids.append(linha["id"])
            for campo in ["id", "hora", "aquario", "parametro", "valor"]:
                if linha[campo] == "":
                    vazios = vazios + 1
    if vazios == 0 and len(ids) == len(set(ids)):
        print(ficheiro, "R5: OK (", len(ids), "notificações )")
    else:
        print(ficheiro, "R5: ERRO, campos vazios:", vazios, "ids repetidos:", len(ids) - len(set(ids)))