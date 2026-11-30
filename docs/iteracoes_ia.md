## 2026-11-25 – Estrutura inicial

IA: explicou o funcionamento dos vários sensores necessários no sistema, identificou possíveis tempos de leitura dos mesmos sensores, desenhou uma lista de tarefas e estruturou as pastas do github.
Eu: pesquisei os sensores necessários ao sistema, procurei por artigos relacionados com o tema, fiz adaptações à lista de tarefas que melhor enquadrassem no desenvolvimento do projeto e verifiquei todos os dados providenciados pela IA.

## 2026-11-26 – Primeiro nó e central

IA: forneceu o código base de envio e leitura de dados, e explicou o que cada linha faz.
Eu: testei o nó e a central a comunicar, percebi o código e escolhi subscrever todos os aquários e parâmetros.

## 2026-11-27 – Instante de envio e configuração

IA: escreveu o ficheiro config.py e o código do nó com o ciclo dos três períodos (tempo do sensor, atraso do Wi-Fi e valores simulados), explicou o código e reviu os comentários.
Eu: reaproveitei da A3 o método de medição (instante de envio na mensagem e cálculo da latência), testei no nó e na central do projeto (latência de 0,9 ms), confirmei os valores do config.py com a Fase I e o parametros.md, decidi retirar o limite máximo do atraso do Wi-Fi (102 pings não garantem um máximo), testei o nó com a central (latências de cerca de 60 ms no nível, 750 ms na temperatura e 1 s no pH) e escrevi os comentários do código.

## 30 de novembro

IA: Escreveu o simulador (simulador.py), que arranca os 10 nós em threads com arranque aleatório até 5 s, e as constantes de tempo de processamento. Explicou as várias partes do código.
Eu: Decidi acrescentar tempos de processamento, para que o sistema simulado mantenha as limitações de um sistema real (valores da Tabela 4 da Fase I, estimativas). Escrevi os comentários do simulador e testei com a central e os 10 nós em simultâneo: chegaram mensagens dos 10 aquários e as latências ficaram muito abaixo dos prazos (nível: cerca de 0,1 s, temperatura: cerca de 0,8 s, pH: cerca de 1,1 s).
