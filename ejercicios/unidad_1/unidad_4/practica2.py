"""pruebas con funciones y operaciones"""
import unittest

def suma(a, b):
    return a + b

def resta(a, b):
    return a - b

def multiplicacion(a, b):
    return a * b

def division(a, b):
    return a / b

class TestOperaciones(unittest.TestCase):
    def test_suma(self):
        self.assertEqual(suma(5, 3), 8)
        self.assertEqual(suma(-1, 1), 0)

    def test_resta(self):
        self.assertEqual(resta(10, 4), 6)
        self.assertEqual(resta(3, 5), -2)

    def test_multiplicacion(self):
        self.assertEqual(multiplicacion(4, 3), 12)
        self.assertEqual(multiplicacion(5, 0), 0)

    def test_division(self):
        self.assertEqual(division(10, 2), 5)
        with self.assertRaises(ZeroDivisionError):
            division(10, 0)

if __name__ == '__main__':
    unittest.main()
    