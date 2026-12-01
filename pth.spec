#
# Conditional build:
%bcond_without	tests	# unit tests
%bcond_with	pthread	# additional pthread library (POSIX.1c threading API of GNU Pth)
#
Summary:	The GNU portable threads
Summary(pl.UTF-8):	Przenośne wątki GNU
Name:		pth
Version:	2.0.7
Release:	8
Epoch:		1
License:	LGPL
Group:		Libraries
Source0:	https://ftp.gnu.org/gnu/pth/%{name}-%{version}.tar.gz
# Source0-md5:	9cb4a25331a4c4db866a31cbe507c793
Patch0:		%{name}-nolibs.patch
Patch1:		%{name}-autoconf.patch
Patch2:		%{name}-configure-tests.patch
Patch3:		%{name}-test-exit.patch
URL:		https://www.gnu.org/software/pth/
BuildRequires:	autoconf >= 2.52
BuildRequires:	automake
BuildRequires:	libtool
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

# -fno-strict-aliasing" because mainly pth_mctx.c contains important
# and correct pointer casting constructs which are not acceptable
# in "strict aliasing" for GCC.
%define		specflags	-fno-strict-aliasing

%description
Pth is a very portable POSIX/ANSI-C based library for Unix platforms
which provides non-preemptive priority-based scheduling for multiple
threads of execution (aka `multithreading') inside event-driven
applications. All threads run in the same address space of the server
application, but each thread has its own individual program-counter,
run-time stack, signal mask and errno variable.

%description -l pl.UTF-8
pth jest bardzo przenośną biblioteką bazującą na POSIX/ANSI-C dla
platform uniksowych, bazujące na priorytetach dzielenie czasu bez
wywłaszczenia dla wielu wątków (czyli wielowątkowość) wewnątrz
aplikacji sterowanych zdarzeniami. Wszystkie wątki działają w tej
samej przestrzeni adresowej aplikacji serwera, ale każdy ma swój
własny licznik instrukcji, stos, maski sygnałów i zmienną errno.

%package devel
Summary:	Header files and development documentation for pth
Summary(pl.UTF-8):	Pliki nagłówkowe i dokumentacja do pth
Group:		Development/Libraries
Requires:	%{name}%{?_isa} = %{epoch}:%{version}-%{release}

%description devel
Header files and development documentation for pth.

%description devel -l pl.UTF-8
Pliki nagłówkowe i dokumentacja programisty do pth.

%package static
Summary:	Static version of the GNU portable threads library
Summary(pl.UTF-8):	Statyczna wersja biblioteki pth
Group:		Development/Libraries
Requires:	%{name}-devel%{?_isa} = %{epoch}:%{version}-%{release}

%description static
Static version of the GNU portable threads library.

%description static -l pl.UTF-8
Statyczna wersja biblioteki przenośnych wątków GNU.

%prep
%setup -q
%patch -P0 -p1
%patch -P1 -p1
%patch -P2 -p1
%patch -P3 -p1
# no aclocal call: aclocal.m4 contains only local macros, libtool.m4 is included from configure.in
cp -f /usr/share/automake/config.* %{_aclocaldir}/libtool.m4 .
%{__mv} aclocal.m4 local.m4

%build
%{__libtoolize}
%{__aclocal} -I.
%{__autoheader}
%{__autoconf}
%configure \
	%{?with_pthread:--enable-pthread} \
	--enable-optimize

%{__make} pth_p.h

%{__make}

%if %{with tests}
%{__make} test
%endif

%install
rm -rf $RPM_BUILD_ROOT

%{__make} -j1 install \
	DESTDIR=$RPM_BUILD_ROOT

%clean
rm -rf $RPM_BUILD_ROOT

%post	-p /sbin/ldconfig
%postun	-p /sbin/ldconfig

%files
%defattr(644,root,root,755)
# COPYING contains not only LGPL text
%doc ANNOUNCE AUTHORS COPYING ChangeLog HISTORY NEWS README SUPPORT TESTS THANKS USERS
%{_libdir}/libpth.so.*.*.*
%ghost %{_libdir}/libpth.so.20

%files devel
%defattr(644,root,root,755)
%doc HACKING
%attr(755,root,root) %{_bindir}/pth-config
%{_libdir}/libpth.so
%{_libdir}/libpth.la
%{_includedir}/pth.h
%{_aclocaldir}/pth.m4
%{_mandir}/man1/pth-config.1*
%{_mandir}/man3/pth.3*

%files static
%defattr(644,root,root,755)
%{_libdir}/libpth.a
