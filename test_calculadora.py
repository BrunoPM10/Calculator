import unittest
from calculadora import Calculadora

class TesteCalculadora(unittest.TestCase):
    def test_soma(self):
        calc = Calculadora()

        self.assertEqual(calc.somar(10, 5), 15)

    def test_subtracao(self):
        calc = Calculadora()

        self.assertEqual(calc.subtracao(10, 5), 5)

    def test_multiplicacao(self):
        calc = Calculadora()

        self.assertEqual(calc.multi(10, 5), 50)

    def test_divisao(self):
        calc = Calculadora()
        self.assertEqual(calc.divisao(10, 5), 2)

    def test_historico(self):
        calc = Calculadora()
        calc.somar(10,5)

        self.assertEqual(calc.obter_historico(), ["10 + 5 = 15"])

    def test_limpar_historico(self):
        calc = Calculadora()
        calc.somar(10,5)
        calc.limpar_historico()
        
        self.assertEqual(calc.obter_historico(), [])

    def test_divisao_por_zero(self):
        calc = Calculadora()

        with self.assertRaises(ZeroDivisionError):
            calc.divisao(10,0)

        self.assertEqual(calc.obter_historico(), [])

if __name__ == "__main__":
    unittest.main()

"""python3 -m unittest -v"""