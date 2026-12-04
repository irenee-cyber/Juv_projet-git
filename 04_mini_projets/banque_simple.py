# BanqueSimple : petit programme de gestion de compte (solde, dépôt, retrait, historique)


# ── Fonctions utilitaires ────────────────────────────────────
def afficher_menu():
    print("\n╔══════════════════════════════╗")
    print("║      🏦 MENU PRINCIPAL        ║")
    print("╠══════════════════════════════╣")
    print("║  1. Consulter le solde       ║")
    print("║  2. Effectuer un dépôt       ║")
    print("║  3. Effectuer un retrait     ║")
    print("║  4. Voir l'historique        ║")
    print("║  5. Quitter                  ║")
    print("╚══════════════════════════════╝")


def afficher_solde(solde):
    print(f"\n💰 Solde actuel : {solde} FCFA")


def deposer(solde, historique):
    montant = int(input("\nMontant à déposer (FCFA) : "))
    if montant <= 0:
        print("❌ Le montant doit être positif.")
        return solde  # on repart sans modifier
    solde += montant
    historique.append(f"✅ Dépôt       : +{montant} FCFA  → Solde : {solde} FCFA")
    print(f"✅ Dépôt de {montant} FCFA effectué avec succès.")
    return solde


def retirer(solde, historique):
    montant = int(input("\nMontant à retirer (FCFA) : "))
    if montant <= 0:
        print("❌ Le montant doit être positif.")
        return solde
    if montant > solde:
        print("❌ Solde insuffisant.")
        historique.append(f"⛔ Retrait refusé : -{montant} FCFA  (solde insuffisant)")
        return solde
    solde -= montant
    historique.append(f"🔻 Retrait      : -{montant} FCFA  → Solde : {solde} FCFA")
    print(f"✅ Retrait de {montant} FCFA effectué avec succès.")
    return solde


def afficher_historique(historique):
    print("\n📋 ── Historique des transactions ──")
    if not historique:
        print("   Aucune transaction enregistrée.")
        return
    for i, transaction in enumerate(historique, 1):
        print(f"   {i}. {transaction}")


# ── Programme principal ──────────────────────────────────────
def main():
    solde = 1000
    historique = []

    print("╔══════════════════════════════╗")
    print("║  Bienvenue à la BanqueSimple ║")
    print("╚══════════════════════════════╝")
    print(f"   Solde initial : {solde} FCFA")

    while True:
        afficher_menu()
        choix = input("\nVotre choix (1-5) : ").strip()

        if choix == "1":
            afficher_solde(solde)
        elif choix == "2":
            solde = deposer(solde, historique)
        elif choix == "3":
            solde = retirer(solde, historique)
        elif choix == "4":
            afficher_historique(historique)
        elif choix == "5":
            print("\nMerci d'avoir utilisé BanqueSimple. Au revoir !")
            break
        else:
            print("Choix invalide, veuillez entrer un nombre entre 1 et 5.")
            continue  # retourne directement au début de la boucle


if __name__ == "__main__":
    main()
