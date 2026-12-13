from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path

DIR = Path(__file__).resolve().parent
SAMPLE = DIR / "samples/issue-1245-core-module-shadowing"


def test_modules_do_not_shadow_core_projects(tmp_path: Path) -> None:
    # The shipped modules must reach skbuild.setup() builds only, not every
    # scikit-build-core build in an environment with scikit-build installed.
    project = tmp_path / "project"
    shutil.copytree(SAMPLE, project)
    subprocess.run(
        [sys.executable, "-m", "build", "--wheel", "--no-isolation", f"--outdir={tmp_path / 'dist'}"],
        cwd=project,
        check=True,
    )
