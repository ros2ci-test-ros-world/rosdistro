# bloom as a Python package for RHEL. A build writes a ROS package's spec
# file with it, from the package.xml. The distribution has no package of
# it and bloom's repository has no spec of its own, so this one is kept
# here, beside tools.yaml, which names it.

Name:           python3-bloom
Version:        0.14.4
Release:        1%{?dist}
Summary:        Bloom is a release automation tool

License:        BSD
URL:            http://www.ros.org/wiki/bloom
Source0:        https://github.com/ros-infrastructure/bloom/archive/%{version}/bloom-%{version}.tar.gz

BuildArch:      noarch

BuildRequires:  python3-devel
BuildRequires:  python3-setuptools

# Stated here and not taken from the project's own list, which also names
# vcstools: only the commands that make a release use it, and the
# distribution has no package of it.
%{?python_disable_dependency_generator}
Requires:       python3-catkin_pkg >= 0.4.3
Requires:       python3-dateutil
Requires:       python3-empy
Requires:       python3-packaging
Requires:       python3-pyyaml
Requires:       python3-rosdep >= 0.15.0
Requires:       python3-rosdistro >= 0.8.0
Requires:       python3-setuptools
Requires:       python3-tomli-w

%description
Bloom provides tools for releasing software on top of a git repository
and leverages tools and patterns from git-buildpackage. Additionally,
bloom leverages meta and build information from catkin to automate
release branching and the generation of platform specific source
packages.


%prep
%autosetup -p1 -n python-bloom-%{version}


%build
%py3_build


%install
%py3_install


%files
%license LICENSE.txt
%{python3_sitelib}/bloom/
%{python3_sitelib}/bloom-%{version}-py%{python3_version}.egg-info/
%{_bindir}/bloom-*
%{_bindir}/git-bloom-*
