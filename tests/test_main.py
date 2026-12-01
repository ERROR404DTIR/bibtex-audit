import unittest
from main import entries,audit
class Tests(unittest.TestCase):
 def test_nested_braces(self):self.assertEqual(entries('@article{x,title={{A {Nested} Title}},year={2026}}')[0]["key"],"x")
 def test_duplicate(self):self.assertTrue(any(x["code"]=="duplicate-key" for x in audit('@misc{x,title={A}}\n@misc{X,title={B}}')["issues"]))
 def test_required(self):self.assertTrue(any(x.get("field")=="journal" for x in audit('@article{x,title={A}}')["issues"]))
 def test_unclosed(self):
  with self.assertRaises(ValueError):entries("@book{x,title={bad}")
