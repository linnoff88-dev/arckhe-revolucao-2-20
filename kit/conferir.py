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
