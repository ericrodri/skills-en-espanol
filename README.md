# Skills en español

20 skills para Claude Code, Codex, Cursor y otros agentes que leen `SKILL.md`, **escritas en español desde el principio**, no traducidas. Conocen el IVA y la retención, el CENDOJ, los descansos entre turnos y los calcos del inglés que delatan un texto.

Las mantiene [ia-skills.com](https://ia-skills.com), una biblioteca de prompts y skills en español organizada por profesión.

## Instalar

Todas, o solo las que elijas:

```bash
npx skills add ericrodri/skills-en-espanol
```

Una en concreto:

```bash
npx skills add ericrodri/skills-en-espanol --skill revisar-contrato
```

Como plugin de Claude Code:

```
/plugin marketplace add ericrodri/skills-en-espanol
/plugin install skills-en-espanol@ia-skills
```

A mano: copia la carpeta de la skill en `~/.claude/skills/` o en la carpeta de skills de tu agente.

Después, pide las cosas con normalidad («revísame este contrato, soy la parte que presta el servicio») y el agente usará la que toque.

## Las skills

### Trabajo y documentos

| Skill | Qué hace |
|---|---|
| [`revisar-contrato`](skills/revisar-contrato/SKILL.md) | Riesgos cláusula a cláusula, lo que falta y redacción alternativa |
| [`presupuesto-para-cliente`](skills/presupuesto-para-cliente/SKILL.md) | De tus notas a un presupuesto con partidas, impuestos y condiciones |
| [`cuadrante-de-turnos`](skills/cuadrante-de-turnos/SKILL.md) | Hace el cuadrante y lo comprueba con un programa: descansos, horas y cobertura |
| [`desviaciones-presupuestarias`](skills/desviaciones-presupuestarias/SKILL.md) | Presupuesto contra real, sin inventar las causas |
| [`buscar-jurisprudencia`](skills/buscar-jurisprudencia/SKILL.md) | Sentencias reales, con enlace y comprobadas en la fuente oficial |
| [`corregir-examenes`](skills/corregir-examenes/SKILL.md) | Los mismos criterios para todos y un comentario por alumno |

### Escribir y decidir

| Skill | Qué hace |
|---|---|
| [`escribir-sin-tono-de-ia`](skills/escribir-sin-tono-de-ia/SKILL.md) | Textos que suenan a ti: fuera muletillas y calcos del inglés |
| [`critica-honesta`](skills/critica-honesta/SKILL.md) | Los fallos de tu idea por orden de gravedad, sin halagos |

### Programación y sistemas

| Skill | Qué hace |
|---|---|
| [`revisar-codigo`](skills/revisar-codigo/SKILL.md) | Fallos que se pueden dar, con el caso que los provoca |
| [`causa-raiz`](skills/causa-raiz/SKILL.md) | Encuentra por qué falla antes de tocar el código |
| [`auditar-seguridad`](skills/auditar-seguridad/SKILL.md) | OWASP Top 10 sobre tu proyecto, solo hallazgos confirmados |
| [`optimizar-sql`](skills/optimizar-sql/SKILL.md) | Lee el plan de ejecución y mide antes y después |
| [`documentacion-tecnica`](skills/documentacion-tecnica/SKILL.md) | README y API con ejemplos ejecutados |
| [`bash-explicado`](skills/bash-explicado/SKILL.md) | El comando, qué hace cada parte y cómo probarlo sin riesgo |
| [`playbook-ansible`](skills/playbook-ansible/SKILL.md) | Playbooks repetibles y un plan para probarlos |
| [`comprobar-skill`](skills/comprobar-skill/SKILL.md) | Analiza si una skill es segura antes de instalarla |

### Producto, diseño y web

| Skill | Qué hace |
|---|---|
| [`web-sin-aspecto-de-ia`](skills/web-sin-aspecto-de-ia/SKILL.md) | Páginas con personalidad y sin datos inventados |
| [`especificacion-de-producto`](skills/especificacion-de-producto/SKILL.md) | Un PRD corto, con lo que queda fuera y criterios que se pueden probar |
| [`auditoria-ux`](skills/auditoria-ux/SKILL.md) | Heurísticas de Nielsen y accesibilidad, con el arreglo concreto |
| [`canibalizacion-de-keywords`](skills/canibalizacion-de-keywords/SKILL.md) | Páginas que compiten entre sí, con datos de Search Console |

## Cómo están escritas

- **No inventan.** Si falta un dato, lo piden o dejan el hueco a la vista. Ninguna rellena con cifras, sentencias o testimonios de ejemplo.
- **Cuentan con código**, no de memoria, cuando hay números.
- **Dicen lo que no han podido comprobar.**
- **Piden permiso** antes de tocar algo que no se puede deshacer.

## Antes de instalar skills de nadie, tampoco estas

Una skill es texto que tu agente obedece con tus permisos. Estas son archivos de Markdown que puedes leer en unos minutos. La única que trae código es `cuadrante-de-turnos`: [un programa de Python](skills/cuadrante-de-turnos/scripts/comprobar_cuadrante.py) que solo lee los dos archivos que le pasas, no se conecta a internet y no escribe nada.

Para revisar las de otros tienes `comprobar-skill`.

## Límites

Las de contratos, jurisprudencia, turnos y seguridad ayudan a preparar el trabajo. No sustituyen a un abogado, a quien lleve lo laboral en tu empresa ni a una auditoría.

## Fallos y propuestas

Abre una [incidencia](https://github.com/ericrodri/skills-en-espanol/issues) con lo que pediste, lo que esperabas y lo que hizo el agente. Hay muchas más, por profesión, en [ia-skills.com/skills](https://ia-skills.com/skills).

## Licencia

[MIT](LICENSE). Úsalas, cámbialas y compártelas.
