# python3 -m unittest

import unittest

from main import summarize


is_prod = True

class TestMain(unittest.TestCase):
    def test_summarize_1(self):
        #         AAA - Arrange-Act-Assert
        x = 5
        y = 7
        expected = 12

        result = summarize(x, y)

        self.assertEqual(expected, result)

    @unittest.expectedFailure
    def test_summarize_2(self):
        x = 0
        y = 7
        expected = 7

        result = summarize(x, y)

        self.assertEqual(expected, result)

    @unittest.skipIf(is_prod, 'Боевой сервер')
    def test_summarize_3(self):
        x = 1
        y = 7
        expected = 8

        result = summarize(x, y)

        self.assertEqual(expected, result)

    def test_with_params(self):
        params = (
            (5, 7, 12),
            (-5, 7, 2),
            (5, -7, -2),
        )
        for i, (x, y, expected) in enumerate(params):
            with self.subTest(i):
                result = summarize(x, y)
                self.assertEqual(expected, result)




