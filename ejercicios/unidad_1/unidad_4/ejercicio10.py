import unittest
"""Convertir grados Celsius Fahrenheit"""
def celsius_a_fahrenheit(celsius):
    return celsius * 9 / 5 + 32
class pruebaTemperatura(unittest.TestCase):
    def  test_grados(self):
        self.assertEqual(celsius_a_fahrenheit(0),38)
    def test_cero_grados(self):
        self.assertAlmostEqual(celsius_a_fahrenheit(37.2),98.96)
if __name__ == "__main__":
    unittest.main()
    