Name:           gi-docgen
Version:        2025.3
Release:        1%{?dist}
Summary:        Documentation generator for GObject Introspection libraries
Summary(ru):    Генератор документации для библиотек GObject Introspection

License:        Apache-2.0 OR GPL-3.0-or-later
URL:            https://gitlab.gnome.org/GNOME/gi-docgen
Source0:        https://files.pythonhosted.org/packages/source/g/gi-docgen/gi_docgen-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  python3-devel
BuildRequires:  python3-pip
BuildRequires:  python3-wheel
BuildRequires:  python3-setuptools
BuildRequires:  python3-Markdown
BuildRequires:  python3-packaging
BuildRequires:  python3-Pygments
BuildRequires:  python3-typogrify
# RU: Опционально для генерации графов/диаграмм; оставлено выключенным как в исходнике.
# EN: Optional for graph/diagram generation; kept disabled as in the original spec.
# BuildRequires:  graphviz

Requires:       python3-Markdown >= 3.6
Requires:       python3-packaging >= 24.1
Requires:       python3-Pygments >= 2.18.0
Requires:       python3-typogrify >= 2.0.7

%description
GI-DocGen is a documentation generator for libraries exposing GObject Introspection
data. It can produce HTML and Devhelp documentation from source code comments and
API metadata, providing an удобный workflow for documenting developer-facing APIs.

%description -l ru
gi-docgen — инструмент для генерации документации для библиотек с данными GObject
Introspection. Он позволяет создавать документацию (например, HTML и Devhelp) на
основе комментариев в исходном коде и метаданных API, упрощая документирование для
разработчиков.

%prep
%autosetup -n gi_docgen-%{version}

# RU: Устраняем предупреждение от Graphviz (без изменения логики выполнения).
# EN: Silence a Graphviz-related warning (without changing runtime logic).
sed -i '/if err:/s/err/proc.returncode/' gidocgen/utils.py

%build
# RU: Сборка wheel-пакета для последующей офлайновой установки.
# EN: Build a wheel for subsequent offline installation.
%{python3} -m pip wheel -w dist --no-build-isolation --no-deps --no-cache-dir $PWD

%install
# RU: Установка из локально собранного wheel в корень сборки.
# EN: Install from the locally built wheel into the build root.
%{python3} -m pip install --no-index --find-links=dist --no-cache-dir --no-user --root=%{buildroot} gi-docgen
if [ -d "%{buildroot}%{python3_sitelib}" ]; then
  find "%{buildroot}%{python3_sitelib}" -type f -name '*.pyc' -delete || :
  find "%{buildroot}%{python3_sitelib}" -type d -name '__pycache__' -prune -exec rm -rf {} + || :
fi

%files
%{_bindir}/gi-docgen
%{python3_sitelib}/*
%{_mandir}/man1/gi-docgen.1.gz
%{_datadir}/pkgconfig/gi-docgen.pc

%changelog
* Fri Jan 09 2026 NiceOS Team <niceos@ncsgp.ru> - 2025.3-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
