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
- `code/` — código

## Estado

Em desenvolvimento.

## Tarefas

### Feito

- [x] Repositório criado com a estrutura inicial
- [x] Parâmetros da simulação (`docs/parametros.md`)

### Por fazer

**Implementação**

- [x] Nó do aquário: gera leituras de nível, temperatura e pH e publica-as no broker (Teste de comunicação e leitura de nível que pode ser replicado para os outros)
- [ ] Simular o tempo de leitura dos sensores e o atraso do Wi-Fi (locais A e B)
- [x] Configurar o broker Mosquitto
- [ ] Central de alarmes: compara as leituras com os limites
- [ ] Central de alarmes: deteta nós em silêncio (3 períodos sem mensagem)
- [ ] Central de alarmes: guarda o histórico
- [ ] Notificação de alarme (simulada)
- [ ] Protótipo de aplicação do utilizador (se houver tempo)

**Testes e medições**

- [ ] Medir latência, jitter e prazos cumpridos em pelo menos duas condições
- [ ] Medir o QoS 1 (repetir a medição da A3)
- [ ] Medir quanto tempo a central demora a verificar os limites

**Entrega**

- [ ] Relatório em PDF (máximo 15 páginas)
- [ ] Vídeo de demonstração (máximo 3 minutos)
- [ ] Declaração de utilização de IA

## Utilização de IA

Nível 4 (utilização plena de IA). O registo de cada utilização está em `docs/ia.md`.
