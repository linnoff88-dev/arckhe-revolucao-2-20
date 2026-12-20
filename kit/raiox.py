"""Raio-x das suas tarefas pelos prazos que Bill Gates deu na entrevista ao Decoder (The Verge).

Critério que vem da própria entrevista: onde dá para MEDIR se o resultado ficou bom, a máquina aprende com
esse retorno e avança primeiro. Trabalho de tela com resultado conferível está na primeira onda; trabalho
físico depende do robô humanoide barato; o que é difícil de medir, ou que a sociedade escolher deixar com
as pessoas, fica para a transição longa.

Os prazos são estimativas citadas na entrevista, não datas. O kit só ordena as SUAS tarefas por elas.
"""
import csv
import io

ONDAS = {
    "primeira": {
        "nome": "primeira onda",
        "prazo": "próximos 2 a 3 anos",
        "por_que": "trabalho de tela com resultado que dá para conferir: é onde a máquina aprende mais rápido",
    },
    "fisica": {
        "nome": "onda física",
        "prazo": "quando o humanoide barato chegar (estimativas de 2 a 8 anos citadas por Gates)",
        "por_que": "precisa de mãos e de lidar com coisas que mudam de lugar",
    },
    "longa": {
        "nome": "transição longa",
        "prazo": "até uns 20 anos (ordem de grandeza de Gates para a transição toda)",
        "por_que": "o resultado é difícil de medir, ou é relação entre pessoas",
    },
}

DEGRAUS = ["AL1", "AL2", "AL3", "AL4", "AL5"]
CAMPOS = ["tarefa", "horas_semana", "onde", "conferivel", "degrau", "critica"]


class ErroTarefa(ValueError):
    pass


def _norm(txt):
    t = (txt or "").strip().lower()
    for a, b in (("ã", "a"), ("á", "a"), ("é", "e"), ("í", "i"), ("ó", "o"), ("ú", "u"), ("ê", "e"), ("ç", "c")):
        t = t.replace(a, b)
    return t


def ler_csv(texto):
    """Lê o CSV de tarefas. Colunas: tarefa, horas_semana, onde (tela|fisico|pessoa),
    conferivel (sim|parcial|nao), degrau (AL1..AL5), critica (sim|nao, opcional)."""
    linhas = list(csv.DictReader(io.StringIO(texto)))
    if not linhas:
        raise ErroTarefa("o arquivo não tem nenhuma tarefa")
    faltam = [c for c in CAMPOS[:5] if c not in linhas[0]]
    if faltam:
        raise ErroTarefa("faltam as colunas: " + ", ".join(faltam))
    tarefas = []
    for n, l in enumerate(linhas, start=2):
        nome = (l.get("tarefa") or "").strip()
        if not nome:
            raise ErroTarefa(f"linha {n}: tarefa sem nome")
        try:
            horas = float((l.get("horas_semana") or "0").replace(",", "."))
        except ValueError:
            raise ErroTarefa(f"linha {n}: horas_semana = {l.get('horas_semana')!r} não é número")
        if horas < 0:
            raise ErroTarefa(f"linha {n}: horas_semana negativa")
        onde = _norm(l.get("onde"))
        if onde not in ("tela", "fisico", "pessoa"):
            raise ErroTarefa(f"linha {n}: onde = {l.get('onde')!r}; use tela, fisico ou pessoa")
        conf = _norm(l.get("conferivel"))
        if conf not in ("sim", "parcial", "nao"):
            raise ErroTarefa(f"linha {n}: conferivel = {l.get('conferivel')!r}; use sim, parcial ou nao")
        degrau = (l.get("degrau") or "").strip().upper()
        if degrau not in DEGRAUS:
            raise ErroTarefa(f"linha {n}: degrau = {l.get('degrau')!r}; use AL1 a AL5")
        critica = _norm(l.get("critica")) == "sim"
        tarefas.append({"tarefa": nome, "horas": horas, "onde": onde, "conferivel": conf,
                        "degrau": degrau, "critica": critica})
    return tarefas


def onda(t):
    if t["onde"] == "fisico":
        return "fisica"
    if t["onde"] == "pessoa":
        return "longa"
    return "primeira" if t["conferivel"] in ("sim", "parcial") else "longa"


def teto(t):
    """Degrau máximo recomendado hoje.
    Relação entre pessoas: a IA ajuda (AL2), você faz. Físico: até o AL3 (a IA planeja e você aprova; o
    humanoide barato ainda não chegou). Tarefa crítica (dinheiro, saúde, contrato, dado de cliente): AL4."""
    if t["onde"] == "pessoa":
        return "AL2"
    if t["onde"] == "fisico":
        return "AL3"
    return "AL4" if t["critica"] else "AL5"


def proximo_degrau(t):
    i = DEGRAUS.index(t["degrau"])
    limite = DEGRAUS.index(teto(t))
    if i >= limite:
        return None
    return DEGRAUS[i + 1]


PASSO = {
    "AL2": "faça a próxima vez com a IA ao lado e guarde o pedido que funcionou num arquivo",
    "AL3": "transforme o pedido num roteiro fixo (entra, sai, como saber que ficou bom); a IA faz inteiro e você aprova",
    "AL4": "depois de umas 10 aprovações sem correção, ponha um conferidor e olhe só as divergências",
    "AL5": "agende a rotina e escreva quando ela deve parar e chamar você",
}


def analisar(tarefas):
    res = []
    for t in tarefas:
        o = onda(t)
        prox = proximo_degrau(t)
        res.append(dict(t, onda=o, proximo=prox, passo=PASSO.get(prox, "fique onde está: já chegou ao teto seguro")))
    ordem = {"primeira": 0, "fisica": 1, "longa": 2}
    res.sort(key=lambda r: (ordem[r["onda"]], -r["horas"]))
    return res


def resumo(res):
    total = sum(r["horas"] for r in res) or 0.0
    por = {k: sum(r["horas"] for r in res if r["onda"] == k) for k in ONDAS}
    pct = {k: (round(100 * v / total) if total else 0) for k, v in por.items()}
    no_terminal = sum(r["horas"] for r in res if r["onda"] == "primeira" and r["degrau"] in ("AL1", "AL2"))
    return {"total": total, "horas": por, "pct": pct, "primeira_ainda_manual": no_terminal}


def plano(res, n=3):
    """As n tarefas de primeira onda com mais horas que ainda podem subir um degrau."""
    alvo = [r for r in res if r["onda"] == "primeira" and r["proximo"]]
    alvo.sort(key=lambda r: -r["horas"])
    return alvo[:n]


def relatorio_md(res):
    s = resumo(res)
    h = lambda x: f"{x:g}"
    out = ["# Raio-x 2 e 20", "",
           "Prazos citados por Bill Gates na entrevista ao Decoder (The Verge). São estimativas, não datas.", "",
           "## Suas horas por onda", ""]
    for k, o in ONDAS.items():
        out.append(f"- **{o['nome']}** — {o['prazo']}: {h(s['horas'][k])} h/semana ({s['pct'][k]}%)")
    out += ["", f"Horas de primeira onda que você ainda faz à mão ou só com a IA ao lado (AL1/AL2): "
                f"**{h(s['primeira_ainda_manual'])} h/semana**.", "", "## Tarefa por tarefa", "",
            "| tarefa | h/sem | onda | degrau hoje | próximo | teto |", "|---|---|---|---|---|---|"]
    for r in res:
        out.append(f"| {r['tarefa']} | {h(r['horas'])} | {ONDAS[r['onda']]['nome']} | {r['degrau']} | "
                   f"{r['proximo'] or '—'} | {teto(r)} |")
    out += ["", "## Plano dos próximos 90 dias", ""]
    p = plano(res)
    if not p:
        out.append("Nenhuma tarefa de primeira onda para subir. Olhe as da onda física e da transição longa.")
    for i, r in enumerate(p, 1):
        out.append(f"{i}. **{r['tarefa']}** — {r['degrau']} → {r['proximo']}: {r['passo']}.")
    out += ["", "## Conferência", "", "relatorio-raiox-v1", ""]
    return "\n".join(out)
