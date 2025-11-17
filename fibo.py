import unittest

def fibo(n: int):
    result = []
    a, b = 0, 1
    for _ in range(n):
        result.append(a)
        a, b = b, a + b
    return result

class TestFunctions(unittest.TestCase):
    def test_fibo(self):
        self.assertEqual(fibo(1), [0])
        self.assertLess(fibo(0), [1])
        self.assertGreater(fibo(5), [0])
        self.assertListEqual(fibo(5), [0, 1, 1, 2, 3])
        self.assertNotEqual(fibo(0), [1])

if __name__ == "__main__":
    unittest.main()
