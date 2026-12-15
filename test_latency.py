import io
import unittest
from latency import report, STAGES


class Timing(unittest.TestCase):
    def rows(self, data):
        return list(report(io.StringIO(",".join(STAGES) + "\n" + data)))

    def test_sum_before_percentile(self):
        self.assertEqual(self.rows("1,8,1\n8,1,1\n")[-1], ("stage_sum_ms", 2, 10, 10))

    def test_invalid(self):
        for row in ("", "1,2", "1,nan,2", "-1,1,1"):
            self.assertRaises(ValueError, self.rows, row)
