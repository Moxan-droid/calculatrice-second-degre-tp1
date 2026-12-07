import unittest

from calculatrice.calcul import resoudre


class TestResoudre(unittest.TestCase):
    def test_deux_racines_reelles(self):
        resultat = resoudre(1, -3, 2)
        self.assertEqual(resultat.discriminant, 1)
        self.assertEqual(resultat.racines, (1.0, 2.0))

    def test_une_racine_reelle_double(self):
        resultat = resoudre(1, 2, 1)
        self.assertEqual(resultat.discriminant, 0)
        self.assertEqual(resultat.racines, (-1.0,))

    def test_aucune_racine_reelle(self):
        resultat = resoudre(1, 0, 1)
        self.assertEqual(resultat.discriminant, -4)
        self.assertEqual(resultat.racines, ())

    def test_coefficient_a_negatif(self):
        resultat = resoudre(-1, 0, 1)
        self.assertEqual(resultat.discriminant, 4)
        self.assertEqual(resultat.racines, (1.0, -1.0))

    def test_refuse_a_egal_zero(self):
        with self.assertRaises(ValueError):
            resoudre(0, 2, 1)

    def test_refuse_coefficient_non_entier(self):
        with self.assertRaises(TypeError):
            resoudre(1, 2.5, 1)


if __name__ == "__main__":
    unittest.main()

