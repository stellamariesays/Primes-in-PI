# Prime-Factor Isolation in the BBP Modular Recurrence

Short number-theory note and exact rational verification script for the modular
sequence $(y_n)_{n \ge 0} \subset [0, 1)$ attached to the
Bailey--Borwein--Plouffe (BBP) formula for $\pi$.

## Repository Layout
- `main.tex` — LaTeX manuscript (`math.NT`)
- `main.bbl` — Compiled bibliography matching `\bibliographystyle{plain}`
- `anc/verify_bbp.py` — Standard-library verification script for Table 1 and resultants
- `.github/workflows/build.yml` — Runs `anc/verify_bbp.py` and builds `main.pdf`

## Run Verification Locally
python3 anc/verify_bbp.py
