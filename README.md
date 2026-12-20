# revolucao-2-20

[![Revolução 2·20 — os prazos de Bill Gates e o que muda primeiro no seu trabalho](capa/capa.png)](https://linnoff88-dev.github.io/arckhe-revolucao-2-20/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

Bill Gates deu dois prazos na entrevista ao Decoder (The Verge): **2 a 3 anos** para efeitos negativos importantes
no mercado de trabalho e **uns 20 anos** para a transição toda, com IA e robôs. Este é o kit grátis do ARCKHÉ AI para
você entender o que muda primeiro no SEU trabalho e se ajustar a tempo, subindo a escada AL1–AL5 até o terminal,
onde a IA deixa de só ajudar e passa a fazer, conferir e chamar você.

Não precisa programar: você roda comandos prontos com Python 3 e lê o resultado.

## 📖 Guia de uso

Guia completo (landing + passo a passo, com o raio-x que roda no navegador): **https://linnoff88-dev.github.io/arckhe-revolucao-2-20/guia/**

## 🛠️ Construir do zero

Da pasta vazia ao kit funcionando, passo a passo, com os prompts para o Claude Code ou o Codex: **[PLAYBOOK.md](PLAYBOOK.md)**.

## O que tem dentro

| arquivo | o quê |
|---|---|
| `PRAZOS.md` | o que Gates disse sobre 2 e 20 anos, separado do que ele citou de outros e da nossa leitura |
| `python3 -m kit raiox` | o raio-x das suas tarefas: em que onda cada uma está e qual o próximo degrau |
| `python3 -m kit escada` | os 5 degraus e o que cada um pede do terminal |
| `python3 -m kit conferir` | o conferidor do degrau AL4: aponta só o que falhou |
| `python3 -m kit agenda` | a linha do cron ou do timer do degrau AL5 (mostra, não instala) |
| `escada-terminal/` | um exercício por degrau, do `ls` à rotina que roda sozinha |
| `exemplo/tarefas.csv` | a semana de uma pequena loja (fictícia) para você testar |

## O processo, do início ao fim

| passo | o quê | comando | quem |
|---|---|---|---|
| 1 | Ler os dois prazos e o critério de Gates | `python3 -m kit prazos` | 🧠 você |
| 2 | Listar as suas tarefas da semana (a IA ajuda a preencher) | `cat escada-terminal/al2-pedido.md` → salvar `minhas-tarefas.csv` | 🧠 você + 🤖 IA |
| 3 | Rodar o raio-x | `python3 -m kit raiox minhas-tarefas.csv > relatorio.md` | ⚙️ kit |
| 4 | Conferir o relatório | `python3 -m kit conferir relatorio.md` | ⚙️ kit |
| 5 | Ver o seu degrau e o próximo exercício | `python3 -m kit escada --meu AL2` | 🧠 você |
| 6 | Fazer os exercícios da escada até o AL5 | `escada-terminal/README.md` | 🧠 você |
| 7 | Deixar a rotina semanal rodando sozinha | `bash escada-terminal/al5-rotina.sh` e `python3 -m kit agenda` | ⚙️ cron/timer |

## Começar em 1 minuto

```bash
git clone https://github.com/linnoff88-dev/arckhe-revolucao-2-20 && cd revolucao-2-20
python3 -m kit raiox exemplo/tarefas.csv
python3 -m kit escada --meu AL2
python3 -m unittest discover -s tests      # 26 testes
```

## Como o raio-x decide

- **Primeira onda (próximos 2 a 3 anos):** tarefa de tela cujo resultado dá para conferir. É o critério de Gates:
  onde dá para medir se ficou bom, a máquina aprende com esse retorno e avança primeiro.
- **Onda física:** precisa de mãos; depende do humanoide barato (estimativas de 2 a 8 anos que Gates cita de outras pessoas).
- **Transição longa (até uns 20 anos):** resultado difícil de medir, ou relação entre pessoas.
- **Teto seguro:** relação entre pessoas fica no AL2 (a IA ajuda, você faz), trabalho físico no AL3, tarefa crítica
  (dinheiro, saúde, contrato, dado de cliente) no AL4.

Os prazos são estimativas citadas na entrevista, não datas. Os níveis AL são da escada do
[Escada 2028](https://github.com/linnoff88-dev/arckhe-futuro2028); um AL6 com humanoides é hipótese nossa, não de Gates.

## Fonte

Bill Gates em conversa com Nilay Patel no Decoder, do The Verge. Veja também o projeto
irmão [liberdade-de-criar](https://github.com/linnoff88-dev/arckhe-liberdade-de-criar).

Projetos e cursos gratuitos: https://github.com/linnoff88-dev/arckhe-revolucao-2-20
