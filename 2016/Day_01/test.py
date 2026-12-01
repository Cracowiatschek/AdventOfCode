
import unittest
from solution import output

class Test(unittest.TestCase):
    def test_solution(self):
        self.assertEqual(output(data),(8,4))

def run_tests():  # runing test module for exec module
    suite = unittest.TestLoader().loadTestsFromTestCase(Test)  # change xyz to test case
    runner = unittest.TextTestRunner()
    result = runner.run(suite)
    simple = result.wasSuccessful()
    return result, simple
                