---
name: optimizar-sql
description: "Diagnostica consultas SQL lentas con el plan de ejecución real, propone índices o una reescritura y mide la mejora antes y después. Úsala cuando una consulta tarda, hay un recorrido completo de tabla, un timeout de base de datos, o pidan índices o leer un EXPLAIN en PostgreSQL, MySQL, MariaDB o SQLite."
license: MIT
---

# Optimizar una consulta SQL

No se optimiza de memoria: se mide, se cambia una cosa y se vuelve a medir.

## Datos

La consulta, el motor y su versión, las tablas con sus índices, cuántas filas tienen y el plan de ejecución. Si tienes acceso a una base de datos de pruebas, consíguelo tú.

- PostgreSQL: `EXPLAIN (ANALYZE, BUFFERS) …`
- MySQL 8: `EXPLAIN ANALYZE …`
- MariaDB: `ANALYZE FORMAT=JSON …`
- SQLite: `EXPLAIN QUERY PLAN …`

**Cuidado:** `ANALYZE` ejecuta la consulta de verdad. Con `UPDATE` o `DELETE`, hazlo dentro de una transacción que luego se deshace, y nunca en producción sin permiso. En producción, limítate a leer.

## Pasos

1. **Lee el plan** y localiza dónde se va el tiempo. Señales habituales:
   - Muchas filas leídas y pocas devueltas: falta un índice o no se puede usar.
   - Filas estimadas muy distintas de las reales: estadísticas viejas (`ANALYZE tabla`).
   - Un paso pequeño repetido miles de veces: bucle anidado o consulta dentro de otra.
   - Ordenación en disco.
2. **Mira por qué no usa el índice que ya existe**: función sobre la columna (`WHERE date(creado) = …`), tipos distintos, `LIKE '%texto'`, orden de columnas en un índice compuesto.
3. **Propón el cambio más pequeño** que lo arregle: reescribir la condición, un índice, o ambos. En un índice compuesto, primero las columnas de igualdad y después las de rango u orden.
4. **Di lo que cuesta.** Cada índice ocupa espacio y frena las escrituras. Si uno nuevo hace inútil otro, dilo.
5. **Mide otra vez** con los mismos datos, varias veces, y enseña las dos cifras.

## Qué entregar

- Qué la hace lenta, en una frase y con la línea del plan que lo demuestra.
- La consulta o el índice nuevos, listos para copiar.
- Tiempo antes y después. Si no has podido medir, di «sin medir» y cómo hacerlo.
- Riesgos: bloqueos al crear el índice (`CREATE INDEX CONCURRENTLY` en PostgreSQL), escrituras más lentas.

## Reglas

- No prometas «cien veces más rápido» sin haberlo medido.
- Comprueba que la consulta reescrita devuelve **las mismas filas**.
- Si el problema es que se lanza mil veces desde el código, dilo: un índice no arregla eso.
- Con pocas filas, un recorrido completo es normal y no hay que tocarlo.

---

Versión para copiar y pegar en ChatGPT, Gemini o Claude: [Optimizador de queries SQL lentas con plan de ejecución](https://ia-skills.com/skills/optimizador-de-queries-sql-lentas-con-plan-de-ejecucion)
