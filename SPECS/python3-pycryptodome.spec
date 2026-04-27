Name:           python3-pycryptodome
Version:        3.23.0
Release:        1%{?dist}
Summary:        A set of cryptographic primitives for Python
Summary(ru):    Набор криптографических примитивов для Python
License:        BSD-2-Clause AND CC0-1.0
URL:            http://www.pycryptodome.org/

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

Source0:        https://files.pythonhosted.org/packages/8e/a6/8452177684d5e906854776276ddd34eca30d1b1e15aa1ee9cefc289a33f5/pycryptodome-3.23.0.tar.gz

BuildRequires:  python3-devel
BuildRequires:  python3-setuptools
BuildRequires:  python3-tools

Requires:       python3

Provides:       python3-pycrypto
Obsoletes:      python3-pycrypto

%description
PyCryptodome is a self-contained Python cryptographic library that provides a broad set of
cryptographic primitives and recipes. It is a fork of PyCrypto and is largely compatible with it,
while including many improvements and security fixes.

%description -l ru
PyCryptodome — самодостаточная криптографическая библиотека Python, предоставляющая набор
криптографических примитивов и «рецептов». Это форк PyCrypto, в целом совместимый с ним, но
содержащий множество улучшений и исправлений (в том числе связанных с безопасностью).

%prep
%autosetup -p1 -n pycryptodome-%{version}

%build
%py3_build

%install
%py3_install

%check
python3 setup.py test

%files
%defattr(-,root,root,-)
%{python3_sitelib}/*

%changelog
* Sun Jan 11 2026 NiceOS Team <niceos@ncsgp.ru> - 3.23.0-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
