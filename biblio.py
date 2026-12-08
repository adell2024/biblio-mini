"""Biblio-Mini : prêts d'une bibliothèque fictive (données inventées)."""
from datetime import date, timedelta

DUREE_PRET = 14          # jours
MAX_PRETS = 3            # prêts en cours par adhérent
PENALITE_CENTIMES = 20   # par jour de retard


class ErreurPret(Exception):
    """Emprunt ou retour refusé."""


class Bibliotheque:
    def __init__(self):
        self.livres = {}   # code -> {"titre": str, "exemplaires": int}
        self.prets = []    # {"adherent", "code", "echeance"}

    def ajouter_livre(self, code, titre, exemplaires=1):
        if exemplaires < 1:
            raise ValueError("au moins un exemplaire")
        if code in self.livres:
            self.livres[code]["exemplaires"] += exemplaires
        else:
            self.livres[code] = {"titre": titre, "exemplaires": exemplaires}

    def prets_de(self, adherent):
        return [p for p in self.prets if p["adherent"] == adherent]

    def disponibles(self, code):
        sortis = sum(1 for p in self.prets if p["code"] == code)
        return self.livres[code]["exemplaires"] - sortis

    def emprunter(self, adherent, code, jour):
        if code not in self.livres:
            raise ErreurPret("livre inconnu")
        if self.disponibles(code) <= 0:
            raise ErreurPret("aucun exemplaire disponible")
        if len(self.prets_de(adherent)) >= MAX_PRETS:
            raise ErreurPret("trop de prêts en cours")
        echeance = jour + timedelta(days=DUREE_PRET)
        self.prets.append({"adherent": adherent, "code": code, "echeance": echeance})
        return echeance

    def rendre(self, adherent, code, jour):
        """Rend un livre et renvoie la pénalité en centimes."""
        for pret in self.prets:
            if pret["adherent"] == adherent and pret["code"] == code:
                self.prets.remove(pret)
                return penalite(pret["echeance"], jour)
        raise ErreurPret("aucun prêt correspondant")

    def retards(self, jour):
        return [p for p in self.prets if jour > p["echeance"]]


def penalite(echeance, jour):
    return (jour - echeance).days * PENALITE_CENTIMES


def demo():
    b = Bibliotheque()
    b.ajouter_livre("ALG", "Algorithmique pour les curieux", 2)
    jour = date(2026, 3, 2)
    echeance = b.emprunter("adherent-01", "ALG", jour)
    print("échéance :", echeance.isoformat())
    print("disponibles :", b.disponibles("ALG"))
    print("pénalité (centimes) :", b.rendre("adherent-01", "ALG", echeance + timedelta(days=3)))


if __name__ == "__main__":
    demo()
