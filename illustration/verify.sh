#!/usr/bin/env bash
# Rerun the floating-point illustration of the note "The bounded continuous Skolem problem and other
# Schanuel-conditional decision problems" and compare its output with the recorded output.
# The illustration is not evidence for any claim; this script only shows that it reproduces.
#
# Usage (from any directory):
#   bash illustration/verify.sh quick   # one run of cow_illustration.py, output compared exactly
#   bash illustration/verify.sh full    # the same (the script has no larger mode)
#
# Interpreter: any Python >= 3.8 with the standard library only. Default: python3.
# Override with PYTHON, e.g.  PYTHON=/opt/homebrew/bin/python3.14 bash illustration/verify.sh full
# The run uses -I -B -O (isolated, no bytecode, assertions disabled; the script has no assert).
# Timing lines are printed by this script only and are not part of any comparison.
set -euo pipefail

mode="${1:-quick}"
case "$mode" in
  quick|full) ;;
  *) echo "usage: verify.sh quick|full" >&2; exit 2 ;;
esac

here="$(cd "$(dirname "$0")" && pwd)"
export OMP_NUM_THREADS=1 PYTHONHASHSEED=0
read -r -a py <<< "${PYTHON:-python3}"

out="$(mktemp -d)"
"${py[@]}" -I -B -c 'import sys; print("interpreter:", sys.version.split()[0])'
start=$(date +%s)
if ! "${py[@]}" -I -B -O "$here/cow_illustration.py" > "$out/output.txt" 2> "$out/output.err"; then
  echo "FAIL: cow_illustration.py exited nonzero" >&2
  cat "$out/output.txt" "$out/output.err" >&2
  exit 1
fi
if ! diff -u "$here/expected/output.txt" "$out/output.txt"; then
  echo "FAIL: cow_illustration.py output differs from expected/output.txt" >&2
  exit 1
fi
end=$(date +%s)
echo "ok  cow_illustration.py  ($((end - start)) s wall)"
echo "PASS. All $mode checks reproduced their expected output."
