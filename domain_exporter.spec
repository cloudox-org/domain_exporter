%global debug_package %{nil}
%global user prometheus
%global group prometheus

Name: domain_exporter
Version: 1.25.0
Release: 2%{?dist}
Summary: Prometheus exporter for domain expiration time metrics
License: MIT
URL:     https://github.com/caarlos0/domain_exporter

Source0: https://github.com/caarlos0/domain_exporter/releases/download/v%{version}/%{name}_%{version}_linux_amd64.tar.gz
Source1: %{name}.unit
Source2: %{name}.default

%{?systemd_requires}
Requires(pre): shadow-utils

%description
Exports the expiration time of your domains as Prometheus metrics.

%prep
%setup -q -D -c %{name}_%{version}_linux_amd64

%build
/bin/true

%install
mkdir -vp %{buildroot}%{_sharedstatedir}/prometheus
install -D -m 755 %{name} %{buildroot}%{_bindir}/%{name}
install -D -m 644 %{SOURCE2} %{buildroot}%{_sysconfdir}/default/%{name}
install -D -m 644 %{SOURCE1} %{buildroot}%{_unitdir}/%{name}.service

%pre
getent group prometheus >/dev/null || groupadd -r prometheus
getent passwd prometheus >/dev/null || \
useradd -r -g prometheus -d %{_sharedstatedir}/prometheus -s /sbin/nologin -c "Prometheus services" prometheus
exit 0

%post
%systemd_post %{name}.service

%preun
%systemd_preun %{name}.service

%postun
%systemd_postun %{name}.service

%files
%defattr(-,root,root,-)
%{_bindir}/%{name}
%config(noreplace) %{_sysconfdir}/default/%{name}
%dir %attr(755, %{user}, %{group}) %{_sharedstatedir}/prometheus
%{_unitdir}/%{name}.service

%changelog
* Sat Nov 28 2026 Ivan Garcia <igarcia@cloudox.org> - 1.25.0-2
- Publish RPMs as GitHub release assets instead of copying them over SSH
- Fix spec typos and normalize summary/changelog
* Tue Mar 31 2026 Ivan Garcia <igarcia@cloudox.org> - 1.25.0-1
- Initial packaging for the 1.25.0 branch
