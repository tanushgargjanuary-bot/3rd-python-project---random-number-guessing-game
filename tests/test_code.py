import importlib.machinery
import importlib.util
from pathlib import Path
import unittest


path = Path(__file__).parents[1] / "Code"
loader = importlib.machinery.SourceFileLoader("guess_game", str(path))
spec = importlib.util.spec_from_loader(loader.name, loader)
game = importlib.util.module_from_spec(spec)
loader.exec_module(game)


class GuessGameTests(unittest.TestCase):
    def test_counts_only_valid_guesses(self):
        answers = iter(["0", "not a number", "40", "42"])
        output = []
        attempts = game.play(42, lambda _: next(answers), output.append)
        self.assertEqual(attempts, 2)
        self.assertEqual(output, [
            "Invalid input", "Invalid input", "The guess is smaller",
            "You guessed the number", 2,
        ])

    def test_high_guess(self):
        answers = iter(["75", "50"])
        output = []
        game.play(50, lambda _: next(answers), output.append)
        self.assertIn("The guess is greater", output)


if __name__ == "__main__":
    unittest.main()
