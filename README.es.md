# Config Security Review

Una skill de Claude que revisa los archivos de configuración de tu proyecto, explica los fallos de seguridad con palabras sencillas y propone cómo arreglarlos.

[Read in English](README.md)

> Proyecto en fase inicial. Detecta errores comunes y no sustituye a una auditoría profesional.

## Qué revisa

- **Dockerfile y Docker Compose:** contenedores con demasiados permisos, secretos en la imagen y bases de datos expuestas.
- **GitHub Actions:** inyección de comandos y permisos excesivos.
- **nginx y SSH:** cifrado obsoleto, listado de carpetas y acceso directo como root.
- **Secretos:** archivos `.env` fuera de `.gitignore`, claves de AWS, tokens de GitHub y claves privadas.

El programa solo lee archivos, no se conecta a internet y nunca muestra los secretos que encuentra. Si lo usas con Claude, Claude también lee los archivos que revisa, así que quita antes los secretos reales.

## Instalación en Claude Code

Descarga el repositorio, abre una terminal en su carpeta y ejecuta:

```bash
mkdir -p ~/.claude/skills
cp -r skills/config-security-review ~/.claude/skills/
```

Después pide: *"Revisa la seguridad de la configuración de este proyecto"*.

## Uso sin Claude

Necesitas Python 3.9 o posterior.

```bash
python3 skills/config-security-review/scripts/check.py examples/insecure
```

Ese ejemplo es inseguro a propósito. Cambia la ruta por la de tu proyecto.

## Limitaciones

Busca patrones línea a línea, así que puede pasar por alto problemas o dar falsos avisos. No revisa dependencias, código de la aplicación ni el historial de Git.

## Licencia

[MIT](LICENSE)
