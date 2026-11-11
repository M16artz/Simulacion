"""Pruebas de corrección simples; ejecutar desde la carpeta python."""
import unittest
from generador.congruencial import generar, MODULO
from analisis.periodo import analizar_periodo


class PruebasCongruencial(unittest.TestCase):
    def test_primeros_estados(self):
        self.assertEqual([fila[1] for fila in generar(3, 12345)],
                         [87628868, 71072467, 2332836374])

    def test_intervalo_normalizado(self):
        self.assertTrue(all(0 <= fila[2] < 1 for fila in generar(10000)))

    def test_misma_semilla_misma_secuencia(self):
        self.assertEqual(generar(200, 12345), generar(200, 12345))

    def test_cambio_semilla(self):
        self.assertNotEqual(generar(20, 12345), generar(20, 54321))

    def test_semilla_invalida(self):
        with self.assertRaises(ValueError):
            generar(20, MODULO)

    def test_periodo(self):
        self.assertIn("4,294,967,296", analizar_periodo())


if __name__ == "__main__":
    unittest.main()
