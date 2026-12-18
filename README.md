# MATLAB Computational Modeling

Signal processing, matrix calculus, and linear algebra simulation scripts developed around MathWorks Onramp workflows, paired with a Python/SciPy verification runner.

## Contents
- `src/signal_filtering.m` — Noisy multi-tone signal generation, FFT spectrum analysis, and Butterworth low-pass filtering in MATLAB
- `src/matrix_eigen_analysis.m` — Symmetric covariance matrix eigenvalue decomposition and principal variance calculation in MATLAB
- `verify_models.py` — Executable Python/NumPy/SciPy equivalent that verifies numerical outputs and plots `outputs/signal_spectrum.png`
- `tests/test_models.py` — Unit tests for signal denoising and eigen-decomposition

## Quick Start
```bash
python verify_models.py
python -m unittest discover -s tests -v
```
