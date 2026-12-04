# Exercices sur les boucles (while et for)


def afficher_1_a_20():
    """Affiche les nombres de 1 à 20 avec une boucle while."""
    i = 1
    while i <= 20:
        print(i)
        i += 1


def somme_1_a_100():
    """Calcule la somme des nombres de 1 à 100."""
    somme = 0
    for i in range(1, 101):
        somme += i
    print("La somme des nombres de 1 à 100 est :", somme)


def dix_premiers_pairs():
    """Affiche les 10 premiers nombres pairs."""
    compteur = 0
    nombre = 2
    while compteur < 10:
        print(nombre)
        nombre += 2
        compteur += 1


def compte_a_rebours():
    """Compte à rebours à partir d'un nombre positif."""
    nombre = int(input("Entrez un nombre positif : "))

    if nombre < 0:
        print("Le nombre doit être positif.")
    else:
        while nombre >= 0:
            print(nombre)
            nombre -= 1
        print("Décollage !")


def factorielle():
    """Calcule la factorielle d'un entier positif."""
    n = int(input("Entrez un nombre entier positif : "))

    if n < 0:
        print("Le nombre doit être positif.")
    else:
        resultat = 1
        for i in range(1, n + 1):
            resultat *= i
        print(f"{n}! = {resultat}")


def fibonacci():
    """Affiche les 10 premiers termes de la suite de Fibonacci."""
    a, b = 0, 1
    for i in range(10):
        print(f"F{i} = {a}")
        a, b = b, a + b


def table_de_multiplication():
    """Affiche la table de multiplication de 1 à 10."""
    # En-tête
    print("   ", end="")
    for i in range(1, 11):
        print(f"{i:4}", end="")
    print()
    print("   " + "-" * 40)

    # Corps du tableau
    for i in range(1, 11):
        print(f"{i:2} |", end="")
        for j in range(1, 11):
            print(f"{i * j:4}", end="")
        print()


def nombres_premiers():
    """Affiche les nombres premiers entre 2 et 50."""
    premiers = []

    for n in range(2, 51):
        est_premier = True
        for p in premiers:
            if p * p > n:  # inutile d'aller plus loin
                break
            if n % p == 0:
                est_premier = False
                break
        if est_premier:
            premiers.append(n)

    print("Nombres premiers entre 2 et 50 :")
    print(premiers)


if __name__ == "__main__":
    afficher_1_a_20()
    somme_1_a_100()
    dix_premiers_pairs()
    compte_a_rebours()
    factorielle()
    fibonacci()
    table_de_multiplication()
    nombres_premiers()
