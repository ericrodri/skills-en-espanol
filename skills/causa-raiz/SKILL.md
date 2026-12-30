---
name: causa-raiz
description: "Encuentra la causa de un error de programación con pruebas en lugar de suposiciones, lo reproduce, lo arregla en su origen y deja una prueba que lo habría detectado. Úsala cuando algo falla, da un resultado incorrecto, falla a veces o ya se ha intentado arreglar sin éxito."
license: MIT
---

# Buscar la causa de un fallo

Cambiar cosas hasta que deja de fallar no es arreglarlo. Primero se sabe por qué falla; después se toca el código.

## Pasos

1. **Escribe el fallo en una línea**: qué se esperaba, qué pasa y desde cuándo. Si no se sabe, pregúntalo.
2. **Reprodúcelo.** Con una prueba automática si se puede. Si falla solo a veces, busca qué cambia entre las veces que falla y las que no: datos, orden, hora, concurrencia, entorno. Si no consigues reproducirlo, dilo y pide el registro completo.
3. **Lee el error entero**, de abajo arriba, y el código al que apunta. El primer error suele ser el bueno; los demás son consecuencia.
4. **Acorta el espacio.** Divide por la mitad: ¿el dato ya llega mal aquí? Usa `git log` y `git bisect` si antes funcionaba.
5. **Formula una hipótesis que se pueda desmentir**: «si es la caché, vaciándola dará 3 en lugar de 2». Compruébala con un registro o un punto de parada antes de cambiar nada. Una hipótesis cada vez.
6. **Pregunta por qué hasta llegar al origen.** El valor es nulo → no se guardó → la validación lo descartó → el formulario envía otra clave. Se arregla lo último, no se añade un `if` al principio.
7. **Escribe la prueba** que falla por el mismo motivo. Arregla. Comprueba que pasa y ejecuta el resto.
8. **Busca hermanos**: el mismo error en otros sitios del proyecto.

## Qué entregar

- **Causa**, en una o dos frases que entienda alguien que no estaba.
- **Prueba de que es esa**: qué has comprobado.
- **El arreglo** y por qué en ese punto.
- **La prueba** añadida.
- Otros sitios con el mismo problema.

## Reglas

- Si llevas dos arreglos fallidos, para. La hipótesis es mala: vuelve al paso 3.
- Quita los registros y cambios de prueba al terminar.
- Si no has llegado a la causa, di hasta dónde sabes. «Ya no falla» no es una explicación.
- No tapes el error con un `try/catch` vacío ni subiendo un tiempo de espera.

---

Versión para copiar y pegar en ChatGPT, Gemini o Claude: [Debug con IA: prompt para encontrar la causa raíz de un bug](https://ia-skills.com/skills/debugger-con-analisis-de-causa-raiz)
