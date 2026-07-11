# US NIKO

US NIKO es una distribución de teclado basada en English (US), diseñada para usuarios hispanohablantes que programan.

Conserva la ubicación habitual de las teclas del teclado estadounidense y permite escribir caracteres del español y símbolos tipográficos mediante AltGr derecho.

## Identificación

* Layout XKB: `usniko`
* Variante: `basic`
* Nombre visible: `US NIKO`
* Abreviatura: `NK`
* Base: `us(basic)`
* Tercer nivel: AltGr derecho

## Combinaciones principales

| Combinación       | Resultado           |
| ----------------- | ------------------- |
| AltGr + A         | á                   |
| AltGr + E         | é                   |
| AltGr + I         | í                   |
| AltGr + O         | ó                   |
| AltGr + U         | ú                   |
| AltGr + N         | ñ                   |
| AltGr + /         | ¿                   |
| AltGr + 1         | ¡                   |
| AltGr + .         | …                   |
| AltGr + -         | —                   |
| AltGr + '         | acento agudo muerto |
| AltGr + Shift + ' | diéresis muerta     |

Para obtener letras mayúsculas se agrega Shift.

## Compatibilidad validada

* Fedora Linux 44
* KDE Plasma
* Wayland
* X11
* XKB
* `xkeyboard-config` 2.47

## Instalación desde el RPM

```bash
sudo dnf install ./us-niko-1.0-4.fc44.noarch.rpm
```

Después de instalar, selecciona US NIKO desde:

```text
Configuración del sistema → Teclado → Distribuciones
```

## Desinstalación

Antes de desinstalar, selecciona temporalmente otro layout, por ejemplo English (US).

```bash
sudo dnf remove us-niko
```

## Construcción del RPM en Fedora

Instala las herramientas:

```bash
sudo dnf install rpm-build rpmdevtools
rpmdev-setuptree
```

Desde la raíz del repositorio, prepara el directorio fuente:

```bash
rm -rf /tmp/us-niko-1.0
mkdir -p /tmp/us-niko-1.0

cp -a LICENSE README.md scripts symbols /tmp/us-niko-1.0/
```

Genera el archivo fuente:

```bash
tar -C /tmp -czf ~/rpmbuild/SOURCES/us-niko-1.0.tar.gz us-niko-1.0
```

Copia el archivo SPEC:

```bash
cp packaging/fedora/us-niko.spec ~/rpmbuild/SPECS/
```

Construye el paquete:

```bash
rpmbuild -ba ~/rpmbuild/SPECS/us-niko.spec
```

El RPM binario se genera normalmente en:

```text
~/rpmbuild/RPMS/noarch/
```

## Resistencia a actualizaciones

El RPM incorpora triggers asociados al paquete `xkeyboard-config`.

Cuando Fedora instala, actualiza o reinstala `xkeyboard-config`, US NIKO vuelve a registrar automáticamente el layout después de que las reglas XKB hayan sido reemplazadas.

El proceso es idempotente y no agrega entradas duplicadas.

## Verificación

```bash
rpm -q us-niko
rpm -V us-niko
```

```bash
xkbcli compile-keymap \
    --layout usniko \
    --variant basic \
    >/dev/null \
&& echo "US NIKO: compilación correcta"
```

## Nota sobre `xkeyboard-config`

US NIKO modifica los archivos de reglas de `xkeyboard-config` para aparecer en los selectores gráficos de distribuciones.

Por esta razón:

```bash
rpm -V xkeyboard-config
```

puede informar cambios en:

```text
base.lst
base.xml
evdev.lst
evdev.xml
```

Los cambios de tamaño, suma de comprobación y fecha son esperados.

## Estructura del repositorio

```text
.
├── LICENSE
├── README.md
├── CHANGELOG.md
├── packaging
│   └── fedora
│       └── us-niko.spec
├── scripts
│   ├── us-niko-register
│   └── us-niko-unregister
└── symbols
    └── usniko
```

## Licencia

US NIKO se distribuye bajo la licencia MIT.
