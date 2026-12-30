---
name: documentacion-tecnica
description: "Escribe documentación técnica en español que se puede seguir de principio a fin, con ejemplos que se han ejecutado y sin describir funciones que no existen. Úsala cuando pidan un README, documentar una API, una librería o una herramienta interna, o una guía de instalación."
license: MIT
---

# Documentación técnica que se lee

Quien abre la documentación quiere hacer una cosa y volver a su trabajo. Escríbela para esa persona.

## Antes de escribir

1. **Lee el código**, las pruebas y la documentación que haya. La verdad está en el código; si la documentación dice otra cosa, señálalo.
2. Decide **para quién** es y **qué tipo** de texto toca. No los mezcles:
   - *Primeros pasos*: de cero a algo que funciona.
   - *Guía*: cómo hacer una tarea concreta.
   - *Referencia*: todas las opciones, completas y ordenadas.
   - *Explicación*: por qué es así.

## README, por este orden

1. Qué es, en una o dos frases, y para qué **no** sirve.
2. El ejemplo más corto que funciona.
3. Requisitos con versiones e instalación.
4. Las tres o cuatro tareas más comunes.
5. Configuración, en tabla: nombre | qué hace | valor por defecto.
6. Problemas frecuentes, con el mensaje de error literal para que se pueda buscar.
7. Cómo contribuir y licencia, si procede.

## API

Por cada operación: qué hace, parámetros con tipo, si son obligatorios y su valor por defecto, un ejemplo completo de petición y respuesta, y los errores que puede devolver con lo que hay que hacer.

## Reglas

- **Ejecuta los ejemplos.** Si no puedes, márcalos como no probados. Un ejemplo que falla quita la confianza en todo lo demás.
- No documentes lo que supones. Si una opción no aparece en el código, no existe.
- Una idea por frase y el verbo delante: «Ejecuta», «Crea», «Abre».
- Términos técnicos: usa el que usa la gente. *Commit* o *token* no se traducen a la fuerza; «desplegar» o «rama» sí tienen nombre.
- Nada de «simplemente» ni «es muy fácil».
- No pongas claves reales en los ejemplos: `TU_CLAVE`.

---

Versión para copiar y pegar en ChatGPT, Gemini o Claude: [Escritor de documentación técnica que los devs realmente leen](https://ia-skills.com/skills/escritor-de-documentacion-tecnica-que-los-devs-realmente-leen)
