# affineq roadmap

Prepared before the code. v1 boxes are checked only after the tests pass.

## v1
- [x] Float weights do not fit in a byte without a scale and a zero point. affineq is unsigned affine quantization.
- [x] `python affineq.py` prints the worked example
- [x] `python -m unittest test_affineq.py` passes

## Later
- [x] Per-channel affine parameters
- [ ] A rounding-mode flag

## Not in this repository
- No model weights
- No network calls
- No third-party packages

