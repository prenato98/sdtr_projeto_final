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

IA: Escreveu o simulador (simulador.py), as constantes de tempo de processamento, e o código do alarme na central, do registo em CSV e do funcionamento da histerese. Explicou cada parte do código. Ajudou a escrever o código da notificação simulada (id, hora, atraso do serviço) e do registo em alarmes.csv.
Eu: Decidi acrescentar tempos de processamento para manter as limitações de um sistema real (valores da Tabela 4 da Fase I, estimativas). Propus limites por espécie e escolhi as 10 espécies a partir de um artigo (zooplus.pt). Decidi que os valores devem variar aos poucos e a velocidades diferentes por parâmetro, e escolhi "sim"/"nao" em vez do "0/1" proposto pela IA no ficheiro. Escrevi os comentários do código e testei: chegaram mensagens dos 10 aquários, o alarme do aquário 8 aparece uma só vez (111 ms) e o ficheiro de histórico tem as 300 leituras esperadas. Decidi implementar a histerese, que na Fase I tinha deixado para o futuro, depois de ver um valor a andar colado ao limite. Defini a margem como 5% da largura do intervalo de cada parâmetro e testei: o aviso de normal só aparece quando o valor volta com essa folga. Decidi seguir o requisito R5 da Fase I (id, aquário, parâmetro, valor e hora atribuída pela central) e testei: as duas notificações aparecem com cerca de 500 ms desde o início da leitura. Decidi seguir o requisito R5 da Fase I (id, aquário, parâmetro, valor e hora atribuída pela central) e testei: as duas notificações aparecem com cerca de 500 ms desde o início da leitura.
