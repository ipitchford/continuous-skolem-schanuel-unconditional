# Release replay

The frozen candidate package (14 files plus its `SHA256SUMS`) was replayed once, from a fresh extraction of a ZIP of
those files, before the release was assembled. The released files differ from the replayed bytes only as follows: the DOI
and version were added to the date line of `paper/skolem.tex`, and `paper/skolem.pdf` was rebuilt from that source with
`latexmk -norc -pdf -halt-on-error` (8 pages; every label keeps its number and page); the DOI and links to the release
records were added to `README.md` and `AI_INDEX.md`; `SHA256SUMS` was regenerated and now lists every file except itself.
Added: this receipt, `RESEARCH_GATES.json`, `CITATION.cff`, `.zenodo.json` and `.github/workflows/verify.yml` (records
CC0-1.0; workflow MIT). No code and no expected output changed.

- Replayed ZIP: SHA-256 `9a8ea1dbb637a3b9d426973989a80fa3b988f8be4d2f8cf2d51a1370c47b3c2a`.
- Started 2026-12-23T00:50:17Z; ended 2026-12-23T00:50:21Z (UTC).
- Machine: Apple M2 8 cores, 16 GB; one thread.
- Interpreter: CPython 3.14.7 (`PYTHON=/opt/homebrew/bin/python3.14 bash illustration/verify.sh full`).

## Results

1. `SHA256SUMS` matched all 14 listed files before the run.
2. `bash illustration/verify.sh full` exited 0 and ended with `PASS. All full checks reproduced their expected output.`
   It ran `illustration/cow_illustration.py` with `python -I -B -O` and compared its output exactly with
   `illustration/expected/output.txt`. Peak resident memory 14 MB. This reproduces a floating-point illustration of
   the procedure of Chonev, Ouaknine and Worrell; it is not evidence for any claim.
3. No Python file contains an `assert` statement, so no check can be disabled by `python -O`.
4. The LaTeX source was rebuilt on a separate extraction (pdfTeX 3.141592653-2.6-1.40.29 (TeX Live 2026)); the rebuilt PDF has 8 pages and its text
   equals the text of the shipped candidate PDF.
5. The run changed no shipped file.

The theorems of the note are conditional on Theorem 1.1 of the OpenAI release *Schanuel's conjecture* (README.md), an
unrefereed claimed proof that was not checked here. No computation bears on them.

## Other runs

- Research CI on GitHub (ubuntu-24.04, CPython 3.14.7) checks `SHA256SUMS` and runs `bash illustration/verify.sh quick`
  (output compared exactly); see the repository's Actions page.
- A negative control was run before freezing: with one expected line altered, `verify.sh` exits 1.

This is a replay by the producer, not an independent reproduction.
