Name:		python-cucumber-expressions
Version:	20.2.0
Release:	1
Source0:	https://files.pythonhosted.org/packages/source/c/cucumber-expressions/cucumber_expressions-%{version}.tar.gz
Summary:	Cucumber Expressions - a simpler alternative to Regular Expressions
URL:		https://pypi.org/project/cucumber-expressions/
License:	MIT
Group:		Development/Python
BuildRequires:	python
BuildRequires:  python%{pyver}dist(pip)
BuildRequires:  python%{pyver}dist(uv-build)
BuildSystem:	python
BuildArch:	noarch

%description
Cucumber Expressions - a simpler alternative to Regular Expressions

%files
%{py_sitedir}/cucumber_expressions
%{py_sitedir}/cucumber_expressions-*.*-info
