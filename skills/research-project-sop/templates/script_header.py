"""
<file>.py: <one-line description>

Module: M<N> (<module name>)

1. What it does
    What this script does, step by step.

2. Why it is designed this way
    Why this design was chosen; what alternatives were rejected, and why.

3. Inputs
    Input files (paths), and which upstream module produced them.

4. Outputs
    Output files (paths), one line of description per file.

5. Key parameters
    Key parameters; global parameters are referenced by name from config.py.

6. Possible errors and how they are handled
    Possible errors, and how the code handles them (raise, skip and log, warn).

7. How to run
    python -m pipeline.m<N>_<name>.<file>

8. How to check
    checks/m<N>_check.ipynb (section X) and tests/test_m<N>.py.
"""
from __future__ import annotations

import sys
import time

import config
from pipeline.common.manifest import check_upstream, write_manifest
from pipeline.common.runlog import base_parser, setup_logging


def main(argv: list[str] | None = None) -> None:
    base_parser("<description>").parse_args(argv)
    log = setup_logging("m<N>_<name>")
    t0 = time.time()
    check_upstream("m<N>_<name>", ["m<N-1>"])
    out_dir = config.RESULTS / "m<N>"
    out_dir.mkdir(parents=True, exist_ok=True)
    # ... compute, write out results ...
    write_manifest("m<N>_<name>", inputs=[], outputs=[], params={}, counts={}, started=t0)
    log.info("done in %.0f s", time.time() - t0)


if __name__ == "__main__":
    main(sys.argv[1:])
