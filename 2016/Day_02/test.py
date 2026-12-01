
import unittest
from solution import output, Keyboard

class TestKeyboard(unittest.TestCase):
    def test_solution(self):
        self.assertEqual(output(data), ("1985", "5DB3"))

def run_tests():  # runing test module for exec module
    suite = unittest.TestLoader().loadTestsFromTestCase(TestKeyboard)  # change xyz to test case
    runner = unittest.TextTestRunner()
    result = runner.run(suite)
    simple = result.wasSuccessful()
    return result, simple
                