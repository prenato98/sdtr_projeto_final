# Monitorização de aquários — sistema distribuído em tempo real

Trabalho final de Sistemas Distribuídos em Tempo Real (UMAIA).
Simulação em Python de um sistema de monitorização de 10 aquários, com medição de latência, jitter e cumprimento de prazos.

## Componentes

- **Nó de aquário** (um por aquário): lê o nível, a temperatura e o pH e publica as leituras. Não avalia limites.
- **Broker MQTT** (Mosquitto): recebe as leituras e entrega-as a quem as subscreve.
- **Central de alarmes**: subscreve as leituras, compara-as com os limites, deteta nós em silêncio (3 períodos sem mensagem), guarda o histórico e envia notificações.
- **Aplicação do utilizador**: cliente da central (cliente-servidor). Não faz parte do caminho do alarme.

## Decisões da Fase I

- 10 aquários: 3 no local A (junto ao router) e 7 no local B (Wi-Fi mais fraco).
- Leituras publicadas com **QoS 1**, em tópicos do tipo `aquario/003/nivel`, `aquario/003/ph` e `aquario/003/temperatura`.

| Parâmetro   | Período | Deadline D | Classe | Prazo do alarme |
| ----------- | ------- | ---------- | ------ | --------------- |
| Nível       | 5 s     | 3 s        | firm   | 8 s             |
| Temperatura | 30 s    | 5 s        | soft   | 35 s            |
| pH          | 60 s    | 30 s       | soft   | 90 s            |

## Estrutura do repositório

- `docs/` — documentação (guião da Fase I, registo do uso de IA)
- `code/` — código do nó, central e simulador e ficheiro de configuração
- `results/` — ficheiros CSV das medições (5 corridas, T4) e o resultado da análise (`analise.txt`)

## Estado

Código e medições concluídos. Falta o relatório, o vídeo e a declaração de IA.

## Tarefas

### Feito

- [x] Repositório criado com a estrutura inicial
- [x] Parâmetros da simulação (`docs/parametros.md`)

### Lista de tarefas

**Implementação**

- [x] Nó do aquário: gera leituras de nível, temperatura e pH e publica-as no broker
- [x] Simular o tempo de leitura dos sensores e o atraso do Wi-Fi (locais A e B)
- [x] Configurar o broker Mosquitto
- [x] Simulador que arranca os 10 nós ao mesmo tempo
- [x] Limites de alarme por espécie
- [x] Central de alarmes: compara as leituras com os limites
- [x] Central de alarmes: histerese para evitar alarmes repetidos junto ao limite
- [x] Central de alarmes: deteta nós em silêncio (3 períodos sem mensagem)
- [x] Central de alarmes: guarda o histórico
- [x] Notificação de alarme (simulada)
- [x] Central: simular a rede broker-central e o processamento

**Testes e medições**

- [x] Medir latência, jitter e prazos cumpridos em pelo menos duas condições (local A e local B)
- [x] Alarme forçado: medir o tempo até ao alarme (T3)
- [x] Nó em silêncio: medir o tempo até à deteção (T4)
- [x] Script de análise (code/analise.py)
- [x] Verificação dos requisitos R1, R2 e R5 (code/verificar_requisitos.py)
- [x] QoS 0, 1 e 2: comparar a latência (T9)

**Entrega**

- [ ] Relatório em PDF (máximo 15 páginas)
- [ ] Vídeo de demonstração (máximo 3 minutos)
- [ ] Declaração de utilização de IA

## Espécies e limites de alarme

Cada aquário tem uma espécie, e cada espécie tem os seus limites de temperatura e de pH. Fonte: artigo "Peixes de aquário: as dez espécies favoritas" (zooplus.pt). A temperatura vem no artigo só como "graus"; assumimos °C.

| Aquário | Espécie     | Temperatura (mín–máx)                       | pH (mín–máx) |
| ------- | ----------- | ------------------------------------------- | ------------ |
| 1       | Guppy       | 24–27                                       | 6,0–7,5      |
| 2       | Tetra néon  | 20–26                                       | 5,0–6,8      |
| 3       | Platy       | 22–28                                       | 7,0–8,0      |
| 4       | Molly negro | 24–28                                       | 7,2–8,2      |
| 5       | Corydora    | 22–28 (valor para "a maioria das espécies") | 7,0–8,0      |
| 6       | Acará-disco | 26–30                                       | 5,0–7,8      |
| 7       | Peixe betta | 24–30                                       | 6,0–7,5      |
| 8       | Peixe-anjo  | 24–30                                       | 6,0–7,5      |
| 9       | Ramirezi    | 24–28                                       | 5,0–7,0      |
| 10      | Peixe-zebra | 20–26                                       | 6,0–7,8      |

O artigo não fala do nível da água. O limite do nível (75 a 95, igual para todas as espécies) é uma suposição. Assumi também que o nível é uma percentagem da capacidade do aquário.

## Como variam os valores simulados

- Cada parâmetro de cada aquário começa no meio do intervalo permitido para a espécie.
- A cada leitura, o valor soma ou subtrai uma pequena variação, que é uma fração da largura do intervalo: nível 10%, temperatura 5%, pH 5% (`PASSO_VALOR` no config.py).
- Estas frações são escolhas minhas para a simulação. Não são medições de aquários reais.
- Os valores só saem dos limites por acaso, ou quando um evento é forçado (para o teste T3).

## Tempos de processamento (estimativas)

Os tempos de processamento no nó (nível 30 ms, temperatura 60 ms, pH 100 ms) vêm da Tabela 4 da Fase I. Os tempos da rede entre broker e central (50 ms), do processamento na central e da notificação (400 ms) vêm da Tabela 4 da Fase I. São estimativas, não medições.

## Como correr

Requisitos: Python 3, `pip install paho-mqtt` e o broker Mosquitto a correr em localhost:1883.

1. Num terminal: `python -u code\central.py`
2. Noutro terminal: `python code\simulador.py` (10 nós durante 120 s)
3. Análise das medições: `python code\analise.py`

Os parâmetros (períodos, limites, atrasos, eventos forçados, paragens de nós) estão todos em `code/config.py`.

## Utilização de IA

Nível 4 (utilização plena de IA). O registo de cada utilização está em `docs/iteracoes_ia.md`.
