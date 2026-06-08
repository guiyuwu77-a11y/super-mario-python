import unittest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from classes.Maths import Vec2D

class TestVec2D(unittest.TestCase):

    def test_default_initialization(self):
        vec = Vec2D()
        self.assertEqual(vec.x, 0)
        self.assertEqual(vec.y, 0)

    def test_initialization_with_integers(self):
        vec = Vec2D(5, 10)
        self.assertEqual(vec.x, 5)
        self.assertEqual(vec.y, 10)

    def test_initialization_with_negative_values(self):
        vec = Vec2D(-3, -7)
        self.assertEqual(vec.x, -3)
        self.assertEqual(vec.y, -7)

    def test_initialization_with_floats(self):
        vec = Vec2D(3.14, 2.71)
        self.assertEqual(vec.x, 3.14)
        self.assertEqual(vec.y, 2.71)

    def test_attribute_updates(self):
        vec = Vec2D()
        vec.x = 100
        vec.y = 200
        self.assertEqual(vec.x, 100)
        self.assertEqual(vec.y, 200)

if __name__ == '__main__':
    unittest.main()
