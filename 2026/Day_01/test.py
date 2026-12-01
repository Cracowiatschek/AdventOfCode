
import unittest
from solution import output

class TestMultiplyNCommons(unittest.TestCase):
    def test_output(self) -> None:
        assert output(data) == (186276, 193050)

def run_tests():  # runing test module for exec module
    suite = unittest.TestLoader().loadTestsFromTestCase(TestMultiplyNCommons)  # change xyz to test case
    runner = unittest.TextTestRunner()
    result = runner.run(suite)
    simple = result.wasSuccessful()
    return result, simple
                