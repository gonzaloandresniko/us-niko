Name:           us-niko
Version:        1.0
Release:        4%{?dist}
Summary:        Distribución de teclado US para usuarios hispanohablantes

License:        MIT
URL:            https://github.com/gonzaloandresniko/us-niko
Source0:        %{name}-%{version}.tar.gz

BuildArch:      noarch

Requires:       bash
Requires:       coreutils
Requires:       grep
Requires:       python3
Requires:       sed
Requires:       xkeyboard-config

Requires(post): bash
Requires(post): coreutils
Requires(post): grep
Requires(post): python3
Requires(post): sed

Requires(preun): bash
Requires(preun): grep
Requires(preun): python3
Requires(preun): sed

%description
US NIKO es una distribución de teclado basada en English (US),
optimizada para usuarios hispanohablantes que programan.

Conserva la disposición US y permite ingresar vocales acentuadas,
la letra ñ, signos de apertura y símbolos tipográficos mediante
AltGr derecho.

%prep
%autosetup

%build
# El paquete contiene archivos XKB y scripts; no requiere compilación.

%install
rm -rf %{buildroot}

install -Dpm 0644 symbols/usniko \
    %{buildroot}%{_datadir}/X11/xkb/symbols/usniko

install -Dpm 0755 scripts/us-niko-register \
    %{buildroot}%{_libexecdir}/us-niko/us-niko-register

install -Dpm 0755 scripts/us-niko-unregister \
    %{buildroot}%{_libexecdir}/us-niko/us-niko-unregister

%post
%{_libexecdir}/us-niko/us-niko-register || :

%preun
if [ "$1" -eq 0 ]; then
    %{_libexecdir}/us-niko/us-niko-unregister || :
fi

# Restaura el registro cuando xkeyboard-config instala sus reglas nuevas.
%triggerin -- xkeyboard-config
if [ -x %{_libexecdir}/us-niko/us-niko-register ]; then
    %{_libexecdir}/us-niko/us-niko-register || :
fi

# En una actualización o reinstalación, vuelve a registrar US NIKO
# después de retirar la versión anterior de xkeyboard-config.
%triggerpostun -- xkeyboard-config
if [ -x %{_libexecdir}/us-niko/us-niko-register ]; then
    %{_libexecdir}/us-niko/us-niko-register || :
fi

%files
%license LICENSE
%doc README.md
%{_datadir}/X11/xkb/symbols/usniko
%dir %{_libexecdir}/us-niko
%{_libexecdir}/us-niko/us-niko-register
%{_libexecdir}/us-niko/us-niko-unregister

%changelog
* Sat Jul 11 2026 Gonzalo Reyes <gonzaloandresniko@gmail.com> - 1.0-4
- Sustituido el file trigger que no reaccionaba en Fedora 44.
- Añadidos triggers directos para el paquete xkeyboard-config.
- Añadida recuperación tras instalación, actualización y reinstalación.
- Conservado el registro idempotente y la detección de enlaces simbólicos.

* Sat Jul 11 2026 Gonzalo Reyes <gonzaloandresniko@gmail.com> - 1.0-3
- Añadida recuperación automática tras actualizaciones de xkeyboard-config.
- Incorporado transaction file trigger para las reglas XKB.
- Mantenido el registro idempotente y compatible con enlaces simbólicos.

* Sat Jul 11 2026 Gonzalo Reyes <gonzaloandresniko@gmail.com> - 1.0-2
- Evitado el procesamiento duplicado de archivos enlazados.
- Añadida detección dinámica de alias mediante readlink.
- Mejorados los mensajes de registro y desregistro.

* Sat Jul 11 2026 Gonzalo Reyes <gonzaloandresniko@gmail.com> - 1.0-1
- Primera versión de desarrollo de US NIKO.
- Añadido layout XKB basado en English US.
- Añadido acceso AltGr a caracteres españoles.
- Añadido registro para KDE Plasma, Wayland y X11.
