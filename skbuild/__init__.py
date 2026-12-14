"""
scikit-build is an improved build system generator for CPython C extensions.

This module provides the *glue* between the setuptools Python module and CMake.
The build backend is provided by scikit-build-core's setuptools plugin.
"""

from __future__ import annotations

import functools
from collections.abc import Callable
from typing import ParamSpec, TypeVar

from scikit_build_core.setuptools.wrapper import setup as _core_setup

from . import resources as _resources
from ._version import version as __version__

__author__ = "The scikit-build team"
__email__ = "scikit-build@googlegroups.com"


__all__ = ["__version__", "setup"]

_P = ParamSpec("_P")
_R = TypeVar("_R")


def _with_cmake_modules(func: Callable[_P, _R]) -> Callable[_P, _R]:
    @functools.wraps(func)
    def wrapper(*args: _P.args, **kwargs: _P.kwargs) -> _R:
        token = _resources._enabled.set(True)
        try:
            return func(*args, **kwargs)
        finally:
            _resources._enabled.reset(token)

    return wrapper


setup = _with_cmake_modules(_core_setup)


def __dir__() -> list[str]:
    return __all__
