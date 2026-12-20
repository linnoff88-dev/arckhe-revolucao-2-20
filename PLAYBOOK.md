# PLAYBOOK — Revolução 2·20, da pasta vazia ao kit funcionando

**🇧🇷 Português** · [README](README.md) · [Guia](https://linnoff88-dev.github.io/arckhe-revolucao-2-20/guia/)

## 1. O que você vai construir

Um kit de linha de comando, em Python puro (sem nada para instalar além do Python 3), que lê a lista das suas
tarefas da semana e diz, para cada uma, em que onda dos prazos de Bill Gates ela está, qual o próximo degrau da
escada AL1–AL5 e até onde é seguro subir. Depois você sobe a escada até o AL5: uma rotina semanal que faz o
relatório, confere e só chama você quando algo falha.

Ao final: `python3 -m kit raiox <tarefas.csv>` gera o relatório, `python3 -m kit conferir relatorio.md` confere,
`bash escada-terminal/al5-rotina.sh` roda os dois sozinho, e `python3 -m unittest discover -s tests` passa 26 testes.

```
tarefas.csv ──► kit raiox ──► relatorio.md ──► kit conferir ──► APROVADO (silêncio)
   (AL2: a IA ajuda          (AL3: um comando     (AL4: só o que     └─► REPROVADO → ALERTA.txt
    a preencher)              faz tudo)            falhou)                 (AL5: a rotina chama você)
                                    ▲
                      cron / timer (kit agenda) toda segunda 07:00
```

Fonte dos prazos: Bill Gates em conversa com Nilay Patel, Decoder / The Verge (citações literais em `PRAZOS.md`).
Os degraus AL1–AL5 são do projeto [Escada 2028](https://github.com/linnoff88-dev/futuro2028); AL6 é hipótese.

## 2. Antes de começar

| item | versão / custo |
|---|---|
| Python | 3.8 ou mais novo (testado com 3.12) |
| bash | qualquer (para a rotina do AL5) |
| bibliotecas | nenhuma: só a biblioteca padrão (`csv`, `argparse`, `json`, `re`, `unittest`) |
| custo | R$ 0 (20/12/2026). Se usar Claude Code ou Codex para construir, vale a sua assinatura. |
| sistema testado | Linux, Python 3.12, 20/12/2026 |

## 3. A árvore final

```
revolucao-2-20/
├── PRAZOS.md                  # o que Gates disse / o que citou de outros / a nossa leitura
├── README.md                  # o que é, como usar, processo do início ao fim
├── PLAYBOOK.md                # este arquivo
├── LICENSE                    # MIT
├── exemplo/
│   └── tarefas.csv            # a semana de uma pequena loja (fictícia), 9 tarefas, 39 h
├── kit/
│   ├── __init__.py            # versão
│   ├── __main__.py            # python3 -m kit <raiox|escada|conferir|agenda|prazos>
│   ├── raiox.py               # lê o CSV, onda, teto, próximo degrau, plano de 90 dias, relatório
│   ├── escada.py              # os 5 degraus e o que cada um pede do terminal
│   └── conferir.py            # conferidor do AL4: 5 regras + soma das porcentagens + plano vazio
├── escada-terminal/
│   ├── README.md              # um exercício por degrau (âncoras #al1 … #al5)
│   ├── al2-pedido.md          # o pedido salvo para colar na IA
│   └── al5-rotina.sh          # AL3 + AL4 sem você; falhou → ALERTA.txt
├── tests/
│   └── test_kit.py            # 26 testes
└── guia/                      # a página (PT, en/, es/) — não precisa para o kit rodar
```

## 4. Passos

### Passo 1 — a pasta e o pacote
- **Objetivo:** ter um pacote Python que roda com `python3 -m kit`.
- **Quem:** 🧠 você.
```bash
mkdir -p revolucao-2-20/{kit,exemplo,escada-terminal,tests} && cd revolucao-2-20 && git init
printf '"""Kit Revolução 2 e 20 — ARCKHÉ AI (grátis, arckhe)."""\n__version__ = "1.0.0"\n' > kit/__init__.py
```
- **Conferência:** `python3 -c "import kit; print(kit.__version__)"` → `1.0.0`

### Passo 2 — os prazos com fonte (`PRAZOS.md`)
- **Objetivo:** um arquivo que separa o que Gates disse, o que ele citou de outros e a nossa leitura.
- **Quem:** 🧠 você (a partir da entrevista; nada de números de terceiros).
- **Arquivo:** `PRAZOS.md` (52 linhas, no repo). O que importa: as 4 citações literais em inglês com tradução,
  a tabela de horizontes (2 a 3 anos · 2 a 8 anos citados de outros · uns 20 anos · longo prazo) e a seção
  "A nossa leitura (ARCKHÉ AI, não é de Gates)".
- **Conferência:** `grep -c '^>' PRAZOS.md` → pelo menos 4 linhas de citação.

### Passo 3 — o exemplo (`exemplo/tarefas.csv`)
- **Objetivo:** uma semana de trabalho para testar sem expor a sua.
- **Quem:** 🧠 você.
```csv
tarefa,horas_semana,onde,conferivel,degrau,critica
Responder e-mails de clientes,6,tela,parcial,AL2,nao
Montar o relatório de vendas da semana,4,tela,sim,AL1,nao
Conciliar o extrato com as notas,3,tela,sim,AL1,sim
Agendar visitas e confirmar horários,3,tela,sim,AL2,nao
Escrever posts para as redes,2,tela,nao,AL2,nao
Organizar o estoque na prateleira,5,fisico,sim,AL1,nao
Entregar pedidos na região,6,fisico,parcial,AL1,nao
Atender cliente que chega na loja,8,pessoa,nao,AL1,nao
Treinar a pessoa nova da equipe,2,pessoa,nao,AL1,nao
```
- **Conferência:** `wc -l exemplo/tarefas.csv` → `10` (cabeçalho + 9 tarefas).

### Passo 4 — o raio-x (`kit/raiox.py`)
- **Objetivo:** ordenar as tarefas pelos prazos e pelo critério de Gates (o que dá para conferir avança primeiro).
- **Quem:** 🤖 Claude Code ou Codex, com o prompt abaixo; 🧠 você confere.
- **Arquivo:** `kit/raiox.py` (163 linhas, no repo). As regras que importam:
```python
def onda(t):
    if t["onde"] == "fisico":
        return "fisica"
    if t["onde"] == "pessoa":
        return "longa"
    return "primeira" if t["conferivel"] in ("sim", "parcial") else "longa"

def teto(t):
    if t["onde"] == "pessoa":
        return "AL2"
    if t["onde"] == "fisico":
        return "AL3"
    return "AL4" if t["critica"] else "AL5"
```
- **Prompt:**
```
Crie kit/raiox.py em Python puro (só biblioteca padrão). Ele lê um CSV com as colunas
tarefa,horas_semana,onde (tela|fisico|pessoa),conferivel (sim|parcial|nao),degrau (AL1..AL5),critica (sim|nao, opcional),
aceita acentos ("físico", "não") e vírgula decimal, e dá erro claro com o número da linha.
Regras: onda = física se onde=fisico; transição longa se onde=pessoa ou conferivel=nao; senão primeira onda.
Teto = AL2 para pessoa, AL3 para físico, AL4 para tarefa crítica, AL5 no resto. Próximo degrau = o seguinte, sem passar do teto.
Ordene por onda (primeira, física, longa) e por horas (maior primeiro). O plano de 90 dias pega as 3 tarefas de
primeira onda com mais horas que ainda podem subir. relatorio_md() escreve: "## Suas horas por onda" com h e %,
as horas de primeira onda ainda em AL1/AL2, a tabela "| tarefa | h/sem | onda | degrau hoje | próximo | teto |",
"## Plano dos próximos 90 dias", o aviso "São estimativas, não datas." e a marca relatorio-raiox-v1 no fim.
Não mude nenhum outro arquivo.
```
- **Conferência:** depois do passo 7, `python3 -m kit raiox exemplo/tarefas.csv | grep onda` → `16 h/semana (41%)`,
  `11 h/semana (28%)`, `12 h/semana (31%)`.

### Passo 5 — a escada (`kit/escada.py`)
- **Objetivo:** os 5 degraus, o que cada um pede do terminal e o exercício de cada um.
- **Quem:** 🤖 + 🧠.
- **Arquivo:** `kit/escada.py` (68 linhas, no repo): uma lista `DEGRAUS` com `id`, `nome`, `quem`, `terminal`,
  `comando` e `exercicio` (`escada-terminal/README.md#alN`), e `texto(meu)` que marca "<- você está aqui" e
  aponta o próximo exercício.
- **Conferência:** `python3 -m kit escada --meu AL2 | tail -1` → `Seu próximo degrau: AL3 — faça o exercício em escada-terminal/README.md#al3`

### Passo 6 — o conferidor (`kit/conferir.py`)
- **Objetivo:** o degrau AL4: dizer se o relatório passou e apontar só o que falhou.
- **Quem:** 🧠 você (é curto).
- **Arquivo completo:**
```python
"""Conferidor do relatório (degrau AL4): diz se passou e aponta só o que falhou."""
import re

REGRAS = [
    ("marca", "relatorio-raiox-v1", "o relatório não foi gerado pelo raio-x (falta a marca relatorio-raiox-v1)"),
    ("ondas", "## Suas horas por onda", "falta a seção das horas por onda"),
    ("tabela", "| tarefa | h/sem | onda |", "falta a tabela tarefa por tarefa"),
    ("plano", "## Plano dos próximos 90 dias", "falta o plano dos 90 dias"),
    ("estimativa", "São estimativas, não datas.", "falta o aviso de que os prazos são estimativas"),
]


def conferir(texto):
    falhas = [msg for _, trecho, msg in REGRAS if trecho not in texto]
    pcts = [int(x) for x in re.findall(r"\((\d+)%\)", texto)]
    if len(pcts) == 3 and not (98 <= sum(pcts) <= 102):
        falhas.append(f"as porcentagens das ondas somam {sum(pcts)}%, não 100%")
    if "## Plano dos próximos 90 dias" in texto:
        corpo = texto.split("## Plano dos próximos 90 dias", 1)[1].split("## Conferência", 1)[0]
        if not re.search(r"^\d\. \*\*", corpo, re.M) and "Nenhuma tarefa" not in corpo:
            falhas.append("o plano dos 90 dias está vazio")
    return falhas
```

### Passo 7 — a linha de comando (`kit/__main__.py`)
- **Objetivo:** `python3 -m kit raiox|escada|conferir|agenda|prazos`.
- **Quem:** 🤖 + 🧠.
- **Arquivo:** `kit/__main__.py` (100 linhas, no repo). O que importa: `conferir` sai com código 1 quando reprova
  (é isso que a rotina do AL5 usa), e `agenda --hora N` só **mostra** a linha do cron e do timer, não instala nada.
- **Conferência:**
  `python3 -m kit raiox exemplo/tarefas.csv > relatorio.md && python3 -m kit conferir relatorio.md` →
  `APROVADO: o relatório passou nas 5 regras. Você não precisa reler tudo.`

### Passo 8 — os exercícios da escada (`escada-terminal/`)
- **Objetivo:** um exercício por degrau, do `ls` à rotina que roda sozinha.
- **Quem:** 🧠 você.
- **Arquivos:** `escada-terminal/README.md` (âncoras `#al1` … `#al5`), `al2-pedido.md` (o pedido para colar na IA,
  que devolve o CSV) e `al5-rotina.sh` (22 linhas, no repo): roda o raio-x e o conferidor; se um falhar, escreve
  `ALERTA.txt`; se passar, não chama ninguém.
- **Conferência:** `bash escada-terminal/al5-rotina.sh` →
  `ok AAAA-MM-DD HH:MM:SS: relatorio.md gerado e conferido; ninguém precisou ser chamado`, e `ls ALERTA.txt` → não existe.

### Passo 9 — os testes (`tests/test_kit.py`)
- **Objetivo:** garantir as regras: ondas, tetos, erros de entrada, plano, conferidor, escada sem AL6, CLI, agenda e rotina.
- **Quem:** 🤖 escreve, 🧠 confere.
- **Arquivo:** `tests/test_kit.py` (206 linhas, no repo).
- **Prompt:**
```
Escreva tests/test_kit.py com unittest (sem bibliotecas de fora) cobrindo: tela conferível = primeira onda;
tela não conferível e pessoa = transição longa; físico = onda física; crítica para no AL4; teto por onde;
acentos e vírgula decimal; erros claros com a linha; plano pega as 3 de primeira onda com mais horas;
resumo do exemplo = 16/11/12 h e 41/28/31%; o relatório do kit passa no conferidor; o conferidor aponta seção
que falta e porcentagem errada; escada com 5 degraus e sem AL6; os exercícios existem; CLI raiox --json,
escada --meu inválido, conferir sai 1 quando reprova, agenda não instala nada, prazos lê o arquivo;
a rotina do AL5 passa sem ALERTA e gera ALERTA com CSV quebrado (rode numa cópia temporária da pasta).
```
- **Conferência:** `python3 -m unittest discover -s tests` → `Ran 26 tests` e `OK`.

## 5. Agendamento e monitoramento (degrau AL5)

```bash
python3 -m kit agenda --hora 7      # mostra as duas opções; não instala nada
```
- **cron:** `crontab -e` e cole a linha que ele mostra (`0 7 * * 1 bash <pasta>/escada-terminal/al5-rotina.sh >> <pasta>/rotina.log 2>&1`).
- **timer do systemd:** `~/.config/systemd/user/raiox.timer` com `OnCalendar=Mon *-*-* 07:00:00` e `Persistent=true`
  (mais um `raiox.service` que roda o `al5-rotina.sh`), depois `systemctl --user enable --now raiox.timer`.
- **Como saber se rodou:** `tail rotina.log` (linha `ok …`). **Quando falha:** aparece `ALERTA.txt` na pasta do kit.
- **Como parar:** apague a linha do `crontab -e`, ou `systemctl --user disable --now raiox.timer`.

## 6. Quando der errado

| sintoma | causa | correção |
|---|---|---|
| `erro: linha N: onde = 'casa'; use tela, fisico ou pessoa` | valor fora da lista no CSV | troque pelo valor certo; acento pode ("físico") |
| `erro: faltam as colunas: …` | cabeçalho diferente | use o cabeçalho de `exemplo/tarefas.csv` |
| `REPROVADO — … falta o plano dos 90 dias` | relatório editado à mão ou cortado | rode o raio-x de novo; não edite o `relatorio.md` |
| `ALERTA.txt` apareceu | a rotina falhou no raio-x ou na conferência | leia o `ALERTA.txt`: ele traz o motivo |
| `python3: command not found` (Windows) | o Python não está instalado ou se chama `python` | instale pelo python.org ou use `python -m kit …` |

## 7. Próximos passos

- Troque `exemplo/tarefas.csv` pela sua semana (o pedido de `escada-terminal/al2-pedido.md` faz a IA preencher).
- Ponha mais regras no conferidor (`kit/conferir.py`) quando você subir uma tarefa sua para o AL4.
- Mesma escada, outra tarefa: qualquer trabalho que você consiga escrever como "entra X, sai Y, confere Z" sobe do
  AL3 ao AL5 com o mesmo molde (comando → conferidor → agenda).

Grátis no [arckhe](https://arckhe).
