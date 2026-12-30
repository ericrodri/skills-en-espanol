---
name: auditar-seguridad
description: "Busca vulnerabilidades en el código de un proyecto propio siguiendo el OWASP Top 10, confirma que son alcanzables y propone el arreglo y la prueba. Úsala cuando pidan una auditoría de seguridad, revisar permisos, inyecciones, secretos expuestos o preparar una aplicación antes de publicarla."
license: MIT
---

# Auditar la seguridad de un proyecto

Es una revisión de código para el equipo que lo mantiene. No ataques sistemas en marcha ni pruebes nada contra un servidor que no sea del usuario o que no esté autorizado.

## Pasos

1. **Dibuja el mapa.** Qué entra desde fuera (rutas, formularios, archivos, webhooks, colas), quién puede llamar a cada cosa y dónde están los datos sensibles.
2. **Sigue los datos** desde cada entrada hasta donde se usan: base de datos, HTML, terminal, sistema de archivos, peticiones a otros servidores.
3. **Revisa por categorías del OWASP Top 10**, con más tiempo para las que más se dan:
   - **Control de acceso**: ¿se comprueba que el recurso es de quien lo pide, o solo que ha iniciado sesión? Cambiar un identificador en la dirección es el fallo más común.
   - **Inyección**: SQL, HTML, órdenes de terminal, plantillas.
   - **Configuración**: modo de depuración, CORS abierto, cabeceras, contenedores con permisos de más.
   - **Secretos y cifrado**: claves en el repositorio o en su historial, contraseñas sin un algoritmo adecuado.
   - **Autenticación**: límites de intentos, recuperación de contraseña, caducidad de sesiones.
   - **Dependencias**: ejecuta la herramienta del ecosistema (`npm audit`, `composer audit`, `pip-audit`…).
   - **Peticiones a otros servidores** con una dirección que elige el usuario.
   - **Registros**: qué se guarda y si se cuelan datos personales.
4. **Confirma cada hallazgo.** Lee el código que hay entre medias. Si algo ya lo impide, no es una vulnerabilidad.

## Qué entregar

Por cada hallazgo confirmado:

- `archivo:línea` y categoría.
- **Gravedad** según lo que consigue un atacante y lo que necesita para lograrlo. Explícala con palabras; no inventes una puntuación CVSS.
- Qué podría pasar, en un ejemplo.
- El arreglo, en código, y una prueba que falle sin él.

Al final: las sospechas sin confirmar, lo que no has podido mirar y el orden en que lo arreglarías.

## Reglas

- Si encuentras un secreto, di dónde está pero **no lo copies** en la respuesta. Hay que cambiarlo, no basta con borrarlo del código.
- Una lista de cincuenta avisos genéricos no ayuda a nadie. Mejor cinco reales.
- No digas que una aplicación «es segura»: di qué has revisado y qué has encontrado.

---

Versión para copiar y pegar en ChatGPT, Gemini o Claude: [Auditoría de seguridad de código (OWASP Top 10)](https://ia-skills.com/skills/auditoria-de-seguridad-de-codigo-owasp-top-10)
