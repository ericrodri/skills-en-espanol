#!/usr/bin/env python3
"""Comprueba un cuadrante de turnos contra unas reglas.

Uso:
    python3 comprobar_cuadrante.py cuadrante.csv reglas.json

Solo usa la biblioteca estándar y no escribe ningún archivo. Termina con
código 0 si todo se cumple, 1 si hay incumplimientos y 2 si los datos
de entrada no son válidos.
"""

import csv
import json
import sys
from datetime import date, datetime, time, timedelta


DIAS_SEMANA = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]


class DatosNoValidos(Exception):
    pass


def leer_cuadrante(ruta):
    with open(ruta, encoding="utf-8-sig", newline="") as archivo:
        muestra = archivo.read(4096)
        archivo.seek(0)
        separador = ";" if muestra.count(";") > muestra.count(",") else ","
        filas = [fila for fila in csv.reader(archivo, delimiter=separador) if any(c.strip() for c in fila)]

    if len(filas) < 2:
        raise DatosNoValidos("El cuadrante no tiene personas.")

    try:
        dias = [date.fromisoformat(celda.strip()) for celda in filas[0][1:]]
    except ValueError as error:
        raise DatosNoValidos(f"Las fechas de la cabecera deben ser como 2027-02-01 ({error}).")

    for anterior, siguiente in zip(dias, dias[1:]):
        if siguiente - anterior != timedelta(days=1):
            raise DatosNoValidos(f"Faltan días o están desordenados entre {anterior} y {siguiente}.")

    personas = {}
    for fila in filas[1:]:
        nombre = fila[0].strip()
        codigos = [celda.strip() for celda in fila[1:]]
        if nombre in personas:
            raise DatosNoValidos(f"«{nombre}» aparece dos veces.")
        if len(codigos) != len(dias):
            raise DatosNoValidos(f"«{nombre}» tiene {len(codigos)} días y la cabecera, {len(dias)}.")
        personas[nombre] = codigos

    return dias, personas


def leer_turnos(reglas):
    turnos = {}
    for codigo, (inicio, fin) in reglas["turnos"].items():
        inicio, fin = time.fromisoformat(inicio), time.fromisoformat(fin)
        base = date(2000, 1, 1)
        duracion = datetime.combine(base, fin) - datetime.combine(base, inicio)
        if duracion <= timedelta(0):  # acaba al día siguiente
            duracion += timedelta(days=1)
        turnos[codigo] = (inicio, duracion)
    return turnos


def leer_cerrados(reglas, dias):
    cerrados = set()
    for valor in reglas.get("cerrados", []):
        nombre = valor.strip().lower().replace("miercoles", "miércoles").replace("sabado", "sábado")
        if nombre in DIAS_SEMANA:
            cerrados.update(d for d in dias if d.weekday() == DIAS_SEMANA.index(nombre))
        else:
            cerrados.add(date.fromisoformat(valor))
    return cerrados


def tipo_de_dia(dia, festivos):
    if dia in festivos:
        return "festivo"
    return "fin_de_semana" if dia.weekday() >= 5 else "laborable"


def horas(intervalo):
    return intervalo.total_seconds() / 3600


def comprobar(dias, personas, reglas):
    turnos = leer_turnos(reglas)
    libres = set(reglas.get("libres", ["L"]))
    festivos = {date.fromisoformat(d) for d in reglas.get("festivos", [])}
    cerrados = leer_cerrados(reglas, dias)
    minimo = reglas.get("descanso_entre_turnos")
    semanal = reglas.get("descanso_semanal")
    maximas = reglas.get("horas_maximas", {})
    fallos, resumen = [], []

    for nombre in maximas:
        if nombre not in personas:
            raise DatosNoValidos(f"«{nombre}» tiene horas máximas, pero no está en el cuadrante.")

    inicio_periodo = datetime.combine(dias[0], time())
    fin_periodo = datetime.combine(dias[-1] + timedelta(days=1), time())

    for nombre, codigos in personas.items():
        trabajados = []
        fila = {"persona": nombre, "horas": 0.0, "noches": 0, "fin_de_semana": 0, "festivos": 0}

        for dia, codigo in zip(dias, codigos):
            if codigo in libres:
                continue
            if codigo not in turnos:
                raise DatosNoValidos(f"{nombre}, {dia}: el código «{codigo}» no está en turnos ni en libres.")
            if dia in cerrados:
                fallos.append(f"{nombre}: tiene turno {codigo} el {dia:%d/%m}, que se cierra.")
            hora, duracion = turnos[codigo]
            empieza = datetime.combine(dia, hora)
            termina = empieza + duracion
            trabajados.append((empieza, termina, codigo))
            fila["horas"] += horas(duracion)
            fila["noches"] += termina.date() > dia and termina.time() > time()
            fila["fin_de_semana"] += dia.weekday() >= 5
            fila["festivos"] += dia in festivos

        if minimo is not None:
            for (_, fin, antes), (empieza, _, despues) in zip(trabajados, trabajados[1:]):
                if horas(empieza - fin) < minimo:
                    fallos.append(
                        f"{nombre}: solo {horas(empieza - fin):g} h de descanso entre {antes} del "
                        f"{fin - turnos[antes][1]:%d/%m} y {despues} del {empieza:%d/%m} (mínimo {minimo:g})."
                    )

        if semanal is not None:
            huecos, desde = [], inicio_periodo
            for empieza, termina, _ in trabajados:
                huecos.append((desde, empieza))
                desde = termina
            huecos.append((desde, fin_periodo))
            fallos.extend(semanas_sin_descanso(nombre, dias, huecos, semanal))

        if nombre in maximas and fila["horas"] > maximas[nombre]:
            fallos.append(f"{nombre}: {fila['horas']:g} h y su máximo es {maximas[nombre]:g}.")

        resumen.append(fila)

    for posicion, dia in enumerate(dias):
        if dia in cerrados:
            continue
        necesarias = reglas.get("cobertura", {}).get(tipo_de_dia(dia, festivos), {})
        for codigo, cuantas in necesarias.items():
            if codigo not in turnos:
                raise DatosNoValidos(f"La cobertura pide el turno «{codigo}», que no existe.")
            hay = sum(codigos[posicion] == codigo for codigos in personas.values())
            if hay < cuantas:
                fallos.append(f"{dia:%d/%m}: turno {codigo} con {hay} de {cuantas} personas.")

    return resumen, fallos


def semanas_sin_descanso(nombre, dias, huecos, minimo):
    """Semanas completas (de lunes a domingo) sin un descanso seguido suficiente.

    Un descanso a caballo entre dos semanas cuenta para la que contiene su
    punto medio, para que no valga por dos. Uno que cubra por sí solo el
    mínimo dentro de una semana cuenta siempre en ella.
    """
    fallos = []
    for lunes in (d for d in dias if d.weekday() == 0):
        if lunes + timedelta(days=6) > dias[-1]:
            break
        desde = datetime.combine(lunes, time())
        hasta = desde + timedelta(days=7)
        cumple = False
        for inicio, fin in huecos:
            if horas(fin - inicio) < minimo:
                continue
            dentro = min(fin, hasta) - max(inicio, desde)
            medio = inicio + (fin - inicio) / 2
            if horas(dentro) >= minimo or desde <= medio < hasta:
                cumple = True
                break
        if not cumple:
            fallos.append(f"{nombre}: sin {minimo:g} h seguidas de descanso en la semana del {lunes:%d/%m}.")
    return fallos


def imprimir(resumen, fallos):
    ancho = max(len("Persona"), *(len(f["persona"]) for f in resumen))
    print(f"{'Persona':<{ancho}}  Horas  Noches  Días de fin de semana  Festivos")
    for f in resumen:
        print(f"{f['persona']:<{ancho}}  {f['horas']:>5g}  {f['noches']:>6}  {f['fin_de_semana']:>21}  {f['festivos']:>8}")
    print()
    if not fallos:
        print("Cumple todas las reglas de reglas.json.")
        return
    print(f"{len(fallos)} incumplimiento{'s' if len(fallos) != 1 else ''}:")
    for fallo in fallos:
        print(f"- {fallo}")


def main(argumentos):
    for salida in (sys.stdout, sys.stderr):
        if hasattr(salida, "reconfigure"):
            salida.reconfigure(encoding="utf-8")
    if len(argumentos) != 3:
        print(__doc__.strip(), file=sys.stderr)
        return 2
    try:
        dias, personas = leer_cuadrante(argumentos[1])
        with open(argumentos[2], encoding="utf-8") as archivo:
            reglas = json.load(archivo)
        resumen, fallos = comprobar(dias, personas, reglas)
    except (DatosNoValidos, OSError, ValueError, KeyError) as error:
        print(f"No se puede comprobar: {error}", file=sys.stderr)
        return 2
    imprimir(resumen, fallos)
    return 1 if fallos else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
