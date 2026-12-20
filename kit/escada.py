"""A escada AL1–AL5 (a mesma do projeto Escada 2028) e o que cada degrau pede do terminal.

A tese do kit: no chat você sobe até o AL2. Do AL3 em diante a IA precisa de coisas que a janela de
conversa não guarda sozinha: um arquivo com o roteiro, um comando que roda a tarefa inteira, um conferidor
que diz se ficou bom e uma agenda que roda sem você. Tudo isso mora no terminal.
"""

DEGRAUS = [
    {
        "id": "AL1", "nome": "Manual", "quem": "você faz tudo, à mão",
        "terminal": "abrir o terminal e ver os seus arquivos: você descobre onde as coisas estão",
        "comando": "ls exemplo/ && cat exemplo/tarefas.csv",
        "exercicio": "escada-terminal/README.md#al1",
    },
    {
        "id": "AL2", "nome": "Assistido", "quem": "você, com a IA ao lado, decide cada passo",
        "terminal": "guardar o pedido que funcionou num arquivo, em vez de perder no histórico do chat",
        "comando": "cat escada-terminal/al2-pedido.md",
        "exercicio": "escada-terminal/README.md#al2",
    },
    {
        "id": "AL3", "nome": "Autônomo com controle", "quem": "a IA faz a tarefa inteira; você aprova",
        "terminal": "um comando roda a tarefa inteira a partir do roteiro e entrega um arquivo para você aprovar",
        "comando": "python3 -m kit raiox exemplo/tarefas.csv > relatorio.md",
        "exercicio": "escada-terminal/README.md#al3",
    },
    {
        "id": "AL4", "nome": "Verificação", "quem": "a IA faz e entrega; você só confere",
        "terminal": "um conferidor diz se o resultado passou; você olha só o que ele aponta",
        "comando": "python3 -m kit conferir relatorio.md",
        "exercicio": "escada-terminal/README.md#al4",
    },
    {
        "id": "AL5", "nome": "Autônomo total", "quem": "a IA opera, confere e chama você só na exceção",
        "terminal": "uma agenda (cron ou timer) roda a rotina e só escreve um ALERTA quando precisa de você",
        "comando": "bash escada-terminal/al5-rotina.sh && python3 -m kit agenda",
        "exercicio": "escada-terminal/README.md#al5",
    },
]

FONTE = "Degraus do projeto Escada 2028 (linnoff88-dev/futuro2028). AL6 não existe na escada: é hipótese."


def degrau(id_):
    for d in DEGRAUS:
        if d["id"] == id_.upper():
            return d
    raise KeyError(id_)


def texto(meu=None):
    out = ["A escada AL1–AL5 e o terminal", ""]
    for d in DEGRAUS:
        marca = "  <- você está aqui" if meu and d["id"] == meu.upper() else ""
        out.append(f"{d['id']} {d['nome']}: {d['quem']}{marca}")
        out.append(f"    no terminal: {d['terminal']}")
        out.append(f"    $ {d['comando']}")
    out += ["", "Do AL3 em diante a IA precisa de arquivo, comando, conferidor e agenda: é por isso que",
            "quem sobe a escada acaba dominando o terminal.", FONTE]
    if meu:
        ids = [d["id"] for d in DEGRAUS]
        i = ids.index(meu.upper())
        if i + 1 < len(ids):
            prox = DEGRAUS[i + 1]
            out += ["", f"Seu próximo degrau: {prox['id']} — faça o exercício em {prox['exercicio']}"]
        else:
            out += ["", "Você está no topo. Tarefa crítica volta para o AL4: a IA faz e você confere."]
    return "\n".join(out)
