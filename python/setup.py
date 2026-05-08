#!/usr/bin/env python3
#
# setup.py - Builds and installs the TRE Python language bindings
#
# Copyright (c) 2009 Ville Laurikari <ville@laurikari.net>
# Copyright (c) 2026 Dag-Erling Smørgrav <des@des.dev>
#

from setuptools import setup, Extension
import sys

package = "tre".lower()
data_files = []
cflags = "-g -O2 -Wall -Wextra".split()
include_dirs = ["../include"]
library_dirs = ["../lib/.libs"]
libraries = ["tre"]

if sys.platform == "win32":
    data_files = ["../win32/Release/tre.dll"]
    libraries = ["../win32/Release/tre"]

setup(name = package,
      version = "0.9.0",
      description = "Python module for TRE",
      author = "Ville Laurikari",
      author_email = "ville@laurikari.net",
      license = "2-clause BSD",
      url = "https://laurikari.net/tre",
      data_files = data_files,
      ext_modules = [Extension(package,
                               sources = ["tre-python.c"],
                               extra_compile_args = cflags,
                               define_macros = [("TRE_MODULE", f'"{package}"')],
                               include_dirs = include_dirs,
                               library_dirs = library_dirs,
                               libraries = libraries
                               ),
                     ],
      )
