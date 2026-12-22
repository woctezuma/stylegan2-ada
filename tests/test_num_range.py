import importlib.util
import os
import sys
import types
import unittest
from unittest import mock


ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load_cli(module_name):
    dnnlib = types.ModuleType("dnnlib")
    tflib = types.ModuleType("dnnlib.tflib")
    dnnlib.tflib = tflib
    stubs = {"dnnlib": dnnlib, "dnnlib.tflib": tflib}
    path = os.path.join(ROOT, module_name + ".py")
    with mock.patch.dict(sys.modules, stubs):
        spec = importlib.util.spec_from_file_location(module_name + "_under_test", path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
    return module


class NumRangeTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.modules = [load_cli("generate"), load_cli("style_mixing")]

    def test_comma_separated_values(self):
        for module in self.modules:
            with self.subTest(module=module.__name__):
                self.assertEqual(module._parse_num_range("2,4,6"), [2, 4, 6])

    def test_inclusive_range(self):
        for module in self.modules:
            with self.subTest(module=module.__name__):
                self.assertEqual(module._parse_num_range("2-4"), [2, 3, 4])

    def test_single_value(self):
        for module in self.modules:
            with self.subTest(module=module.__name__):
                self.assertEqual(module._parse_num_range("7"), [7])

    def test_invalid_values(self):
        for module in self.modules:
            for value in ("", "1,,2", "one"):
                with self.subTest(module=module.__name__, value=value):
                    with self.assertRaises(ValueError):
                        module._parse_num_range(value)


if __name__ == "__main__":
    unittest.main()
