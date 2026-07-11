# Historial de cambios

## 1.0-4 — 2026-07-11

- Añadida recuperación automática después de instalar, actualizar o
  reinstalar `xkeyboard-config`.
- Incorporados los triggers RPM `%triggerin` y `%triggerpostun`.
- Validada la recuperación automática en Fedora 44.
- Conservada la detección dinámica de enlaces simbólicos y enlaces duros.
- Validado el registro en KDE Plasma, Wayland y X11.

## 1.0-3 — 2026-07-11

- Añadido un transaction file trigger experimental.
- La prueba en Fedora 44 demostró que no restauraba el registro.
- Versión reemplazada por 1.0-4.

## 1.0-2 — 2026-07-11

- Añadida detección de archivos equivalentes mediante `readlink`.
- Evitado el procesamiento duplicado de `xorg.lst`.
- Mejorados los mensajes de instalación y desinstalación.

## 1.0-1 — 2026-07-11

- Primera versión empaquetada como RPM.
- Añadido el layout XKB `usniko`.
- Añadidos scripts de registro y desregistro.
- Validada la instalación, desinstalación y reinstalación.
