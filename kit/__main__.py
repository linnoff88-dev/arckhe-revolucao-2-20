"""python3 -m kit <comando> — kit Revolução 2 e 20 (ARCKHÉ AI, grátis).

  raiox <tarefas.csv> [--json]   ordena as suas tarefas pelos prazos de Gates e sugere o próximo degrau
  escada [--meu AL2]             os 5 degraus e o que cada um pede do terminal
  conferir <relatorio.md>        degrau AL4: confere o relatório e aponta só o que falhou
  agenda [--hora 7]              degrau AL5: mostra a linha do cron e o timer (não instala nada)
  prazos                         o que Gates disse sobre 2 e 20 anos, separado da nossa leitura
"""
import argparse
import json
import os
import sys

from . import conferir as conf
from . import escada, raiox

AQUI = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def cmd_raiox(a):
    try:
        with open(a.arquivo, encoding="utf-8") as f:
            tarefas = raiox.ler_csv(f.read())
    except (OSError, raiox.ErroTarefa) as e:
        print(f"erro: {e}", file=sys.stderr)
        return 2
    res = raiox.analisar(tarefas)
    if a.json:
        print(json.dumps({"resumo": raiox.resumo(res), "tarefas": res, "plano": raiox.plano(res)},
                         ensure_ascii=False, indent=2))
    else:
        print(raiox.relatorio_md(res))
    return 0


def cmd_escada(a):
    if a.meu:
        try:
            escada.degrau(a.meu)
        except KeyError:
            print("erro: --meu deve ser AL1 a AL5", file=sys.stderr)
            return 2
    print(escada.texto(a.meu))
    return 0


def cmd_conferir(a):
    try:
        with open(a.arquivo, encoding="utf-8") as f:
            falhas = conf.conferir(f.read())
    except OSError as e:
        print(f"erro: {e}", file=sys.stderr)
        return 2
    if falhas:
        print("REPROVADO — olhe só isto:")
        for x in falhas:
            print(f"  - {x}")
        return 1
    print("APROVADO: o relatório passou nas 5 regras. Você não precisa reler tudo.")
    return 0


def cmd_agenda(a):
    h = a.hora
    rotina = os.path.join(AQUI, "escada-terminal", "al5-rotina.sh")
    print("Degrau AL5: a rotina roda sozinha e só chama você quando falha. Nada foi instalado.\n")
    print("Opção 1, cron (crontab -e e cole a linha):")
    print(f"  0 {h} * * 1 bash {rotina} >> {AQUI}/rotina.log 2>&1\n")
    print("Opção 2, timer do systemd (~/.config/systemd/user/raiox.timer):")
    print(f"  [Timer]\n  OnCalendar=Mon *-*-* {h:02d}:00:00\n  Persistent=true\n")
    print("Quando passar: nada acontece. Quando falhar: aparece ALERTA.txt na pasta do kit.")
    return 0


def cmd_prazos(a):
    with open(os.path.join(AQUI, "PRAZOS.md"), encoding="utf-8") as f:
        print(f.read())
    return 0


def main(argv=None):
    p = argparse.ArgumentParser(prog="python3 -m kit", description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="cmd")
    r = s.add_parser("raiox"); r.add_argument("arquivo"); r.add_argument("--json", action="store_true")
    r.set_defaults(f=cmd_raiox)
    e = s.add_parser("escada"); e.add_argument("--meu"); e.set_defaults(f=cmd_escada)
    c = s.add_parser("conferir"); c.add_argument("arquivo"); c.set_defaults(f=cmd_conferir)
    g = s.add_parser("agenda"); g.add_argument("--hora", type=int, default=7, choices=range(24), metavar="0-23")
    g.set_defaults(f=cmd_agenda)
    z = s.add_parser("prazos"); z.set_defaults(f=cmd_prazos)
    a = p.parse_args(argv)
    if not a.cmd:
        p.print_help()
        return 0
    return a.f(a)


if __name__ == "__main__":
    sys.exit(main())
