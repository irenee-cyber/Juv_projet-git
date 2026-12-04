# Projets Python

Exercices et mini-projets réalisés pour apprendre la programmation en Python.

**Auteur :** Irénée Juvincio EVEDJRE, étudiant en Mathématiques et Informatique Appliquées (Université d'Abomey-Calavi)

## Contenu

| Dossier | Contenu |
|---|---|
| `01_bases/` | Variables, calculs, types, saisie de données avec `input` |
| `02_conditions/` | 10 exercices sur `if / elif / else` (accès, mot de passe, remise, note en lettre, etc.) |
| `03_boucles/` | Boucles `while` et `for` : sommes, factorielle, Fibonacci, nombres premiers, tables de multiplication, validation de saisie |
| `04_mini_projets/` | `banque_simple.py` (gestion de compte : solde, dépôt, retrait, historique) et `jeu_devinette.py` (trouver un nombre secret) |
| `05_graphiques_matplotlib/` | Courbes, histogrammes, nuages de points et fonction définie par morceaux avec matplotlib |

## Lancer un programme

Python 3 doit être installé. Dans un terminal :

```
python 04_mini_projets/banque_simple.py
```

Pour le dossier `05_graphiques_matplotlib/`, installer d'abord matplotlib :

```
pip install matplotlib
python 05_graphiques_matplotlib/graphiques_matplotlib.py
```

Dans les fichiers d'exercices, chaque exercice est une fonction. À la fin du fichier, le bloc `if __name__ == "__main__":` les lance dans l'ordre. Pour n'en tester qu'un, il suffit de mettre les autres appels en commentaire.

## Aperçu des graphiques

![Nombre de livres lus par mois](05_graphiques_matplotlib/images/histogramme_livres.png)

![Fonction définie par morceaux](05_graphiques_matplotlib/images/fonction_morceaux.png)
