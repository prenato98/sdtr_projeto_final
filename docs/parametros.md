# Parâmetros da simulação

Não há hardware real. Os tempos dos sensores vêm das folhas de dados e são assumidos na simulação.

Os sensores e as folhas de dados foram encontrados com ajuda de IA. Os valores foram depois verificados por mim nas folhas de dados.

## Sensores

Cada aquário tem um ESP32 que lê os três sensores.

| O que mede    | Sensor               | Quanto demora a medir                       | De onde vem                                                                                                                                   |
| ------------- | -------------------- | ------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------- |
| Temperatura   | DS18B20              | entre 0,09 s e 0,75 s (depende da precisão) | [nota da Analog Devices](https://www.analog.com/en/resources/design-notes/1wire-protocol-pdf-of-ds18s20-vs-ds18b20-digital-themormeters.html) |
| pH            | Atlas EZO-pH         | cerca de 1 s                                | [folha de dados](https://atlas-scientific.com/circuits/ezo-ph-circuit/)                                                                       |
| Nível da água | HC-SR04 (ultrassons) | cerca de 60 ms\*                            | [manual](https://www-users.cs.york.ac.uk/~mjf/roach/Datasheets/HCSR04_Manual.pdf)                                                             |

- \*O fabricante recomenda medições com um intervalo mínimo de 60 milisegundos.

## Wi-Fi (arredondado às décimas)

Medido na Fase I, através de pings.

| Local                | Mais rápido | Média   | Mais lento | Mensagens perdidas |
| -------------------- | ----------- | ------- | ---------- | ------------------ |
| A (perto do router)  | 2,1 ms      | 16,7 ms | 26,7 ms    | 0 %                |
| B (Wi-Fi mais fraco) | 1,9 ms      | 29,4 ms | 126 ms     | 0 %                |

## Broker

Medido na atividade A3, tudo no mesmo computador.

|       | Mais rápido | Média   | Mais lento |
| ----- | ----------- | ------- | ---------- |
| QoS 0 | 0,15 ms     | 0,30 ms | 1,09 ms    |
| QoS 2 | 0,36 ms     | 0,62 ms | 2,65 ms    |
| QoS 1 | por medir   |         |            |

Como foi tudo no mesmo computador, não houve rede a sério. Estes valores são o mínimo possível.

## Ainda por fazer

- Medir quanto tempo a central demora a verificar os limites.
- Decidir o atraso da notificação (medir com um envio real ou assumir um valor).
- Medir o QoS 1 (repetir a A3 com `qos=1`).
