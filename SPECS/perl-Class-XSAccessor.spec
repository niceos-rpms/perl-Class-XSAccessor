Name:           perl-Class-XSAccessor
Version:        1.19
Release:        1%{?dist}
Summary:        Fast XS accessors without run-time compilation
Summary(ru):    Быстрые XS-аксессоры без компиляции в рантайме
License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            https://metacpan.org/release/Class-XSAccessor
Source0:        https://cpan.metacpan.org/authors/id/S/SM/SMUELLER/Class-XSAccessor-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

# RU: Не тянуть приватный модуль (внутренности/реализация), который не должен превращаться в обязательную зависимость пакета.
# EN: Do not pull in a private/internal module that should not become a hard package dependency.
%global         __requires_exclude %{?__requires_exclude:%__requires_exclude|}perl\\(Class::XSAccessor::Heavy\\)

# RU: Инструменты Perl для сборки XS-модуля.
# EN: Perl toolchain for building an XS module.
BuildRequires:  perl
BuildRequires:  perl-devel
BuildRequires:  perl(Config)
BuildRequires:  perl(ExtUtils::MakeMaker) >= 6.76

# RU: Зависимости модуля (сборка/выполнение).
# EN: Module dependencies (build/runtime).
BuildRequires:  perl(Carp)
BuildRequires:  perl(strict)
BuildRequires:  perl(warnings)
BuildRequires:  perl(XSLoader)

# RU: Тестовый набор.
# EN: Test suite.
BuildRequires:  perl(constant)
BuildRequires:  perl(Data::Dumper)
BuildRequires:  perl(Test::Harness)
BuildRequires:  perl(Test::More)
BuildRequires:  perl(threads)
BuildRequires:  perl(Time::HiRes)

%description
Class::XSAccessor implements fast XS-based accessors and optional predicates
(e.g. has_foo()) for hash-based objects; Class::XSAccessor::Array provides the
same interface for array-based objects.

%description -l ru
Class::XSAccessor реализует быстрые аксессоры чтения/записи (read/write/read-write)
на XS, то есть без генерации и компиляции кода в рантайме. Дополнительно модуль
может генерировать предикаты вида has_foo(), которые позволяют проверить, определён
ли атрибут foo в объекте.

Модуль работает с объектами, реализованными как обычные хеши. Для объектов на
основе массивов есть совместимый интерфейс в Class::XSAccessor::Array.

%package        tests
Summary:        Tests for %{name}
Summary(ru):    Тесты для %{name}
BuildArch:      noarch
Requires:       %{name} = %{?epoch:%{epoch}:}%{version}-%{release}
Requires:       perl(Test::Harness)

%description -n %{name}-tests
Tests shipped with %{name}. Execute them with:
"%{_libexecdir}/%{name}/test".

%description -l ru -n %{name}-tests
Набор тестов из %{name}. Запуск:
"%{_libexecdir}/%{name}/test".

%prep
%autosetup -n Class-XSAccessor-%{version}

# RU: Приводим perl-тесты к корректному shebang и делаем их исполняемыми.
# EN: Fix perl test shebangs and make them executable.
for F in t/*.t; do
    %{__perl} -i -MConfig -ple \
        'print $Config{startperl} if $. == 1 && !s{\A#!.*perl\b}{$Config{startperl}}' "$F"
    chmod 0755 "$F"
done

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    OPTIMIZE="%{optflags}" \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1

%make_build

%install
%make_install

%perl_process_packlist
%perl_gen_filelist

%{_fixperms} %{buildroot}

# RU: Устанавливаем тесты в libexec для опционального запуска после установки.
# EN: Install tests into libexec for optional execution post-install.
install -d %{buildroot}%{_libexecdir}/%{name}
cp -a t %{buildroot}%{_libexecdir}/%{name}/t

cat > %{buildroot}%{_libexecdir}/%{name}/test <<'EOF'
#!/bin/sh
cd %{_libexecdir}/%{name} || exit 1
exec prove -I . -j "$(getconf _NPROCESSORS_ONLN 2>/dev/null || echo 1)" t
EOF
chmod 0755 %{buildroot}%{_libexecdir}/%{name}/test

%check
%make_build test

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files  -f %{name}.files
%doc Changes README

%files -n %{name}-tests
%{_libexecdir}/%{name}

%changelog
* Fri Jan 16 2026 NiceOS Team <niceos@ncsgp.ru> - 1.19-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
