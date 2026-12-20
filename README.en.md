# revolucao-2-20

[![Revolution 2·20 — Bill Gates’s timelines and what changes first in your work](capa/capa.png)](https://linnoff88-dev.github.io/arckhe-revolucao-2-20/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 English · 🇪🇸 [Español](README.es.md)**

## What it is

In his Decoder interview with The Verge, Bill Gates gave two timelines. He estimated **2 to 3 years** before major negative effects on the job market and **about 20 years** for the full transition involving AI and robots. This free ARCKHÉ AI kit helps you see what changes first in **your** work and adapt in time. You’ll climb the AL1–AL5 ladder as you learn to use the terminal. At the top, AI does the work, checks the results, and alerts you when it needs your attention.

No coding required. Run the ready-made commands with Python 3 and read the results.

## 📖 User guide

The full guide includes an overview, step-by-step instructions, and a task assessment you can run in your browser. **https://linnoff88-dev.github.io/arckhe-revolucao-2-20/guia/en/**

## 🛠️ Build from scratch

Start with an empty folder and build a working kit step by step, with prompts for Claude Code or Codex. **[PLAYBOOK.md](PLAYBOOK.md)** (in Portuguese).

## What’s inside

| File | What it does |
|---|---|
| `PRAZOS.md` | What Gates said about the 2- and 20-year timelines, what he quoted from others, and how we interpret it |
| `python3 -m kit raiox` | Assesses your tasks, shows which wave each falls into, and suggests your next step |
| `python3 -m kit escada` | Shows the 5 levels and the terminal skills you need for each one |
| `python3 -m kit conferir` | Checks your AL4 report and flags only what failed |
| `python3 -m kit agenda` | Prints the cron or timer entry for AL5 so you can install it yourself |
| `escada-terminal/` | One exercise per level, from `ls` to a routine that runs on its own |
| `exemplo/tarefas.csv` | A week of tasks from a fictional small shop you can use to try the kit |

## The process from start to finish

| Step | What to do | Command | Who |
|---|---|---|---|
| 1 | Read the two timelines and Gates’s criterion | `python3 -m kit prazos` | 🧠 you |
| 2 | List your weekly tasks (AI can help fill in the list) | `cat escada-terminal/al2-pedido.md` → save `minhas-tarefas.csv` | 🧠 you + 🤖 AI |
| 3 | Run the task assessment | `python3 -m kit raiox minhas-tarefas.csv > relatorio.md` | ⚙️ kit |
| 4 | Check the report | `python3 -m kit conferir relatorio.md` | ⚙️ kit |
| 5 | See your level and the next exercise | `python3 -m kit escada --meu AL2` | 🧠 you |
| 6 | Work through the ladder exercises up to AL5 | `escada-terminal/README.md` | 🧠 you |
| 7 | Set the weekly routine to run automatically | `bash escada-terminal/al5-rotina.sh` and `python3 -m kit agenda` | ⚙️ cron/timer |

## Get started in 1 minute

```bash
git clone https://github.com/linnoff88-dev/arckhe-revolucao-2-20 && cd revolucao-2-20
python3 -m kit raiox exemplo/tarefas.csv
python3 -m kit escada --meu AL2
python3 -m unittest discover -s tests      # 26 tests
```

## How the task assessment works

- **First wave (next 2 to 3 years).** Tasks done on a screen with results you can check. Gates’s criterion is whether you can measure how well the task was done. When you can, AI learns from that feedback and improves first at those tasks.
- **Physical wave.** Hands-on tasks depend on affordable humanoid robots. Gates cites estimates of 2 to 8 years from other people.
- **Long transition (up to about 20 years).** Tasks with results that are hard to measure, or work that depends on relationships between people.
- **Safety limits.** Work that depends on relationships stays at AL2 (AI helps, you do the work). Physical work stays at AL3, and critical tasks involving money, health, contracts, or customer data stay at AL4.

The timelines are estimates from the interview. The AL levels come from the
[Escada 2028](https://github.com/linnoff88-dev/futuro2028) ladder. AL6 with humanoid robots is our own hypothesis.

## Source

Bill Gates in conversation with Nilay Patel on The Verge’s Decoder. See also our companion project,
[liberdade-de-criar](https://github.com/linnoff88-dev/liberdade-de-criar).

Find free projects and courses at https://arckhe
