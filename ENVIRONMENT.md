# Environment

- Note: built with `latexmk -norc -pdf -interaction=nonstopmode -halt-on-error skolem.tex`
  (pdfTeX 1.40.29, TeX Live via TinyTeX; article class, Latin Modern fonts); 8 pages, no overfull or
  underfull boxes and no LaTeX warnings.
- Illustration: `illustration/cow_illustration.py`, Python standard library only (tested with CPython
  3.14.7 on macOS 27.3, Apple M2, one thread). Its output is three booleans and two fixed lines; any
  Python >= 3.8 with IEEE double precision should reproduce `illustration/expected/output.txt` exactly.
- Research CI: ubuntu-24.04 with CPython 3.14.7, `bash illustration/verify.sh quick`.
- External dependency (not checked here): Theorem 1.1 of the OpenAI release *Schanuel's conjecture*,
  openai/math at `25d68c071b4859f800ddbe07a3d51f37830104d2` (see README.md). No Lean project was built.
