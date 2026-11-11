import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from generador.congruencial import generar
from estadistica.pruebas import chi_cuadrado, kolmogorov_smirnov
from estadistica.distribuciones import valor_p_chi_cuadrado, valor_p_ks

class PruebasAPE6(unittest.TestCase):
    def test_primer_estado(self):
        self.assertEqual(generar(1)[0][0], 87628868)

    def test_frecuencias(self):
        resultado = chi_cuadrado([0.05, 0.15, 0.25, 0.35, 0.45,
                                  0.55, 0.65, 0.75, 0.85, 0.95])
        self.assertEqual(resultado['observadas'], [1] * 10)
        self.assertEqual(resultado['estadistico'], 0)
        self.assertAlmostEqual(resultado['valor_p'], 1)

    def test_ks_manual(self):
        resultado = kolmogorov_smirnov([0.25, 0.75])
        self.assertAlmostEqual(resultado['estadistico'], 0.25)

    def test_chi_valor_p(self):
        self.assertAlmostEqual(valor_p_chi_cuadrado(9, 9), 0.4372741889, places=8)

    def test_rango_valores_p(self):
        for valor in [0.001, 0.01, 0.1, 0.5]:
            self.assertTrue(0 <= valor_p_ks(valor, 100) <= 1)

    def test_semilla_cambia_secuencia(self):
        self.assertNotEqual(generar(100), generar(100, semilla=54321))

if __name__ == '__main__':
    unittest.main()
