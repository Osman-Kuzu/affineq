# affineq

Float weights do not fit in a byte without a scale and a zero point. affineq is unsigned affine quantization.

Field: Quantization.

## Run

```
python affineq.py
```

## Output from this machine

```
1.0 0
[0, 255]
```

## Test

```
python -m unittest test_affineq.py
```

Those tests passed before this commit.

## Limits

- Standard library only.
- No model weights and no network calls.
- Later items in ROADMAP.md are not implemented.

