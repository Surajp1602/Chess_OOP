import unittest
from src.game import Game

class TestGame(unittest.TestCase):
    def test_initial_check_false(self):
        game = Game()
        self.assertFalse(game.is_in_check('white'))
        self.assertFalse(game.is_in_check('black'))

    # Additional tests can be added here

if __name__ == "__main__":
    unittest.main()
