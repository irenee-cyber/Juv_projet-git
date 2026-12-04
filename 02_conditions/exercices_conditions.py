# Exercices sur les structures conditionnelles (if / elif / else)


def exercice_1():
    """Vérification de l'accès à une ressource."""
    age = int(input("Entrez votre âge : "))
    statut = input("Quel est votre statut ? : ")

    if age > 18 and statut == "étudiant":
        print("Accès autorisé")
    elif age > 25 and statut == "salarié":
        print("Accès autorisé")
    else:
        print("Accès refusé")


def exercice_2():
    """Détection de mots interdits."""
    phrase = input("Écrire une phrase : ")

    if "spam" in phrase or "arnaque" in phrase or "pub" in phrase:
        print("Suspect")
    else:
        print("Phrase correcte")


def exercice_3():
    """Calcul d'une remise."""
    montant = int(input("Quel est le montant de vos achats ? : "))

    if montant >= 100 and montant <= 200:
        remise = montant * (5 / 100)
        print("Le montant à payer est :", montant - remise)
    elif montant > 200:
        remise = montant * (10 / 100)
        print("Le montant à payer est :", montant - remise)
    else:
        print("Non identifié.")


def exercice_4():
    """Conversion d'une note sur 20 en lettre."""
    note = int(input("Écrivez votre note sur 20 : "))

    if note >= 16:
        print("A")
    elif note >= 14 and note < 16:
        print("B")
    elif note >= 12 and note < 14:
        print("C")
    elif note >= 10 and note < 12:
        print("D")
    else:
        print("F")


def exercice_5():
    """Validation d'un mot de passe : au moins 8 caractères dont un chiffre."""
    mot_de_passe = input("Entrez un mot de passe : ")

    contient_chiffre = False
    for caractere in mot_de_passe:
        if caractere.isdigit():
            contient_chiffre = True

    if len(mot_de_passe) >= 8 and contient_chiffre:
        print("Mot de passe valide")
    else:
        print("Mot de passe invalide")


def exercice_6():
    """Comparaison de deux nombres."""
    n = float(input("Entrez le premier nombre : "))
    m = float(input("Entrez le deuxième nombre : "))

    if m == n:
        print("Les nombres sont égaux")
    elif m > n and m - n < 1:
        print("Le plus grand est :", m, "et ils sont à moins de 1 unité l'un de l'autre.")
    elif n > m and n - m < 1:
        print("Le plus grand est :", n, "et ils sont à moins de 1 unité l'un de l'autre.")
    else:
        print("Le plus grand est :", max(m, n))


def exercice_7():
    """Classification selon l'heure."""
    heure = int(input("Entrez l'heure (0 à 23) : "))

    if heure >= 0 and heure <= 6:
        print("Bonne nuit")
    elif heure >= 7 and heure <= 11:
        print("Bonjour")
    elif heure >= 12 and heure <= 18:
        print("Bon après-midi")
    else:
        print("Bonsoir")


def exercice_8():
    """Vérification d'un identifiant."""
    identifiant = input("Entrez votre identifiant : ")

    if identifiant == "" or not identifiant[0].isalpha():
        print("L'identifiant doit commencer par une lettre.")
    elif len(identifiant) < 6:
        print("L'identifiant doit contenir au moins 6 caractères.")
    elif " " in identifiant:
        print("L'identifiant ne doit pas contenir d'espaces.")
    else:
        print("Identifiant valide !")


def exercice_9():
    """Mini formulaire d'inscription."""
    age = int(input("Entrez votre âge : "))
    pays = input("Entrez votre pays : ").strip().capitalize()

    if age > 16 and pays in ["Benin", "Bénin", "Togo"]:
        print("Inscription acceptée. Bienvenue !")
    else:
        if age <= 16:
            print("Vous devez avoir plus de 16 ans pour vous inscrire.")
        else:
            print("Ce service est réservé aux résidents du Bénin ou du Togo.")


def exercice_10():
    """Égalité entre trois entiers."""
    a = int(input("Entrez le premier entier : "))
    b = int(input("Entrez le deuxième entier : "))
    c = int(input("Entrez le troisième entier : "))

    if a == b == c:
        print("Les trois entiers sont tous égaux.")
    elif a == b or b == c or a == c:
        print("Au moins deux entiers sont égaux.")
    else:
        print("Les trois entiers sont tous différents.")


if __name__ == "__main__":
    exercice_1()
    exercice_2()
    exercice_3()
    exercice_4()
    exercice_5()
    exercice_6()
    exercice_7()
    exercice_8()
    exercice_9()
    exercice_10()
