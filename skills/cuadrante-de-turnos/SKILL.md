---
name: cuadrante-de-turnos
description: "Hace un cuadrante de turnos que respeta descansos, horas de contrato y cobertura mínima, y lo comprueba con un programa en lugar de contar de memoria. Úsala cuando pidan un cuadrante, un horario de equipo, una rotación de turnos o revisar si un cuadrante cumple las reglas."
license: MIT
---

# Cuadrante de turnos

Un cuadrante que parece bien y tiene un descanso de nueve horas escondido no sirve. Aquí se hace y luego se comprueba con `scripts/comprobar_cuadrante.py`.

## Datos que necesitas

Pregunta de una vez lo que falte:

- Periodo, festivos y días en que se cierra.
- Personas, horas máximas de cada una en el periodo y días en que no están disponibles. No pidas el motivo: «no disponible» es suficiente.
- Turnos con su hora de inicio y de fin.
- Cuántas personas hacen falta en cada turno: laborables, fines de semana y festivos.
- Reglas del convenio o de la empresa.

Si el usuario no da reglas de descanso, usa como punto de partida 12 horas entre turnos y día y medio seguido a la semana, que es lo que fija con carácter general el Estatuto de los Trabajadores en España, y dile que lo compruebe con su convenio. En otros países, pregunta.

## Pasos

1. **Mira si es posible antes de empezar.** Cuenta turnos, no solo horas: con 40 horas y turnos de 7, cada persona hace 5 como mucho, aunque sobren horas. Mira también cada día por separado: cuántos puestos hay y cuántas personas pueden ir. Si no llega, dilo ya y explica qué falta.
2. Coloca primero las ausencias, después los turnos difíciles (noches, fines de semana, festivos) repartidos por igual, y al final el resto. Si en el periodo no se pueden repartir, di a quién le toca compensar en el siguiente.
3. Guarda el resultado como `cuadrante.csv` y las reglas como `reglas.json`, con el formato de abajo. Si ya hay archivos con ese nombre, usa otro: no los sobrescribas.
4. Ejecuta el comprobador, con la ruta completa de la carpeta de esta skill (en Windows puede ser `python` o `py`):

   ```bash
   python3 RUTA_DE_LA_SKILL/scripts/comprobar_cuadrante.py cuadrante.csv reglas.json
   ```

5. Corrige lo que señale y repite. Si tras varios intentos queda algún incumplimiento, enséñalo; no lo escondas. Entre dejar un turno corto y saltarse un descanso o las horas de contrato, deja el turno corto y di qué lo arreglaría.

## Formato

`cuadrante.csv`: una fila por persona y una columna por día, con la fecha en la cabecera.

```csv
persona,2027-02-01,2027-02-02,2027-02-03
Ana,M,M,L
Luis,T,L,M
```

`reglas.json`:

```json
{
  "turnos": {"M": ["07:00", "15:00"], "T": ["15:00", "23:00"], "N": ["23:00", "07:00"]},
  "libres": ["L", "V"],
  "descanso_entre_turnos": 12,
  "descanso_semanal": 36,
  "horas_maximas": {"Ana": 160, "Luis": 120},
  "festivos": ["2027-02-28"],
  "cerrados": ["domingo", "2027-02-15"],
  "cobertura": {
    "laborable": {"M": 2, "T": 2, "N": 1},
    "fin_de_semana": {"M": 1, "T": 1, "N": 1},
    "festivo": {"M": 1, "T": 1, "N": 1}
  }
}
```

`cerrados` admite días de la semana y fechas sueltas; esos días no se pide a nadie. Si no se cierra nunca, quita esa línea.

## Qué entregar

1. El cuadrante en tabla, y el CSV para abrirlo en una hoja de cálculo.
2. La tabla por persona que da el programa: horas, noches, fines de semana y festivos.
3. Los incumplimientos que queden, uno a uno.

## Reglas

- No digas que cumple si no has ejecutado el programa. Si no puedes ejecutar código, dilo y cuenta a la vista.
- Escribe lo que has dado por supuesto: país, festivos, y que no sabes qué turno hizo cada uno el último día del periodo anterior.
- El programa no conoce el convenio: comprueba solo lo que hay en `reglas.json`.
- Ante un cambio («Ana no puede el 14»), toca los menos días posibles y vuelve a comprobar todo.

---

Versión para copiar y pegar en ChatGPT, Gemini o Claude: [Prompt para hacer un cuadrante de turnos con IA que respete descansos y comprobar que cuadra](https://ia-skills.com/skills/prompt-para-hacer-un-cuadrante-de-turnos-con-ia-que-respete-descansos-y-comprobar-que-cuadra)
