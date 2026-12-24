# Repackages the official prebuilt Linux tarball (self-contained .NET app);
# nothing is compiled.
%global debug_package %{nil}
%global __strip /bin/true
%global _build_id_links none

%global appdir /opt/filee

# The bundled .NET runtime and native libs are private to the app: don't
# advertise them, and don't require them from the system. lttng-ust is only
# used by the optional .NET tracing provider, and Fedora ships a newer soname.
%global __provides_exclude_from ^%{appdir}/.*$
%global __requires_exclude ^(liblttng-ust\\.so\\.0|libmscordaccore\\.so)

Name:           filee
Version:        2.8.0
Release:        1%{?dist}
Summary:        Offline drag-and-drop file converter

License:        MIT
URL:            https://github.com/KnifeLemon/Filee
Source0:        %{url}/releases/download/v%{version}/Filee-%{version}-linux-x64.tar.gz
Source1:        com.filee.app.desktop

ExclusiveArch:  x86_64
BuildRequires:  desktop-file-utils

# Loaded at runtime by .NET and Avalonia (dlopen), so RPM can't see them.
Requires:       ca-certificates
Requires:       tzdata
Requires:       libicu
Requires:       openssl-libs
Requires:       krb5-libs
Requires:       zlib-ng-compat
Requires:       fontconfig
Requires:       freetype
Requires:       libX11
Requires:       libICE
Requires:       libSM
Requires:       libXi
Requires:       libXrandr
Requires:       libXtst
Requires:       libXt
Requires:       libxkbcommon
Recommends:     google-noto-sans-cjk-fonts

%description
Filee converts files between 263 formats offline, by drag and drop: images,
PDF, Word, Excel, PowerPoint, HWP/HWPX, video, audio, e-books and archives.
Nothing is uploaded and no Office suite is needed.

This package repacks the official upstream Linux build under %{appdir}.
Updates come through dnf: the app only notifies about new releases.

The GNOME Shell extension "Filee donut at the cursor" (drag gestures on
GNOME Wayland) is installed system-wide and has to be enabled in Extensions.

%prep
%setup -q -n Filee-%{version}-linux-x64
# Without this marker the app keeps its data in the user profile instead of
# next to the (read-only) executable.
rm -f filee.portable
# Per-user installer scripts; dnf replaces them.
rm -f install.sh uninstall.sh

%install
mkdir -p %{buildroot}%{appdir}
cp -a . %{buildroot}%{appdir}/

mkdir -p %{buildroot}%{_bindir}
ln -s %{appdir}/filee-cli %{buildroot}%{_bindir}/filee

mkdir -p %{buildroot}%{_datadir}/gnome-shell/extensions
mv %{buildroot}%{appdir}/gnome/filee-donut@filee.sh \
    %{buildroot}%{_datadir}/gnome-shell/extensions/
rmdir %{buildroot}%{appdir}/gnome

desktop-file-install --dir=%{buildroot}%{_datadir}/applications %{SOURCE1}
install -Dpm0644 filee.png \
    %{buildroot}%{_datadir}/icons/hicolor/512x512/apps/com.filee.app.png

%files
%license LICENSE THIRD-PARTY-NOTICES.md
%doc INSTALL.txt GNOME-WAYLAND.md
%{appdir}
%{_bindir}/filee
%{_datadir}/applications/com.filee.app.desktop
%{_datadir}/icons/hicolor/512x512/apps/com.filee.app.png
%{_datadir}/gnome-shell/extensions/filee-donut@filee.sh

%changelog
* Thu Dec 24 2026 copr-personal bot <noreply@github.com> - 2.8.0-1
- Update to 2.8.0

* Fri Dec 18 2026 copr-personal bot <noreply@github.com> - 2.7.0-1
- Update to 2.7.0

* Wed Dec 09 2026 copr-personal bot <noreply@github.com> - 2.6.0-1
- Update to 2.6.0

* Mon Dec 07 2026 C.N. <contact@kareylo.fr> - 2.5.0-1
- Initial package, repacking the upstream linux-x64 tarball
