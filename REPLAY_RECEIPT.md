# Replay receipt (release 0.1.0-candidate)

Publisher replay, 1 December 2026, macOS arm64, from a fresh copy of the approved candidate files.
Interpreter printed inside the run: CPython 3.12.11, mpmath 1.3.0 (`uv run --python 3.12 --with mpmath==1.3.0`).
Working directory: `code/`.

| Command | Exit | Result |
|---|---|---|
| `python3 -I -B -O verify_threshold.py` | 0 | threshold_checks.json byte-identical |
| `python3 -I -B -O verify_optimal_hinge.py` | 0 | optimal_hinge_checks.json byte-identical |
| `python3 -I -B -O check_finite_variation.py` | 0 | finite_variation_checks.json byte-identical |
| `python3 -I -B -O independent_numerical_check.py` | 0 | independent_numerical_audit.json identical except `elapsed_seconds` |
| `python3 -I -B -O verify_truncation.py` | 0 | prints ALL_CHECKS_PASSED; truncation_checks.json and stdout (= truncation_run.log) byte-identical |
| `python3 -I -B -O claims_check.py` | 0 | prints ALL_CHECKS_PASSED; claims_check.json byte-identical |
| negative control: claims_check.py with the expected threshold 1676.8795848 moved to 1676.8796848, under -O | 1 | prints CHECK_FAILED |

A first negative control moved the expected value by 1e-6 (to 1676.8795858); it passed, because the computed root
1676.87958485 lies within the script's declared tolerance 1e-6 of that value. The control was strengthened to a 1e-4
shift, which fails as required. Both attempts are kept in the publisher's records.

verify_truncation.py and claims_check.py signal failure through their exit status and stay active under `python -O`.
The other four scripts are consistency checks that use `assert` in places; they are not certificates, and every
number they produce is compared with the shipped output in CI.

All values are high-precision floating point (mpmath, 40-90 digits), not interval certificates. The proofs in the
paper do not rely on them.

Comparison policy for CI on Linux: see ENVIRONMENT.txt (environment fields and `elapsed_seconds` excluded; numeric
strings to 1e-25 relative).

After this replay only the DOI line on the title page, the rebuilt PDF and the release records changed; the code,
outputs, figure and data are byte-identical to the replayed candidate.
