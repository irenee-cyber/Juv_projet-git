# Exercices sur les boucles : tables, validation de saisie, sommes, break et continue


def table_de_multiplication_dirigee():
    """Table de multiplication d'un entier choisi par l'utilisateur."""
    print("Table de multiplication dirigée :")
    n = int(input("Entrez un entier : "))
    for i in range(11):
        print(n, "x", i, "=", n * i)


def tables_de_multiplication_12():
    """Toutes les tables de multiplication de 0 à 12."""
    print("Tables de multiplication")
    for i in range(13):
        for j in range(13):
            print(i, "x", j, "=", i * j)


def rectangle_d_etoiles():
    """Dessine un rectangle d'étoiles à partir d'une longueur et d'une largeur."""
    print("Construction d'un rectangle")
    longueur = int(input("Entrez la longueur : "))
    largeur = int(input("Entrez la largeur : "))

    for i in range(longueur):
        for j in range(largeur):
            print("*", end="")
        print()


def entier_entre_10_et_20():
    """Demande un entier jusqu'à ce qu'il soit compris entre 10 et 20."""
    n = int(input("Entrez un entier compris entre 10 et 20 : "))
    while n < 10 or n > 20:
        if n < 10:
            print("Nombre inférieur à 10")
        else:
            print("Nombre supérieur à 20")
        n = int(input("Entrez un entier compris entre 10 et 20 : "))
    print("Vérifié")


def somme_de_1_a_n():
    """Somme des entiers de 1 à n (n doit être supérieur à 1)."""
    n = int(input("Veuillez écrire un nombre supérieur à 1 : "))
    while n <= 1:
        print("Invalide")
        n = int(input("Veuillez écrire un nombre supérieur à 1 : "))

    s = 0
    i = 1
    while i <= n:
        s = s + i
        i = i + 1
    print("Somme =", s)


def somme_avec_arret():
    """Somme de 8 nombres au maximum ; la saisie s'arrête dès qu'un nombre est négatif."""
    s = 0
    for i in range(8):
        print("Entrez le nombre", i + 1, ":", end="")
        N = int(input())
        if N < 0:
            break
        else:
            s += N
    print("La somme =", s)


def affichages_avec_range():
    """Quelques affichages avec range, continue et un compte à rebours."""
    print("Les nombres de 0 à 20 :")
    for i in range(21):
        print(i)

    print("Les nombres pairs de 2 à 200 :")
    for i in range(2, 201):
        if i % 2 == 0:
            print(i)
        else:
            continue

    print("Compte à rebours de 10 à 0 :")
    for i in range(11):
        n = 10 - i
        print(n)


def maximum_de_5_nombres():
    """Lit 5 nombres et affiche le plus grand."""
    maximum = None
    for i in range(1, 6):
        print("Entrez n", i, ":", end="")
        n = int(input())
        if maximum is None or n > maximum:
            maximum = n
    print("Le plus grand nombre est :", maximum)


if __name__ == "__main__":
    table_de_multiplication_dirigee()
    tables_de_multiplication_12()
    rectangle_d_etoiles()
    entier_entre_10_et_20()
    somme_de_1_a_n()
    somme_avec_arret()
    affichages_avec_range()
    maximum_de_5_nombres()
