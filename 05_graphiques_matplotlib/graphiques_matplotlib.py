# Tracé de courbes et de graphiques avec matplotlib
import os
import matplotlib.pyplot as plt

# Les images sont enregistrées dans le dossier "images" à côté de ce fichier
DOSSIER_IMAGES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "images")
os.makedirs(DOSSIER_IMAGES, exist_ok=True)


# ── Exemples du cours ─────────────────────────────────────────
def exemple_carres():
    """Courbe des carrés des entiers de 0 à 5."""
    x = [0, 1, 2, 3, 4, 5]
    y = [0, 1, 4, 9, 16, 25]
    plt.plot(x, y)
    plt.title("Carrés des entiers")
    plt.xlabel("x")
    plt.ylabel("x^2")
    plt.grid(True)
    plt.show()


def exemple_carres_et_cubes():
    """Deux courbes sur le même graphique : carrés et cubes."""
    x = [0, 1, 2, 3, 4, 5]
    y1 = [xi**2 for xi in x]
    y2 = [xi**3 for xi in x]
    plt.plot(x, y1, label="x^2")
    plt.plot(x, y2, label="x^3")
    plt.title("Carrés et cubes")
    plt.xlabel("x")
    plt.ylabel("valeurs")
    plt.legend()
    plt.show()


# ── Exercices ─────────────────────────────────────────────────
def exercice_1():
    """Droite f(x) = 3x + 2."""
    x = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    y = [3 * xi + 2 for xi in x]
    plt.plot(x, y)
    plt.title("Fonction f(x) = 3x + 2")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.grid(True)
    plt.show()


def exercice_2():
    """Trois courbes : x, x^2 et x^3 sur [-5, 5]."""
    x1 = [-5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5]
    y1 = [xi for xi in x1]
    y2 = [xi**2 for xi in x1]
    y3 = [xi**3 for xi in x1]
    plt.plot(x1, y1, label="x")
    plt.plot(x1, y2, label="x^2")
    plt.plot(x1, y3, label="x^3")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.grid(True)
    plt.legend()
    plt.show()


def exercice_3():
    """Histogramme de notes."""
    notes = [12, 14, 15, 13, 16, 18, 14, 15, 17, 16]
    plt.hist(notes, bins=5, color="yellow", edgecolor="black")
    plt.title("Répartition des notes")
    plt.xlabel("Notes")
    plt.ylabel("Effectifs")
    plt.savefig(os.path.join(DOSSIER_IMAGES, "histogramme_notes.png"), dpi=300)
    plt.show()


def exercice_4():
    """Nuage de points : durée en fonction de la distance."""
    x = [2, 5, 7, 3, 10, 4]
    y = [5, 12, 15, 7, 22, 9]
    plt.scatter(x, y, marker="*")
    plt.title("Nuage de points")
    plt.xlabel("Distances (km)")
    plt.ylabel("Durée (mins)")
    plt.show()


def exercice_5():
    """Courbe et nuage de points sur le même graphique."""
    x = [1, 2, 3, 4, 5, 6, 7]
    y = [3, 4.5, 6, 7, 9, 10, 12]
    plt.plot(x, y)
    plt.xlabel("Jours")
    plt.ylabel("Hauteur")
    plt.scatter(x, y, marker="x")
    plt.show()


def exercice_6():
    """Courbe de f(x) = |x| construite avec une boucle."""
    x = []
    y = []

    for i in range(-5, 6):  # entiers de -5 à 5
        x.append(i)
        y.append(abs(i))

    plt.plot(x, y, color="royalblue", linewidth=2, marker="o", label="f(x) = |x|")
    plt.title("Courbe de f(x) = |x|")
    plt.xlabel("x")
    plt.ylabel("f(x)")
    plt.grid(True, linestyle="--", alpha=0.6)
    plt.legend()
    plt.show()


def exercice_7():
    """Diagramme en barres : nombre de livres lus par mois."""
    mois = ["Jan", "Fév", "Mar", "Avr", "Mai", "Jun",
            "Jul", "Aoû", "Sep", "Oct", "Nov", "Déc"]
    livres = [2, 1, 3, 4, 2, 0, 5, 3, 2, 1, 4, 3]

    # Couleurs selon le nombre de livres
    couleurs = []
    for n in livres:
        if n == 0:
            couleurs.append("tomato")
        elif n <= 2:
            couleurs.append("skyblue")
        else:
            couleurs.append("royalblue")

    # Tracé
    plt.figure(figsize=(10, 5))
    barres = plt.bar(mois, livres, color=couleurs, edgecolor="white", linewidth=0.8)

    # Afficher la valeur au-dessus de chaque barre
    for barre, valeur in zip(barres, livres):
        plt.text(barre.get_x() + barre.get_width() / 2,
                 barre.get_height() + 0.1,
                 str(valeur),
                 ha="center", fontsize=11, fontweight="bold")

    # Mise en forme
    plt.title("Nombre de livres lus par mois", fontsize=14)
    plt.xlabel("Mois")
    plt.ylabel("Nombre de livres")
    plt.ylim(0, 7)
    plt.grid(axis="y", linestyle="--", alpha=0.6)
    plt.tight_layout()
    plt.savefig(os.path.join(DOSSIER_IMAGES, "histogramme_livres.png"))
    plt.show()

    # Statistiques
    print(f"Total annuel  : {sum(livres)} livres")
    print(f"Moyenne/mois  : {sum(livres)/len(livres):.1f} livres")
    print(f"Meilleur mois : {mois[livres.index(max(livres))]} ({max(livres)} livres)")


def exercice_8():
    """Fonction définie par morceaux : x² si x < 0, x + 1 si x >= 0."""
    x_neg, y_neg = [], []  # partie x < 0  -> f(x) = x²
    x_pos, y_pos = [], []  # partie x >= 0 -> f(x) = x + 1

    for i in range(-50, 51):
        val = i / 10

        if val < 0:
            x_neg.append(val)
            y_neg.append(val ** 2)
        else:
            x_pos.append(val)
            y_pos.append(val + 1)

    # Tracé
    plt.figure(figsize=(9, 5))

    plt.plot(x_neg, y_neg, color="royalblue", linewidth=2.5,
             label="f(x) = x²   (x < 0)")
    plt.plot(x_pos, y_pos, color="darkorange", linewidth=2.5,
             label="f(x) = x+1  (x ≥ 0)")

    # Points de jonction en x = 0
    plt.plot(0, 0, "o", color="royalblue", markersize=7)    # limite à gauche
    plt.plot(0, 1, "o", color="darkorange", markersize=7)   # valeur en 0

    # Mise en forme
    plt.title("Fonction définie par morceaux sur [-5, 5]", fontsize=14)
    plt.xlabel("x")
    plt.ylabel("f(x)")
    plt.axhline(0, color="black", linewidth=0.8)
    plt.axvline(0, color="black", linewidth=0.8)
    plt.grid(True, linestyle="--", alpha=0.6)
    plt.legend(fontsize=11)
    plt.tight_layout()
    plt.savefig(os.path.join(DOSSIER_IMAGES, "fonction_morceaux.png"))
    plt.show()


if __name__ == "__main__":
    exemple_carres()
    exemple_carres_et_cubes()
    exercice_1()
    exercice_2()
    exercice_3()
    exercice_4()
    exercice_5()
    exercice_6()
    exercice_7()
    exercice_8()
