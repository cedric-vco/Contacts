def menu():  # SOC, Séparation de la construction et de l’affichage
    print("Kleio - Gestion de contacts".center(100))  # SPOT
    print(("~" * 27).center(100))
    print("""
        \r1.\tVoir tous les contacts.
        \r2.\tAfficher un contact.
        \r3.\tRechercher un contact.
        \r4.\tAjouter un contact.
        \r5.\tModifier un contact.
        \r6\tSupprimer un contact.
        \n0.\tQuitter.
        """)


if __name__ == "__main__":
    menu()
