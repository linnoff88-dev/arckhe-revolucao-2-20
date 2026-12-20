# revolucao-2-20

[![Revolución 2·20 — los plazos de Bill Gates y qué cambia primero en tu trabajo](capa/capa.png)](https://linnoff88-dev.github.io/arckhe-revolucao-2-20/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 Español**

## Qué es

Bill Gates dio dos plazos en su entrevista con Decoder (The Verge): **2 a 3 años** para que el mercado laboral sufra efectos negativos importantes
y **unos 20 años** para completar la transición con IA y robots. Con este kit gratuito de ARCKHÉ AI puedes
entender qué cambia primero en TU trabajo y adaptarte a tiempo. Sube los peldaños del AL1 al AL5 hasta llegar a la terminal,
donde la IA pasa de ayudarte a hacer las tareas, revisar el resultado y avisarte.

Puedes usarlo sin saber programar. Ejecuta los comandos con Python 3 y lee el resultado.

## 📖 Guía de uso

Guía completa (página de presentación y paso a paso, con el diagnóstico que puedes hacer en el navegador): **https://linnoff88-dev.github.io/arckhe-revolucao-2-20/guia/es/**

## 🛠️ Construir desde cero

De una carpeta vacía a un kit que funciona, paso a paso, con instrucciones para Claude Code o Codex: **[PLAYBOOK.md](PLAYBOOK.md)** (en portugués).

## Qué incluye

| archivo | qué contiene |
|---|---|
| `PRAZOS.md` | Lo que Gates dijo sobre los plazos de 2 y 20 años, lo que citó de otras personas y nuestra interpretación |
| `python3 -m kit raiox` | El diagnóstico de tus tareas: en qué ola cae cada una y cuál es el siguiente peldaño |
| `python3 -m kit escada` | Los 5 peldaños y qué necesitas hacer en la terminal en cada uno |
| `python3 -m kit conferir` | La revisión del nivel AL4: indica solo lo que falló |
| `python3 -m kit agenda` | La línea de cron o del temporizador para el nivel AL5 (solo la muestra) |
| `escada-terminal/` | Un ejercicio por peldaño, desde `ls` hasta una rutina que se ejecuta sola |
| `exemplo/tarefas.csv` | Una semana de trabajo en una pequeña tienda ficticia para que hagas la prueba |

## El proceso, de principio a fin

| paso | qué hacer | comando | quién |
|---|---|---|---|
| 1 | Leer los dos plazos y el criterio de Gates | `python3 -m kit prazos` | 🧠 tú |
| 2 | Hacer una lista de tus tareas de la semana (la IA te ayuda a completarla) | `cat escada-terminal/al2-pedido.md` → guardar `minhas-tarefas.csv` | 🧠 tú + 🤖 IA |
| 3 | Ejecutar el diagnóstico | `python3 -m kit raiox minhas-tarefas.csv > relatorio.md` | ⚙️ kit |
| 4 | Revisar el informe | `python3 -m kit conferir relatorio.md` | ⚙️ kit |
| 5 | Ver tu peldaño y el siguiente ejercicio | `python3 -m kit escada --meu AL2` | 🧠 tú |
| 6 | Hacer los ejercicios de la escalera hasta el AL5 | `escada-terminal/README.md` | 🧠 tú |
| 7 | Dejar que la rutina semanal se ejecute sola | `bash escada-terminal/al5-rotina.sh` y `python3 -m kit agenda` | ⚙️ cron/temporizador |

## Empieza en 1 minuto

```bash
git clone https://github.com/linnoff88-dev/arckhe-revolucao-2-20 && cd revolucao-2-20
python3 -m kit raiox exemplo/tarefas.csv
python3 -m kit escada --meu AL2
python3 -m unittest discover -s tests      # 26 pruebas
```

## Cómo se clasifican las tareas

- **Primera ola (próximos 2 a 3 años).** Tareas que haces en una pantalla y cuyo resultado se puede comprobar. Según Gates,
  si se puede medir qué tan bien quedó una tarea, la máquina puede aprender de ese resultado. Por eso avanza primero en esas tareas.
- **Ola física.** Son tareas que requieren usar las manos. Dependen de que haya robots humanoides baratos. Gates cita estimaciones de otras personas que van de 2 a 8 años.
- **Transición larga (hasta unos 20 años).** Tareas con resultados difíciles de medir o que dependen del trato entre personas.
- **Límite de seguridad.** El trato entre personas se queda en AL2 (la IA te ayuda y tú haces la tarea). El trabajo físico se queda en AL3 y las tareas críticas, como las que involucran
  dinero, salud, contratos o datos de clientes, en AL4.

Los plazos son estimaciones de la entrevista. Los niveles AL vienen de
[Escada 2028](https://github.com/linnoff88-dev/futuro2028). Un posible AL6 con humanoides es una hipótesis del equipo del kit.

## Fuente

Bill Gates en conversación con Nilay Patel en Decoder, de The Verge. Mira también el proyecto
hermano [liberdade-de-criar](https://github.com/linnoff88-dev/liberdade-de-criar).

Proyectos y cursos gratuitos en https://arckhe
