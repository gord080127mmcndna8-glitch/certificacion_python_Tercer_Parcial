"""Calcuar el ara de un rectangulo"""
import unittest
def  area_rectangulo(base,altura):
    """ De vuelve el area de un rectangulo"""
    return base*altura
class puebaArea(unittest.TestCase):
    def test_area_rectangulo(self):
        self.assertEqual(area_rectangulo(5,3),15)
def test_altura_cero(self):
    self.assertEqual(area_rectangulo(5,0),0)

def test_area_negativa(self):
    with self.assertRaises(ValueError):
        area_rectangulo(-1,3)

        with self.assertRaises(ValueError):
            area_rectangulo(5, -1)
if __name__ == "__main__":
    unittest.main()
    