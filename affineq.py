"""affineq

Float weights do not fit in a byte without a scale and a zero point. affineq is unsigned affine quantization.

Standard library only. No network calls.
"""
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

def main():
    scale, zp = affine_params([0.0, 255.0])
    print(scale, zp)
    print(quantize([0.0, 255.0], scale, zp))


if __name__ == "__main__":
    main()
