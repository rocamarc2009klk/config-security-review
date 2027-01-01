# Paquetes de ciberseguridad para Claude

Seis paquetes con 61 skills de defensa para estudiantes, desarrolladores y equipos pequeños sin especialista en seguridad.

[![Tests](https://github.com/rocamarc2009klk/config-security-review/actions/workflows/test.yml/badge.svg)](https://github.com/rocamarc2009klk/config-security-review/actions/workflows/test.yml)

[Read in English](README.md)

> Proyecto en fase inicial, hecho con ayuda de Claude. No sustituye a una auditoría profesional.

## Ejemplo

Al revisar el ejemplo inseguro que incluye el proyecto, sale esto:

```text
[HIGH] Dockerfile:3 A secret appears to be written into the image.
  Fix: Pass it at run time, or use a build secret mount.
[HIGH] docker-compose.yml:5 Container has almost full control of the host.
  Fix: Remove privileged and add only the capabilities it needs.
[MEDIUM] Dockerfile:2 The final image appears to run as root.
  Fix: Create an unprivileged user and add a USER line.
[MEDIUM] docker-compose.yml:9 Database port is published on every network interface.
  Fix: Remove the port, or bind it to 127.0.0.1.
[LOW] Dockerfile:2 Base image has no fixed version.
  Fix: Use a specific version tag or a digest.
5 finding(s). No findings does not mean the project is secure.
```

¿Algo falla o da un falso aviso? [Cuéntalo en una issue](https://github.com/rocamarc2009klk/config-security-review/issues/new/choose).

## Paquetes

| Paquete | Skills | Para qué sirve |
| --- | --- | --- |
| `cybersecurity-pack` | 11 | Empieza por aquí. Revisa proyectos, analiza registros y correos, y ayuda en incidentes. |
| [`blue-team-pack`](packs/blue-team-pack/README.md) | 10 | Detectar, investigar y documentar incidentes. |
| [`secure-development-pack`](packs/secure-development-pack/README.md) | 10 | Diseñar, revisar y probar la seguridad de aplicaciones. |
| [`cloud-devops-pack`](packs/cloud-devops-pack/README.md) | 10 | Proteger la nube, los contenedores y las publicaciones. |
| [`personal-privacy-pack`](packs/personal-privacy-pack/README.md) | 10 | Proteger cuentas, dispositivos, compras y datos personales. |
| [`study-career-pack`](packs/study-career-pack/README.md) | 10 | Aprender ciberseguridad y preparar el primer empleo. |

## Skills del paquete inicial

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

Para instalar otro paquete, cambia su nombre en la segunda línea, por ejemplo `blue-team-pack@rocamarc-security`. Instala solo los que necesites.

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
