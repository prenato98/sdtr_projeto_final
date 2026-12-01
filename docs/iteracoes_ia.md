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

IA: Escreveu o simulador (simulador.py), as constantes de tempo de processamento, e o código do alarme na central, do registo em CSV, do funcionamento da histerese, da deteção de nós em silêncio (verificação de 5 em 5 s, estados "a receber" e "silencioso"), da paragem e retoma de um nó para o teste T4 e dos valores simulados da transmissão do broker para a central e do processamento da central. Explicou cada parte do código. Ajudou a escrever o código da notificação simulada (id, hora, atraso do serviço) e do registo em alarmes.csv. Escreveu o script de gerar dados a partir de CSV para consequente análise, o script para verificar requisitos de acordo com o guião e o da análise de QoS.
Eu: Decidi acrescentar tempos de processamento para manter as limitações de um sistema real (valores da Tabela 4 da Fase I, estimativas). Propus limites por espécie e escolhi as 10 espécies a partir de um artigo (zooplus.pt).
Decidi que os valores devem variar aos poucos e a velocidades diferentes por parâmetro, e escolhi "sim"/"nao" em vez do "0/1" proposto pela IA no ficheiro.
Escrevi os comentários do código e testei: chegaram mensagens dos 10 aquários, o alarme do aquário 8 aparece uma só vez (111 ms) e o ficheiro de histórico tem as 300 leituras esperadas.
Decidi implementar a histerese, que na Fase I tinha deixado para o futuro, depois de ver os valores a oscilar junto ao limite e a dar avisos repetidos por causa disso.
Defini a margem como 5% da largura do intervalo de cada parâmetro e testei: o aviso de normal só aparece quando o valor volta com essa folga. Decidi seguir o requisito R5 da Fase I (id, aquário, parâmetro, valor e hora atribuída pela central) e testei: as duas notificações aparecem com cerca de 500 ms desde o início da leitura.
Segui o que defini na Fase I: 3 períodos sem mensagem, prazos de 25 s (nível) e 105 s (temperatura) e o teste T4 (parar um nó e medir o tempo até à notificação). Testei: a central deu o nó parado aos 18,0 s (nível) e aos 92,1 s (temperatura), dentro dos prazos, e testei a retoma do nó (RETOMOU), que apareceu para o nível e para a temperatura. O pH não deu para testar nos 120 s, porque só daria nó parado ao fim de 180 s (3 × 60 s).
Decidi manter no código a rede e o processamento da central, porque a latência medida tem de incluir estas parcelas do orçamento da Fase I (50 ms de rede e 30, 40 ou 60 ms de processamento). Testei: a latência do nível até à central passou de cerca de 100 a 155 ms nos testes anteriores para 207 ms em média (222 leituras).
Usei o método de medição do ficheiro do Módulo I da professora (latência com perf_counter, p99, jitter como desvio padrão, contagem de deadlines). Fiz as 5 corridas de 120 s para o T1 e o T3 e uma corrida de 240 s para o T4 (para apanhar a falha do nó do ph). Resultados: prazos cumpridos em 100% das medições; T3 com 602 ms (A) e 611 ms (B) de média; T4 com 15,4 s (nível), 94,6 s (temperatura) e 183,4 s (pH), todos dentro dos prazos da Fase I (25 s, 105 s e 200 s).
Corri o ficheiro para verificar requisitos: R1 e R2 cumpridos (cada aquário enviou os 3 parâmetros, 24 leituras de nível, 4 de temperatura e 2 de pH por corrida) e R5 cumprido (notificações com id único, hora, aquário, parâmetro e valor).
Optei por fazer o T9 e corri 3 corridas de 120 s, uma por cada QoS (0, 1 e 2). Resultado: médias de 208, 208 e 205 ms, sem diferença mensurável em localhost e sem perdas; mantive o QoS 1 pelo argumento da Fase I. A parte das perdas do T9 não foi medida, porque em localhost não há perdas.
