from __future__ import annotations

from contextvars import ContextVar

_enabled: ContextVar[bool] = ContextVar("_enabled", default=False)


def __getattr__(name: str) -> str:
    # Read by the "cmake.module" entry point. Only skbuild.setup() builds get
    # the modules, so they do not shadow the modules of other projects built
    # with scikit-build-core (#1245).
    if name == "cmake_module_dir":
        return f"{__name__}.cmake" if _enabled.get() else f"{__name__}.empty"
    msg = f"module {__name__!r} has no attribute {name!r}"
    raise AttributeError(msg)
