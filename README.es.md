# Paquete de ciberseguridad para Claude

Once skills de defensa para estudiantes, desarrolladores y equipos pequeños sin especialista en seguridad.

[Read in English](README.md)

> Proyecto en fase inicial, hecho con ayuda de Claude. No sustituye a una auditoría profesional.

## Skills

| Skill | Qué hace | Incluye programa |
| --- | --- | --- |
| `config-security-review` | Busca ajustes peligrosos en Docker, GitHub Actions, nginx, SSH y archivos `.env` | Sí |
| `secure-code-review` | Revisa el código de una aplicación y muestra cómo corregirlo | No |
| `dependency-review` | Decide qué paquetes vulnerables actualizar primero | No |
| `http-headers-review` | Revisa las cabeceras de seguridad y las cookies de una web | Sí |
| `linux-hardening` | Prepara mejoras seguras para un equipo Linux | No |
| `threat-modeling` | Encuentra riesgos en el diseño de un sistema | No |
| `log-triage` | Busca señales de ataque en registros de SSH y web | Sí |
| `phishing-analysis` | Examina un correo sospechoso sin abrir sus enlaces | Sí |
| `incident-response` | Guía los primeros pasos tras un incidente | No |
| `secret-leak-response` | Ayuda cuando se publica una clave o contraseña por error | No |
| `security-study-coach` | Planes, tests y pistas para aprender ciberseguridad | No |

Las instrucciones están en inglés, pero Claude te responde en tu idioma.

## Instalación en Claude Code

```
/plugin marketplace add rocamarc2009klk/config-security-review
/plugin install cybersecurity-pack@rocamarc-security
```

Después pide lo que necesites:

- *"Revisa la seguridad de la configuración de este proyecto"*
- *"¿Han atacado mi servidor? Aquí tienes el auth.log"*
- *"¿Este correo es phishing?"*
- *"Estoy atascado en un nivel de Bandit. Dame una pista, no la respuesta"*

## Privacidad

Los programas no se conectan a internet. Aun así, al usar una skill, Claude lee los archivos con los que trabaja, así que quita las contraseñas, claves y datos personales que no hagan falta.

## Limitaciones

Los programas buscan patrones conocidos, así que pueden pasar por alto problemas o dar falsos avisos. Usa las skills solo con sistemas y archivos tuyos o que tengas permiso para revisar.

## Licencia

[MIT](LICENSE)
