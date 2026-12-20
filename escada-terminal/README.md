# Escada até o terminal: um exercício por degrau

Cada degrau da escada AL1–AL5 pede uma coisa nova do terminal. Faça na ordem, dentro da pasta do kit.
Não precisa programar: você só digita os comandos e lê o que sai.

<a id="al1"></a>
## AL1 · Manual — ver os seus arquivos

```bash
ls exemplo/
cat exemplo/tarefas.csv
```
Você aprende onde as coisas estão. No chat, o arquivo some no histórico; aqui ele fica numa pasta que você controla.

<a id="al2"></a>
## AL2 · Assistido — guardar o pedido que funcionou

```bash
cat escada-terminal/al2-pedido.md
```
Cole o pedido na sua IA com as suas tarefas e salve a resposta como `minhas-tarefas.csv`. O pedido agora é um
arquivo: na semana que vem você reusa, não reescreve.

<a id="al3"></a>
## AL3 · A IA faz inteiro, você aprova — um comando, um resultado

```bash
python3 -m kit raiox minhas-tarefas.csv > relatorio.md   # ou exemplo/tarefas.csv
cat relatorio.md
```
O roteiro virou um comando que faz a tarefa inteira e entrega um arquivo. Você lê e aprova.

<a id="al4"></a>
## AL4 · Você só confere — o conferidor aponta o que falhou

```bash
python3 -m kit conferir relatorio.md
```
É o critério de Gates na prática: o que dá para conferir, dá para entregar à máquina. Você para de reler tudo e
olha só o que o conferidor aponta. Teste: apague uma linha do `relatorio.md` e rode de novo.

<a id="al5"></a>
## AL5 · A IA cuida e chama você — a agenda roda sem você

```bash
bash escada-terminal/al5-rotina.sh
python3 -m kit agenda --hora 7
```
A rotina roda o AL3 e o AL4 sozinha. Passou: silêncio. Falhou: aparece `ALERTA.txt`. O `agenda` mostra a linha do
cron ou do timer para pôr no seu computador (ele não instala nada).

## Por que a escada leva ao terminal

| degrau | o que a IA precisa | onde mora |
|---|---|---|
| AL1–AL2 | uma conversa | chat |
| AL3 | um arquivo com o roteiro e um comando que roda tudo | terminal |
| AL4 | um conferidor que diz se passou | terminal |
| AL5 | uma agenda que roda sem você e um jeito de te chamar | terminal |

É o mesmo caminho das ferramentas de agente, como o Claude Code e o Codex: elas trabalham no terminal porque é lá
que existem arquivos, comandos, testes e agenda. Quem sobe a escada acaba no terminal; quem fica no chat para no AL2.

Tarefa crítica (dinheiro, saúde, contrato, dado de cliente) para no AL4: a IA faz e você confere.
