---
name: revisar-codigo
description: "Revisa un cambio de código como lo haría un compañero con experiencia, busca fallos que de verdad se puedan dar y los explica con el caso que los provoca. Úsala cuando pidan revisar código, una pull request, un diff o decir si algo está listo para subir a producción."
license: MIT
---

# Revisar código

Una revisión sirve si evita un fallo. Diez comentarios sobre nombres de variables tapan el que importaba.

## Antes de opinar

1. Mira el cambio completo (`git diff`, la pull request o los archivos que te den) y averigua qué pretende: título, descripción, incidencia enlazada.
2. Lee el código que lo rodea: quién llama a lo que cambia, qué pruebas hay y las normas del proyecto (`CONTRIBUTING`, `CLAUDE.md`, `AGENTS.md`).
3. Si puedes, ejecuta las pruebas. Di si lo has hecho.

## Qué buscar, por este orden

1. **Que no haga lo que dice**: casos límite, valores nulos, listas vacías, zonas horarias, redondeos.
2. **Que rompa otra cosa**: contratos que cambian, migraciones que no se pueden deshacer, datos antiguos que no encajan.
3. **Seguridad**: entrada sin validar que llega a SQL, HTML o la terminal; permisos que no se comprueban; secretos en el código.
4. **Concurrencia y fallos a medias**: dos peticiones a la vez, un servicio externo que no contesta, reintentos que duplican.
5. **Rendimiento con datos reales**: consultas dentro de un bucle, cargar todo en memoria.
6. **Pruebas**: si el fallo que arregla tiene una prueba que antes fallaba.

El estilo lo decide el formateador. No lo comentes salvo que impida entender el código.

## Antes de escribir un hallazgo

Intenta demostrar que te equivocas. ¿Lo valida alguien antes? ¿Es alcanzable? Si no puedes describir la entrada concreta que lo provoca, es una duda, no un fallo.

## Qué entregar

- **Veredicto**: listo, listo con cambios o no está listo. Sin nota numérica.
- **Hallazgos** de más a menos graves, cada uno con `archivo:línea`, qué pasa, **el caso que lo provoca** y el arreglo propuesto.
- **Dudas** para el autor, aparte.
- **Qué no has revisado.**

Si no encuentras nada importante, dilo en una frase. No rellenes.

---

Versión para copiar y pegar en ChatGPT, Gemini o Claude: [Code review profesional con checklist completo](https://ia-skills.com/skills/code-review-profesional-con-checklist-completo)
