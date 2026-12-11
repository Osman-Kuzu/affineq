# affineq

Unsigned affine quantization into `0..255`. The mapping is `q = round(x / scale) + zero_point`.

```python
import affineq

scale, zp = affineq.affine_params([0.0, 255.0])  # 1.0, 0
codes = affineq.quantize([0.0, 255.0], scale, zp)  # [0, 255]
back = affineq.dequantize(codes, scale, zp)  # [0.0, 255.0]
```

`python affineq.py` prints:

```
1.0 0
[0, 255]
```

## What it does

`affine_params(xs)` takes the min and the max. If they differ, `scale = (max - min) / 255` and the zero point is `round(-min / scale)`, clamped to `0..255`. If every value is the same, the scale is `1.0` and the zero point is `0`.

`quantize` rounds, adds the zero point, and clamps to a byte. `dequantize` subtracts the zero point and multiplies by the scale.

Empty input and a non-positive scale raise `ValueError`.

## Run the tests

```
python -m unittest test_affineq.py
```

The tests check the `0` and `255` endpoints, the round trip, and the empty-input error.

## Limits

One scale and one zero point for the whole vector. No per-channel parameters and no rounding-mode switch. Those are unchecked in `ROADMAP.md`. Standard library only. No weights file, no network.

MIT.
## Arguments

```
python affineq.py 0 255
```

```
1.0 0
[0, 255]
```

No arguments still prints the example above.

`quantize_channels(rows)` fits a scale and a zero point to each row.

```
python -c "import affineq; print(affineq.quantize_channels([[0.0, 255.0], [5.0, 5.0]]))"
```

```
[(1.0, 0, [0, 255]), (1.0, 0, [5, 5])]
```
