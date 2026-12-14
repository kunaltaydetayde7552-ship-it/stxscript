import unittest

from stxscript.transpiler import StxScriptTranspiler


class TestMatchExpressions(unittest.TestCase):
    def setUp(self):
        self.transpiler = StxScriptTranspiler()

    def test_literal_match_lowers_to_nested_if_with_wildcard(self):
        source = """
        function classify(value: uint): uint {
            return match value {
                1u => 10u;
                2u => 20u;
                _ => 0u;
            };
        }
        """
        expected = """(define-private (classify (value uint))
  (if (is-eq value u1) u10 (if (is-eq value u2) u20 u0)))"""

        self.assertEqual(self.transpiler.transpile(source).strip(), expected)

    def test_literal_match_requires_wildcard_fallback(self):
        source = """
        function classify(value: uint): uint {
            return match value {
                1u => 10u;
            };
        }
        """

        with self.assertRaisesRegex(Exception, "require a `_` fallback arm"):
            self.transpiler.transpile(source)


if __name__ == "__main__":
    unittest.main()
