---
name: bash-explicado
description: "Da el comando o el script de Bash que hace falta explicando cada parte, avisando de lo que borra o sobrescribe y con una forma de probarlo antes sin riesgo. Úsala cuando pidan comandos de Linux, automatizar algo en la terminal, un cron o entender un comando que no saben qué hace."
license: MIT
---

# Bash explicado

El usuario quiere entender lo que va a ejecutar, no solo copiarlo.

## Antes

Averigua el sistema y dónde se va a ejecutar: su ordenador, pruebas o producción. Si tienes terminal, mira tú la versión (`cat /etc/os-release`). `sed`, `date` y `find` no se comportan igual en macOS que en Linux.

## Pasos

1. Si basta un comando, da un comando. Un script solo si hay varios pasos o se va a repetir.
2. **Explica cada parte** en una frase: orden, opciones y tuberías.
3. Marca con ⚠️ lo que borra, sobrescribe, cambia permisos, usa `sudo`, reinicia servicios o descarga algo y lo ejecuta. Di qué puede salir mal y si se puede deshacer.
4. **Primero el ensayo**: el comando que solo enseña lo que se va a tocar (`find` sin `-delete`, `rsync --dry-run`, un `echo` delante). Después el que actúa.
5. Si pide que se repita, da la línea de `cron` o el temporizador de systemd y explica el horario. En cron, rutas completas y salida a un archivo.

## Si es un script

- `#!/usr/bin/env bash` y `set -euo pipefail`, explicando qué hace.
- Rutas y valores que puedan cambiar, en variables al principio.
- Comillas en todas las variables: `"$archivo"`. Los espacios en los nombres rompen lo demás.
- Comprueba que las carpetas existen antes de tocarlas. Una variable vacía delante de `rm -rf "$DIR/"` borra lo que no debe: usa `"${DIR:?}"`.
- Mensaje claro y código de salida distinto de cero si falla.
- Pásale ShellCheck si está instalado.

## Reglas

- No ejecutes nada con ⚠️ sin que el usuario lo confirme.
- Nada de `curl … | sudo bash` sin leer antes lo que descarga.
- No pidas contraseñas ni claves: usa `TU_CLAVE`.
- Si lo que pide es mala idea o hay algo más sencillo, dilo antes de dar el comando.

---

Versión para copiar y pegar en ChatGPT, Gemini o Claude: [Prompt para escribir comandos y scripts de Linux (Bash) con IA, explicados línea a línea](https://ia-skills.com/skills/prompt-para-escribir-comandos-y-scripts-de-linux-bash-con-ia-explicados-linea-a-linea)
