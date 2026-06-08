import unittest
from classes.Camera import Camera
from classes.Maths import Vec2D


class MockEntity:
    def __init__(self, x=0, y=0):
        self.pos_index_as_float = Vec2D(x, y)

    def getPosIndexAsFloat(self):
        return self.pos_index_as_float


class TestCamera(unittest.TestCase):
    def setUp(self):
        self.initial_pos = Vec2D(0, 0)

    def test_move_x_pos_float_less_than_10(self):
        entity = MockEntity(x=5, y=0)
        camera = Camera(pos=self.initial_pos, entity=entity)

        # Initial state should be unchanged
        self.assertEqual(camera.pos.x, 0)

        camera.move()

        # Should not change position
        self.assertEqual(camera.pos.x, 0)
        self.assertEqual(camera.x, 0 * 32)
        self.assertEqual(camera.y, 0 * 32)

    def test_move_x_pos_float_equal_10(self):
        entity = MockEntity(x=10, y=0)
        camera = Camera(pos=self.initial_pos, entity=entity)

        camera.move()

        # Should not change position (strict inequality in code)
        self.assertEqual(camera.pos.x, 0)
        self.assertEqual(camera.x, 0 * 32)
        self.assertEqual(camera.y, 0 * 32)

    def test_move_x_pos_float_between_10_and_50(self):
        entity = MockEntity(x=25, y=0)
        camera = Camera(pos=self.initial_pos, entity=entity)

        camera.move()

        # Should update pos.x to -xPosFloat + 10 = -25 + 10 = -15
        self.assertEqual(camera.pos.x, -15)
        self.assertEqual(camera.x, -15 * 32)
        self.assertEqual(camera.y, 0 * 32)

    def test_move_x_pos_float_equal_50(self):
        entity = MockEntity(x=50, y=0)
        camera = Camera(pos=self.initial_pos, entity=entity)

        camera.move()

        # Should not change position (strict inequality in code)
        self.assertEqual(camera.pos.x, 0)
        self.assertEqual(camera.x, 0 * 32)
        self.assertEqual(camera.y, 0 * 32)

    def test_move_x_pos_float_greater_than_50(self):
        entity = MockEntity(x=60, y=0)
        camera = Camera(pos=self.initial_pos, entity=entity)

        camera.move()

        # Should not change position
        self.assertEqual(camera.pos.x, 0)
        self.assertEqual(camera.x, 0 * 32)
        self.assertEqual(camera.y, 0 * 32)

if __name__ == '__main__':
    unittest.main()
