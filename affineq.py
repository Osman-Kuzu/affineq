"""affineq

Float weights do not fit in a byte without a scale and a zero point. affineq is unsigned affine quantization.

Standard library only. No network calls.
"""
import sys

def affine_params(xs):
    if not xs:
        raise ValueError("empty")
    lo, hi = min(xs), max(xs)
    if hi == lo:
        return 1.0, 0
    scale = (hi - lo) / 255.0
    zp = int(round(-lo / scale))
    zp = min(255, max(0, zp))
    return scale, zp

def quantize(xs, scale, zp):
    if scale <= 0:
        raise ValueError("scale")
    out = []
    for x in xs:
        q = int(round(x / scale)) + zp
        out.append(min(255, max(0, q)))
    return out

def dequantize(qs, scale, zp):
    return [(q - zp) * scale for q in qs]


def quantize_channels(rows):
    if not rows or any(not row for row in rows):
        raise ValueError("empty")
    out = []
    for row in rows:
        scale, zp = affine_params(row)
        out.append((scale, zp, quantize(row, scale, zp)))
    return out


def main():
    if len(sys.argv) > 1:
        try:
            xs = [float(a) for a in sys.argv[1:]]
            scale, zp = affine_params(xs)
            print(scale, zp)
            print(quantize(xs, scale, zp))
        except (ValueError, IndexError):
            sys.stderr.write("usage: python affineq.py NUMBER ...\n")
            raise SystemExit(2)
        return

    scale, zp = affine_params([0.0, 255.0])
    print(scale, zp)
    print(quantize([0.0, 255.0], scale, zp))



if __name__ == "__main__":
    main()
