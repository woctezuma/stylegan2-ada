import ctypes
import os
import tempfile
import unittest
from unittest import mock

import numpy as np

from dnnlib import util


class EasyDictTest(unittest.TestCase):
    def test_attribute_access(self):
        config = util.EasyDict({"learning_rate": 0.01})
        self.assertEqual(config.learning_rate, 0.01)
        config.gpus = 2
        self.assertEqual(config["gpus"], 2)
        del config.gpus
        self.assertNotIn("gpus", config)

    def test_missing_attribute(self):
        with self.assertRaises(AttributeError):
            util.EasyDict().missing


class UtilityTest(unittest.TestCase):
    def test_format_time(self):
        cases = [
            (5, "5s"),
            (65, "1m 05s"),
            (3661, "1h 01m 01s"),
            (90061, "1d 01h 01m"),
        ]
        for seconds, expected in cases:
            with self.subTest(seconds=seconds):
                self.assertEqual(util.format_time(seconds), expected)

    def test_tuple_product(self):
        self.assertEqual(util.tuple_product(()), 1)
        self.assertEqual(util.tuple_product((2, 3, 4)), 24)

    def test_get_dtype_and_ctype(self):
        dtype, ctype = util.get_dtype_and_ctype("float32")
        self.assertEqual(dtype, np.dtype("float32"))
        self.assertEqual(ctypes.sizeof(ctype), 4)

    def test_cache_dir_environment_override(self):
        with tempfile.TemporaryDirectory() as cache_dir:
            with mock.patch.dict(os.environ, {"DNNLIB_CACHE_DIR": cache_dir}):
                self.assertEqual(
                    util.make_cache_dir_path("downloads"),
                    os.path.join(cache_dir, "downloads"),
                )


if __name__ == "__main__":
    unittest.main()
