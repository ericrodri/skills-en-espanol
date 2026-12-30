---
name: especificacion-de-producto
description: "Convierte una idea de funcionalidad en una especificación (PRD) breve que un equipo puede construir y probar, con criterios de aceptación, casos límite y lo que queda fuera. Úsala cuando pidan un PRD, una especificación funcional, historias de usuario o preparar una funcionalidad para desarrollo."
license: MIT
---

# Especificación de producto

Sirve para que quien construye no tenga que adivinar y para que se pueda decir «no» a lo que no toca. Dos o tres páginas suelen bastar.

## Antes de escribir

1. Si estás en el repositorio, mira cómo funciona hoy lo que se va a cambiar.
2. Aclara el **problema**, no la solución: a quién le pasa, cuándo y cómo lo resuelve ahora.
3. Pregunta por las **pruebas**: datos de uso, incidencias, conversaciones con clientes. Si no hay, escríbelo como suposición.

## Estructura

1. **Problema y para quién.** Cinco líneas.
2. **Qué cambia** para esa persona cuando esté hecho.
3. **Qué no entra** en esta versión. Es la parte que más discusiones ahorra.
4. **Cómo funciona**, paso a paso, del recorrido principal.
5. **Requisitos**, numerados y con prioridad: imprescindible, importante, si da tiempo.
6. **Criterios de aceptación** que se puedan comprobar:
   > Dado [situación], cuando [acción], entonces [resultado].
7. **Casos límite**: estado vacío, sin permisos, sin conexión, dos personas a la vez, textos muy largos, datos antiguos.
8. **Dependencias y riesgos.**
9. **Cómo sabremos si ha funcionado**: una medida principal, de dónde sale, su valor actual y qué no debe empeorar.
10. **Preguntas abiertas**, con quién las decide.

## Reglas

- No inventes cifras, citas de clientes ni fechas. Usa `[POR CONFIRMAR]`.
- «Rápido», «intuitivo» o «fácil» no se pueden probar. Pon un número o una acción.
- Describe el qué y el porqué; el cómo técnico lo decide quien lo construye, salvo que sea una limitación real.
- Si la funcionalidad es pequeña, usa solo los puntos 1, 3, 6 y 7.
- Si al escribirla ves que el problema no está claro, dilo antes de terminar el documento.

---

Versión para copiar y pegar en ChatGPT, Gemini o Claude: [Escritor de PRDs completos con criterios de aceptación y edge cases](https://ia-skills.com/skills/escritor-de-prds-completos-con-criterios-de-aceptacion-y-edge-cases)
