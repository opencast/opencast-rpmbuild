%global _enable_debug_package 0
%global debug_package %{nil}
%global __os_install_post %{nil}

%global plugin_name analysis-icu

Name:          opensearch-plugin-%{plugin_name}
Summary:       OpenSearch ICU analysis plugin
Version:       3.10.1
Release:       1%{?dist}
License:       Apache-2.0

Source0:       https://artifacts.opensearch.org/releases/plugins/%{plugin_name}/%{version}/%{plugin_name}-%{version}.zip
URL:           https://github.com/opensearch-project/OpenSearch/tree/main/plugins
BuildRoot:     %{_tmppath}/%{name}-root

BuildArch:     noarch

BuildRequires: unzip
Requires:      opensearch = %{version}


%description
The ICU Analysis plugin integrates the Lucene ICU module into OpenSearch, adding extended Unicode support using the
ICU libraries, including better analysis of Asian languages, Unicode normalization, Unicode-aware case folding,
collation support, and transliteration.


%prep
unzip -o %{SOURCE0}


%build


%install
rm -rf %{buildroot}

install -p -d -m 0755 %{buildroot}%{_datadir}/opensearch/plugins/%{plugin_name}
install -p -m 0644 *.jar *.properties %{buildroot}%{_datadir}/opensearch/plugins/%{plugin_name}/

%clean
rm -rf %{buildroot}


%files
%defattr(-,root,root,-)
%doc NOTICE.txt
%license LICENSE.txt
%{_datadir}/opensearch/plugins/%{plugin_name}


%changelog
* Thu Dec 03 2026 Lars Kiesow <lkiesow@uos.de> - 3.10.1-1
- Update to 3.10.1

* Wed Nov 18 2026 Lars Kiesow <lkiesow@uos.de> - 3.10.0-1
- Update to 3.10.0

* Sun Nov 01 2026 Lars Kiesow <lkiesow@uos.de> - 3.9.0-1
- Update to 3.9.0 (required by Opencast 21)

* Tue Jun 24 2025 Lars Kiesow <lkiesow@uos.de> - 1.3.20-1
- Update to 1.3.20

* Sun Nov 17 2024 Lars Kiesow <lkiesow@uos.de> - 1.3.17-1
- Initial build

