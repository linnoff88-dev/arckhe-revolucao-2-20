# Pedido salvo (degrau AL2)

Cole na sua IA (ChatGPT, Claude, Gemini) junto com a sua lista de tarefas. Guardar o pedido num arquivo é o
primeiro passo para sair do chat: na próxima semana você não reescreve, só reusa.

```
Você vai me ajudar a preparar o meu trabalho para os próximos anos.
Bill Gates disse, na entrevista ao Decoder (The Verge), que vê efeitos negativos importantes no mercado de
trabalho em 2 a 3 anos e uma transição de uns 20 anos. Ele também disse que onde dá para medir se o resultado
ficou bom, a máquina aprende mais rápido.

Abaixo está a lista das minhas tarefas da semana. Para cada uma, me diga:
1. onde ela acontece: tela, físico ou com pessoas;
2. se dá para conferir o resultado: sim, parcial ou não;
3. em que degrau eu estou hoje (AL1 manual, AL2 com IA ao lado, AL3 a IA faz e eu aprovo, AL4 eu só confiro,
   AL5 a IA cuida e me chama);
4. se é crítica (dinheiro, saúde, contrato, dado de cliente).
Devolva no formato CSV com as colunas: tarefa,horas_semana,onde,conferivel,degrau,critica

Minhas tarefas:
- (escreva aqui, com quantas horas por semana)
```

Depois salve a resposta como `minhas-tarefas.csv` e passe para o degrau AL3:
`python3 -m kit raiox minhas-tarefas.csv > relatorio.md`
