import unittest
import numpy as np
from lab import v2


def check(x, y):
    np.testing.assert_allclose(x, y, rtol=1e-9, atol=1e-9)


class ChapterV2(unittest.TestCase):
    def test_experiment(self):
        r = v2()
        check(r['second_position'], [.75, .5, .75, .5])
        check(r['mha'], [3, 0, 0, 0])
        check(r['gqa'], [3, 2, 0, 0])
        check(r['mqa'], [3, 2, 3, 2])
        check(r['copied_key'], [.5] * 4)
        check(r['copied_gqa'], [2, 2, 0, 0])


if __name__ == "__main__":
    unittest.main()
