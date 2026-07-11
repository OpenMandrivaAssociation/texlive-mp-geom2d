%global tl_name mp-geom2d
%global tl_revision 77019

Name:		texlive-%{tl_name}
Epoch:		1
Version:	1.4
Release:	%{tl_revision}.1
Summary:	Flat geometry with MetaPost
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/graphics/metapost/contrib/macros/mp-geom2d
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/mp-geom2d.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/mp-geom2d.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package was written with the aim of providing MetaPost macros for
creating a geometry figure that closely matches an imperative
description: Let A be the point with coordinates (2,3). Let B be the
point with coordinates (4,5). Draw the line (A, B). ...

