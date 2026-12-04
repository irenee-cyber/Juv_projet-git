# Jeu de devinette : trouver le nombre secret entre 1 et 100
import random


def jouer():
    secret = random.randint(1, 100)
    tentatives = 0

    print("🎮 Devinez le nombre secret entre 1 et 100 !")

    while True:
        essai = int(input("Votre proposition : "))
        tentatives += 1

        if essai < secret:
            print("Trop petit, essayez encore.")
        elif essai > secret:
            print("Trop grand, essayez encore.")
        else:
            print(f"Bravo ! Vous avez trouvé {secret} en {tentatives} tentative(s).")
            break


if __name__ == "__main__":
    jouer()
