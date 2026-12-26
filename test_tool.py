import unittest
from tool import search
R=[{"id":"a","text":"water level monitoring","source":"synthetic"},{"id":"b","text":"rain sampling","source":"synthetic"}]
class TestDemo(unittest.TestCase):
 def test_rank(self):self.assertEqual(search(R,"water level")[0]["id"],"a")
 def test_empty(self):self.assertEqual(search(R,""),[])
 def test_none(self):self.assertEqual(search(R,"zzzzz"),[])
 def test_duplicate(self):
  with self.assertRaises(ValueError):search(R+R,"water")
 def test_k(self):
  with self.assertRaises(ValueError):search(R,"water",-1)
