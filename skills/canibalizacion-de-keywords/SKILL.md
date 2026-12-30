---
name: canibalizacion-de-keywords
description: "Detecta con datos de Search Console las páginas de una web que compiten por las mismas búsquedas y decide en cada caso si fusionarlas, diferenciarlas o dejarlas. Úsala cuando varias URL salen para la misma consulta, dos artículos tratan lo mismo o pidan consolidar contenido sin perder tráfico."
license: MIT
---

# Canibalización de palabras clave

Que dos páginas salgan para la misma búsqueda no siempre es un problema. Lo es cuando quieren responder a lo mismo y ninguna lo hace del todo.

## Datos

- Exportación de Search Console con **consulta y página juntas**, de tres a seis meses, con clics, impresiones y posición. Con las dos tablas por separado no se puede saber qué página salió para qué búsqueda.
- El sitemap o la lista de páginas, y cuáles son comerciales.

Si falta el cruce de consulta y página, explica cómo sacarlo: filtrar por consulta y mirar la pestaña de páginas, la API de Search Console o la conexión con Looker Studio.

## Pasos

1. **Agrupa por consulta** y quédate con las que tienen dos o más páginas con impresiones de verdad. Hazlo con código. Quita las búsquedas de marca y las anclas (`#`).
2. **Lee las páginas.** Los datos señalan sospechosas; solo el contenido dice si responden a lo mismo.
3. **Clasifica**: competencia real, solapamiento parcial o falso positivo (misma palabra, intención distinta).
4. **Decide** en cada competencia real:

   | Acción | Cuándo |
   |---|---|
   | Fusionar | Dicen casi lo mismo. Lo mejor de las dos en una y redirección 301 de la otra |
   | Diferenciar | Hay dos preguntas distintas mal repartidas |
   | Canonical | Duplicados técnicos: filtros, parámetros |
   | No tocar | Las dos reciben clics por motivos distintos |

5. Al fusionar, **se queda la que tiene más enlaces y mejor historial**, no la más nueva.
6. Cambia los enlaces internos para que apunten a la que queda, sin cadenas de redirecciones.

## Qué entregar

- Tabla de casos con los datos que los sostienen.
- Decisión y motivo de cada uno, y qué contenido se rescata.
- Lista de redirecciones: origen → destino.
- Qué consultas vigilar y durante cuánto tiempo.

## Reglas

- Pocas impresiones no prueban nada: di cuándo no hay datos suficientes.
- Anota las cifras de partida antes de cambiar nada, y cambia por tandas para saber qué funcionó.
- No prometas posiciones ni plazos.
- No borres ni redirijas nada sin el visto bueno del usuario.

---

Versión para copiar y pegar en ChatGPT, Gemini o Claude: [Canibalización de keywords: detecta las URLs que compiten entre sí y consolídalas](https://ia-skills.com/skills/canibalizacion-de-keywords-detecta-las-urls-que-compiten-entre-si-y-consolidalas)
