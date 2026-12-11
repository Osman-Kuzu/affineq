import unittest
import affineq as m

class T(unittest.TestCase):
    def test_endpoints(self):
        xs = [0.0, 255.0]
        scale, zp = m.affine_params(xs)
        self.assertAlmostEqual(scale, 1.0)
        self.assertEqual(zp, 0)
        self.assertEqual(m.quantize(xs, scale, zp), [0, 255])
        self.assertEqual(m.dequantize([0, 255], scale, zp), [0.0, 255.0])

    def test_empty(self):
        with self.assertRaises(ValueError):
            m.affine_params([])


if __name__ == "__main__":
    unittest.main()
