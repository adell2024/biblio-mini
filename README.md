# Biblio-Mini

Petit programme de gestion des prêts d'une bibliothèque **fictive**. Toutes les données sont inventées.
Python 3 standard, aucune dépendance.

## Règles de gestion (la référence)

- R1. Un prêt dure 14 jours.
- R2. On ne peut pas emprunter un livre dont aucun exemplaire n'est disponible.
- R3. Un adhérent a au plus 3 prêts en cours.
- R4. Ajouter un livre déjà connu **ajoute** des exemplaires à ceux qui existent.
- R5. La pénalité est de 20 centimes par jour de retard. Un retour à temps ou en avance coûte 0.
- R6. Un retour libère l'exemplaire.
- R7. Un prêt est en retard à partir du lendemain de son échéance.

## Utilisation

    python3 biblio.py              # petite démonstration
    python3 -m unittest -v         # tests

Les adhérents sont désignés par un code (`adherent-01`), jamais par un nom.
