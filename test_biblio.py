import unittest
from datetime import date, timedelta

from biblio import Bibliotheque, ErreurPret

J0 = date(2026, 3, 2)


class TestBiblio(unittest.TestCase):
    def setUp(self):
        self.b = Bibliotheque()
        self.b.ajouter_livre("ALG", "Algorithmique pour les curieux", 1)

    def test_emprunt_donne_une_echeance_a_14_jours(self):
        self.assertEqual(self.b.emprunter("a1", "ALG", J0), date(2026, 3, 16))

    def test_pas_d_exemplaire_disponible(self):
        self.b.emprunter("a1", "ALG", J0)
        with self.assertRaises(ErreurPret):
            self.b.emprunter("a2", "ALG", J0)

    def test_retour_en_retard(self):
        echeance = self.b.emprunter("a1", "ALG", J0)
        self.assertEqual(self.b.rendre("a1", "ALG", echeance + timedelta(days=3)), 60)
        self.assertEqual(self.b.disponibles("ALG"), 1)

    def test_liste_des_retards(self):
        echeance = self.b.emprunter("a1", "ALG", J0)
        self.assertEqual(self.b.retards(echeance), [])
        self.assertEqual(len(self.b.retards(echeance + timedelta(days=1))), 1)


if __name__ == "__main__":
    unittest.main()
