Name:           dragonfly-reverb
Version:        3.2.10
Release:        1%{?dist}
Summary:        Reverb effect plugin bundle
Requires:       %{name}-standalone%{?_isa} = %{version}-%{release}
Requires:       %{name}-lv2%{?_isa} = %{version}-%{release}
Requires:       %{name}-vst%{?_isa} = %{version}-%{release}
Requires:       %{name}-vst3%{?_isa} = %{version}-%{release}
Requires:       %{name}-clap%{?_isa} = %{version}-%{release}

# Dragonfly is GPL-3.0-or-later; Freeverb is GPL-2.0-or-later; DPF/Pugl are
# ISC; KISS FFT and the VST2 wrapper are BSD-3-Clause; NanoVG is Zlib.
# The bundled font and format support code also carry the licenses below.
License:        GPL-3.0-or-later AND GPL-2.0-or-later AND MIT AND OFL-1.1 AND BSD-3-Clause AND Bitstream-Vera AND ISC AND CC0-1.0 AND Zlib AND MIT-Khronos-old AND (MIT OR Unlicense)
URL:            https://michaelwillis.github.io/dragonfly-reverb/
Source0:        https://github.com/michaelwillis/dragonfly-reverb/releases/download/%{version}/dragonfly-reverb-%{version}-src.tar.xz

BuildRequires:  pkgconfig(fftw3)
BuildRequires:  pkgconfig(gl)
BuildRequires:  pkgconfig(glu)
BuildRequires:  pkgconfig(jack)
BuildRequires:  pkgconfig(liblo)
BuildRequires:  pkgconfig(samplerate)
BuildRequires:  pkgconfig(x11)
BuildRequires:  pkgconfig(xext)
BuildRequires:  pkgconfig(xrandr)
BuildRequires:  desktop-file-utils
BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  make

%description
Dragonfly Reverb is a bundle of free audio reverb effects:
 * Early Reflections
   - stereo-to-stereo reverb
 * Hall Reverb
   - stereo-to-stereo reverb
 * Plate
   - mono-to-stereo reverb
 * Room Reverb
   - stereo-to-stereo reverb
Each plugin is available as a standalone JACK application, and as LV2,
VST, VST3, and CLAP plugins.

%package standalone
Summary: Reverb effect plugins - standalone applications

%description standalone
Standalone applications providing the Dragonfly Reverb effects: Early
Reflections, Hall Reverb, Plate, and Room. Use these programs to run the
effects outside of a digital audio workstation.

%package lv2
Summary: Reverb effect plugins - LV2 plugins

%description lv2
LV2 plugins providing the Dragonfly Reverb effects for use in LV2-capable audio
hosts and digital audio workstations.

%package vst
Summary: Reverb effect plugins - VST plugins

%description vst
VST (VST2) plugin libraries providing the Dragonfly Reverb effects for use in
digital audio workstations and hosts that support VST2.

%package vst3
Summary: Reverb effect plugins - VST3 plugins

%description vst3
VST3 plugin bundles providing the Dragonfly Reverb effects for use in modern
digital audio workstations that support the VST3 standard.

%package clap
Summary: Reverb effect plugins - CLAP plugins

%description clap
CLAP plugin binaries providing the Dragonfly Reverb effects for use in hosts
that support the CLAP plugin format.

%prep
%autosetup -C
chmod 0644 common/bitstream_vera_sans/COPYRIGHT.TXT docs/fonts/OFL.txt

%build
%make_build SKIP_STRIPPING=true all

%install
mkdir -p %{buildroot}%{_bindir}
mkdir -p %{buildroot}%{_libdir}/lv2
mkdir -p %{buildroot}%{_libdir}/vst3
mkdir -p %{buildroot}%{_libdir}/lxvst
mkdir -p %{buildroot}%{_libdir}/clap
mkdir -p %{buildroot}%{_datadir}/applications

# Generate minimal manpages from 'filename|description' entries.
# Use a line-oriented loop to preserve spaces in descriptions.
mkdir -p man
while IFS= read -r entry; do
  [ -z "$entry" ] && continue
  name=${entry%%|*}
  desc=${entry#*|}
  cat > man/${name}.1 <<EOF
.TH ${name} 1 "Jan 2026" "%{version}" "Dragonfly Reverb"
.SH NAME
${name} \- ${desc}
.SH DESCRIPTION
This standalone program provides the ${desc}.
For detailed documentation, see:
https://michaelwillis.github.io/dragonfly-reverb/manuals.html
.SH AUTHOR
Michael Willis (upstream); Packager: Erich Eickmeyer <erich@ericheickmeyer.com>
EOF
done <<'MAN_ENTRIES'
DragonflyEarlyReflections|stereo-to-stereo reverb (standalone GUI)
DragonflyHallReverb|stereo-to-stereo hall reverb (standalone GUI)
DragonflyPlateReverb|mono-to-stereo plate reverb (standalone GUI)
DragonflyRoomReverb|stereo-to-stereo room reverb (standalone GUI)
MAN_ENTRIES

# Install desktop launchers for the standalone applications.
cat > %{buildroot}%{_datadir}/applications/dragonfly-early-reflections.desktop <<'EOF'
[Desktop Entry]
Type=Application
Name=Dragonfly Early Reflections
Comment=Standalone stereo-to-stereo early reflections reverb
Exec=DragonflyEarlyReflections
TryExec=DragonflyEarlyReflections
Icon=audio-x-generic
Terminal=false
Categories=AudioVideo;Audio;
EOF
cat > %{buildroot}%{_datadir}/applications/dragonfly-hall-reverb.desktop <<'EOF'
[Desktop Entry]
Type=Application
Name=Dragonfly Hall Reverb
Comment=Standalone stereo-to-stereo hall reverb
Exec=DragonflyHallReverb
TryExec=DragonflyHallReverb
Icon=audio-x-generic
Terminal=false
Categories=AudioVideo;Audio;
EOF
cat > %{buildroot}%{_datadir}/applications/dragonfly-plate-reverb.desktop <<'EOF'
[Desktop Entry]
Type=Application
Name=Dragonfly Plate Reverb
Comment=Standalone mono-to-stereo plate reverb
Exec=DragonflyPlateReverb
TryExec=DragonflyPlateReverb
Icon=audio-x-generic
Terminal=false
Categories=AudioVideo;Audio;
EOF
cat > %{buildroot}%{_datadir}/applications/dragonfly-room-reverb.desktop <<'EOF'
[Desktop Entry]
Type=Application
Name=Dragonfly Room Reverb
Comment=Standalone stereo-to-stereo room reverb
Exec=DragonflyRoomReverb
TryExec=DragonflyRoomReverb
Icon=audio-x-generic
Terminal=false
Categories=AudioVideo;Audio;
EOF
desktop-file-validate %{buildroot}%{_datadir}/applications/dragonfly-*.desktop

# Move built binaries into the buildroot; tolerate missing files.
mv -f bin/DragonflyEarlyReflections %{buildroot}%{_bindir}/
mv -f bin/DragonflyHallReverb %{buildroot}%{_bindir}/
mv -f bin/DragonflyPlateReverb %{buildroot}%{_bindir}/
mv -f bin/DragonflyRoomReverb %{buildroot}%{_bindir}/
mv -f bin/Dragonfly*.lv2 %{buildroot}%{_libdir}/lv2/
mv -f bin/Dragonfly*-vst.so %{buildroot}%{_libdir}/lxvst/
mv -f bin/Dragonfly*.vst3 %{buildroot}%{_libdir}/vst3/
mv -f bin/Dragonfly*.clap %{buildroot}%{_libdir}/clap/

# Install manpages
mkdir -p %{buildroot}%{_mandir}/man1
cp -a man/*.1 %{buildroot}%{_mandir}/man1/

%files standalone
%{_bindir}/DragonflyEarlyReflections
%{_bindir}/DragonflyHallReverb
%{_bindir}/DragonflyPlateReverb
%{_bindir}/DragonflyRoomReverb
%{_datadir}/applications/dragonfly-*.desktop
%{_mandir}/man1/DragonflyEarlyReflections.1*
%{_mandir}/man1/DragonflyHallReverb.1*
%{_mandir}/man1/DragonflyPlateReverb.1*
%{_mandir}/man1/DragonflyRoomReverb.1*
%license LICENSE dpf/LICENSE common/freeverb/COPYING common/kiss_fft/COPYING.txt
%license dpf/dgl/src/nanovg/LICENSE.txt dpf/dgl/src/pugl-upstream/COPYING
%license dpf/dgl/src/pugl-upstream/LICENSES/ISC.txt dpf/dgl/src/pugl-upstream/LICENSES/MIT.txt dpf/dgl/src/pugl-upstream/LICENSES/CC0-1.0.txt
%license dpf/distrho/src/jackbridge/rtaudio/LICENSE dpf/distrho/src/jackbridge/rtmidi/LICENSE
%license common/bitstream_vera_sans/COPYRIGHT.TXT dpf/dgl/src/resources/LICENSE-DejaVuSans.ttf.txt docs/fonts/OFL.txt

%files lv2
%dir %{_libdir}/lv2
%{_libdir}/lv2/Dragonfly*.lv2
%doc README.md
%license LICENSE dpf/LICENSE common/freeverb/COPYING common/kiss_fft/COPYING.txt
%license dpf/dgl/src/nanovg/LICENSE.txt dpf/dgl/src/pugl-upstream/COPYING
%license dpf/dgl/src/pugl-upstream/LICENSES/ISC.txt dpf/dgl/src/pugl-upstream/LICENSES/MIT.txt dpf/dgl/src/pugl-upstream/LICENSES/CC0-1.0.txt
%license common/bitstream_vera_sans/COPYRIGHT.TXT dpf/dgl/src/resources/LICENSE-DejaVuSans.ttf.txt docs/fonts/OFL.txt

%files vst
%dir %{_libdir}/lxvst
%{_libdir}/lxvst/Dragonfly*-vst.so
%doc README.md
%license LICENSE dpf/LICENSE common/freeverb/COPYING common/kiss_fft/COPYING.txt
%license dpf/dgl/src/nanovg/LICENSE.txt dpf/dgl/src/pugl-upstream/COPYING
%license dpf/dgl/src/pugl-upstream/LICENSES/ISC.txt dpf/dgl/src/pugl-upstream/LICENSES/MIT.txt dpf/dgl/src/pugl-upstream/LICENSES/CC0-1.0.txt
%license common/bitstream_vera_sans/COPYRIGHT.TXT dpf/dgl/src/resources/LICENSE-DejaVuSans.ttf.txt docs/fonts/OFL.txt
%license dpf/distrho/src/xaymar-vst2/LICENSE

%files vst3
%dir %{_libdir}/vst3
%{_libdir}/vst3/Dragonfly*.vst3
%doc README.md
%license LICENSE dpf/LICENSE common/freeverb/COPYING common/kiss_fft/COPYING.txt
%license dpf/dgl/src/nanovg/LICENSE.txt dpf/dgl/src/pugl-upstream/COPYING
%license dpf/dgl/src/pugl-upstream/LICENSES/ISC.txt dpf/dgl/src/pugl-upstream/LICENSES/MIT.txt dpf/dgl/src/pugl-upstream/LICENSES/CC0-1.0.txt
%license common/bitstream_vera_sans/COPYRIGHT.TXT dpf/dgl/src/resources/LICENSE-DejaVuSans.ttf.txt docs/fonts/OFL.txt

%files clap
%dir %{_libdir}/clap
%{_libdir}/clap/Dragonfly*.clap
%doc README.md
%license LICENSE dpf/LICENSE common/freeverb/COPYING common/kiss_fft/COPYING.txt
%license dpf/dgl/src/nanovg/LICENSE.txt dpf/dgl/src/pugl-upstream/COPYING
%license dpf/dgl/src/pugl-upstream/LICENSES/ISC.txt dpf/dgl/src/pugl-upstream/LICENSES/MIT.txt dpf/dgl/src/pugl-upstream/LICENSES/CC0-1.0.txt
%license common/bitstream_vera_sans/COPYRIGHT.TXT dpf/dgl/src/resources/LICENSE-DejaVuSans.ttf.txt docs/fonts/OFL.txt

%changelog
* Fri Dec 11 2026 Erich Eickmeyer <erich@ericheickmeyer.com> - 3.2.10-1
- Initial package for Fedora
