import io
import os
import re
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)

from kit import conferir, escada, raiox  # noqa: E402
from kit.__main__ import main  # noqa: E402

EXEMPLO = os.path.join(RAIZ, "exemplo", "tarefas.csv")
CAB = "tarefa,horas_semana,onde,conferivel,degrau,critica\n"


def ler(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


def tarefas(*linhas):
    return raiox.ler_csv(CAB + "\n".join(linhas))


class Raiox(unittest.TestCase):
    def test_tela_conferivel_e_primeira_onda(self):
        t = tarefas("Relatório,4,tela,sim,AL1,nao")[0]
        self.assertEqual(raiox.onda(t), "primeira")

    def test_tela_nao_conferivel_e_transicao_longa(self):
        t = tarefas("Poesia,2,tela,nao,AL2,nao")[0]
        self.assertEqual(raiox.onda(t), "longa")

    def test_fisico_depende_do_humanoide(self):
        t = tarefas("Estoque,5,fisico,sim,AL1,nao")[0]
        self.assertEqual(raiox.onda(t), "fisica")

    def test_pessoa_fica_na_transicao_longa(self):
        t = tarefas("Cuidar,5,pessoa,nao,AL1,nao")[0]
        self.assertEqual(raiox.onda(t), "longa")

    def test_critica_para_no_al4(self):
        t = tarefas("Extrato,3,tela,sim,AL4,sim")[0]
        self.assertIsNone(raiox.proximo_degrau(t))
        t = tarefas("Extrato,3,tela,sim,AL3,sim")[0]
        self.assertEqual(raiox.proximo_degrau(t), "AL4")

    def test_teto_por_onde(self):
        self.assertEqual(raiox.teto(tarefas("Treinar,2,pessoa,nao,AL1,nao")[0]), "AL2")
        self.assertIsNone(raiox.proximo_degrau(tarefas("Treinar,2,pessoa,nao,AL2,nao")[0]))
        self.assertEqual(raiox.teto(tarefas("Estoque,5,fisico,sim,AL1,nao")[0]), "AL3")

    def test_nao_critica_sobe_ate_al5(self):
        t = tarefas("Agenda,3,tela,sim,AL4,nao")[0]
        self.assertEqual(raiox.proximo_degrau(t), "AL5")
        t = tarefas("Agenda,3,tela,sim,AL5,nao")[0]
        self.assertIsNone(raiox.proximo_degrau(t))

    def test_acentos_e_virgula_decimal(self):
        t = tarefas('Entrega,"2,5",físico,não,al1,não')[0]
        self.assertEqual(t["horas"], 2.5)
        self.assertEqual(t["onde"], "fisico")
        self.assertEqual(t["degrau"], "AL1")

    def test_erros_claros(self):
        with self.assertRaisesRegex(raiox.ErroTarefa, "use tela, fisico ou pessoa"):
            tarefas("X,1,nuvem,sim,AL1,nao")
        with self.assertRaisesRegex(raiox.ErroTarefa, "degrau"):
            tarefas("X,1,tela,sim,AL9,nao")
        with self.assertRaisesRegex(raiox.ErroTarefa, "número"):
            tarefas("X,muito,tela,sim,AL1,nao")
        with self.assertRaisesRegex(raiox.ErroTarefa, "colunas"):
            raiox.ler_csv("nome,horas\nx,1\n")
        with self.assertRaisesRegex(raiox.ErroTarefa, "nenhuma"):
            raiox.ler_csv(CAB)

    def test_plano_pega_primeira_onda_com_mais_horas(self):
        res = raiox.analisar(raiox.ler_csv(ler(EXEMPLO)))
        p = raiox.plano(res)
        self.assertEqual(len(p), 3)
        self.assertTrue(all(r["onda"] == "primeira" for r in p))
        self.assertEqual(p[0]["tarefa"], "Responder e-mails de clientes")
        horas = [r["horas"] for r in p]
        self.assertEqual(horas, sorted(horas, reverse=True))

    def test_resumo_do_exemplo(self):
        res = raiox.analisar(raiox.ler_csv(ler(EXEMPLO)))
        s = raiox.resumo(res)
        self.assertEqual(s["total"], 39)
        self.assertEqual(s["horas"]["primeira"], 16)
        self.assertEqual(s["horas"]["fisica"], 11)
        self.assertEqual(s["horas"]["longa"], 12)
        self.assertEqual(s["primeira_ainda_manual"], 16)


class Conferir(unittest.TestCase):
    def setUp(self):
        res = raiox.analisar(raiox.ler_csv(ler(EXEMPLO)))
        self.md = raiox.relatorio_md(res)

    def test_relatorio_do_kit_passa(self):
        self.assertEqual(conferir.conferir(self.md), [])

    def test_aponta_secao_que_falta(self):
        quebrado = self.md.replace("## Plano dos próximos 90 dias", "## Outra coisa")
        falhas = conferir.conferir(quebrado)
        self.assertTrue(any("90 dias" in f for f in falhas))

    def test_aponta_porcentagem_errada(self):
        quebrado = re.sub(r"\((\d+)%\)", "(90%)", self.md, count=1)
        self.assertTrue(any("somam" in f for f in conferir.conferir(quebrado)))

    def test_texto_qualquer_reprova(self):
        self.assertGreaterEqual(len(conferir.conferir("olá")), 4)


class Escada(unittest.TestCase):
    def test_cinco_degraus_sem_al6(self):
        ids = [d["id"] for d in escada.DEGRAUS]
        self.assertEqual(ids, ["AL1", "AL2", "AL3", "AL4", "AL5"])
        self.assertIn("hipótese", escada.FONTE)

    def test_proximo_degrau_aponta_exercicio(self):
        t = escada.texto("AL2")
        self.assertIn("você está aqui", t)
        self.assertIn("Seu próximo degrau: AL3", t)

    def test_do_al3_em_diante_e_terminal(self):
        for d in escada.DEGRAUS[2:]:
            self.assertRegex(d["comando"], r"python3 -m kit|al5-rotina")
        self.assertIn("terminal", escada.texto())

    def test_exercicios_existem(self):
        guia = ler(os.path.join(RAIZ, "escada-terminal", "README.md"))
        for d in escada.DEGRAUS:
            self.assertIn(f'id="{d["id"].lower()}"', guia)


class Cli(unittest.TestCase):
    def rodar(self, *args):
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = main(list(args))
        return rc, buf.getvalue()

    def test_raiox_json(self):
        rc, out = self.rodar("raiox", EXEMPLO, "--json")
        self.assertEqual(rc, 0)
        self.assertIn('"plano"', out)

    def test_escada_meu_invalido(self):
        rc, _ = self.rodar("escada", "--meu", "AL7")
        self.assertEqual(rc, 2)

    def test_conferir_reprova_com_1(self):
        with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False, encoding="utf-8") as f:
            f.write("nada")
        rc, out = self.rodar("conferir", f.name)
        os.unlink(f.name)
        self.assertEqual(rc, 1)
        self.assertIn("REPROVADO", out)

    def test_agenda_nao_instala(self):
        rc, out = self.rodar("agenda", "--hora", "6")
        self.assertEqual(rc, 0)
        self.assertIn("0 6 * * 1", out)
        self.assertIn("Nada foi instalado", out)

    def test_prazos_le_o_arquivo(self):
        rc, out = self.rodar("prazos")
        self.assertEqual(rc, 0)
        self.assertIn("20 anos", out)


class RotinaAL5(unittest.TestCase):
    def test_rotina_passa_e_nao_deixa_alerta(self):
        with tempfile.TemporaryDirectory() as d:
            subprocess.run(["cp", "-r", os.path.join(RAIZ, "kit"), os.path.join(RAIZ, "exemplo"),
                            os.path.join(RAIZ, "escada-terminal"), os.path.join(RAIZ, "PRAZOS.md"), d], check=True)
            r = subprocess.run(["bash", os.path.join(d, "escada-terminal", "al5-rotina.sh")],
                               capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            self.assertFalse(os.path.exists(os.path.join(d, "ALERTA.txt")))
            self.assertTrue(os.path.exists(os.path.join(d, "relatorio.md")))

    def test_rotina_com_csv_quebrado_gera_alerta(self):
        with tempfile.TemporaryDirectory() as d:
            subprocess.run(["cp", "-r", os.path.join(RAIZ, "kit"), os.path.join(RAIZ, "exemplo"),
                            os.path.join(RAIZ, "escada-terminal"), d], check=True)
            ruim = os.path.join(d, "ruim.csv")
            with open(ruim, "w", encoding="utf-8") as f:
                f.write(CAB + "X,1,nuvem,sim,AL1,nao\n")
            r = subprocess.run(["bash", os.path.join(d, "escada-terminal", "al5-rotina.sh"), ruim],
                               capture_output=True, text=True)
            self.assertEqual(r.returncode, 1)
            alerta = ler(os.path.join(d, "ALERTA.txt"))
            self.assertIn("raio-x não rodou", alerta)
            self.assertIn("nuvem", alerta)


if __name__ == "__main__":
    unittest.main()
