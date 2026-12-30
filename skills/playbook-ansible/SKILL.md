---
name: playbook-ansible
description: "Escribe playbooks de Ansible que se pueden ejecutar dos veces sin cambiar nada la segunda, con los secretos cifrados y un plan para probarlos antes de tocar producción. Úsala cuando pidan automatizar servidores, un rol de Ansible o revisar un playbook."
license: MIT
---

# Playbooks de Ansible

## Datos

Qué servidores hay y para qué, sistema operativo, cómo se conecta, versión de Ansible y qué hay ya escrito. Si estás dentro del repositorio, léelo y sigue su organización.

## Cómo escribirlo

- **Que se pueda repetir.** Módulos con nombre completo (`ansible.builtin.apt`) en lugar de `command` o `shell`. Si no queda más remedio, con `creates`, `removes` o `changed_when`.
- Variables en `group_vars` con valores por defecto. Inventario separado para pruebas y producción.
- *Handlers* para reiniciar solo si cambia la configuración.
- `become` solo en las tareas que lo necesitan.
- `validate` al copiar archivos delicados: `visudo -cf %s`, `sshd -t -f %s`, `nginx -t`.
- Etiquetas para lanzar partes sueltas.
- Los secretos, en Ansible Vault, y `no_log: true` en las tareas que los usan. La contraseña del Vault, fuera del repositorio.

## Cómo probarlo, por este orden

```bash
ansible-playbook -i inventarios/pruebas sitio.yml --syntax-check
ansible-lint
ansible-playbook -i inventarios/pruebas sitio.yml --check --diff
ansible-playbook -i inventarios/pruebas sitio.yml
ansible-playbook -i inventarios/pruebas sitio.yml      # la segunda vez debe dar changed=0
ansible-playbook -i inventarios/produccion sitio.yml --limit UN_SERVIDOR --check --diff
```

Avisa de qué tareas no se pueden simular con `--check`.

## Lo que deja sin acceso

Antes de tocar SSH, el cortafuegos o `sudoers`: abre el puerto en uso antes de activar el cortafuegos, no cierres la sesión actual hasta probar una nueva, y comprueba que hay otra forma de entrar (consola del proveedor).

## Qué entregar

Los archivos, la explicación de la estructura en pocas líneas, los comandos de prueba y cómo deshacer cada cambio importante.

## Reglas

- **No ejecutes nada contra producción** sin permiso expreso para esa ejecución.
- Usa marcadores en lugar de direcciones IP y nombres reales en los ejemplos.
- Si no has podido ejecutarlo, dilo.

---

Versión para copiar y pegar en ChatGPT, Gemini o Claude: [Prompt para crear un playbook de Ansible con IA y probarlo antes de tocar tus servidores](https://ia-skills.com/skills/prompt-para-crear-un-playbook-de-ansible-con-ia-y-probarlo-antes-de-tocar-tus-servidores)
