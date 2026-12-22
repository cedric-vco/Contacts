TITLE = "Kleio - Gestion de contacts"
SIZE = 100
MENU_OPTIONS = [
    "Voir tous les contacts",
    "Afficher un contact",
    "Rechercher un contact",
    "Ajouter un contact",
    "Modifier un contact",
    "Supprimer un contact",
]


def __show_menu(menu: str):  # Affichage du menu
    """ """
    print(TITLE.center(SIZE))  # SPOT
    print(("~" * len(TITLE)).center(SIZE))
    print(menu)
    print("\n0.\tQuitter.")


def __build_menu() -> str:  # Génération du menu
    """ """
    m = ""
    for i, option in enumerate(MENU_OPTIONS, start=1):
        m += f"\n{i}\t{option}."
    return m


def __select_menu() -> int:  # Refactoring SOC
    """ """
    while True:
        sel = input("Votre choix > ")
        if sel.isdecimal() and int(sel) <= len(MENU_OPTIONS):
            return int(sel)


def run_app(contacts: list[dict[int, str]]):  # Composition du menu
    """ """
    menu = __build_menu()
    selection = -1

    while selection != 0:
        __show_menu(menu)
        selection = __select_menu()

        match selection:
            case 1:
                show_all_contacts(contacts)
            case 2:
                show_contact(contacts)
            case 3:
                pass
            case 4:
                pass
            case 5:
                pass
            case 6:
                pass
            case 0:
                print("Au revoir")
            case _:
                print("Choix invalide")

def show_all_contacts(contacts: list[dict[int, str]]):
    """ """
    for contact in contacts:
        print(f"{contact['id']} — {contact['lname'].upper()} {contact['lname']} ")

def __ask_for_id(contact: list[dict[int, str]]) -> int:
    """ """
    valid_ids: set[int] = {c["id"] for c in contacts}
    while True:
        try:
            contact_id = int(input("Entrez l’id > "))
            if contact_id in valid_ids:
                return contact_id
            else:
                print("Id inexistant")
        except ValueError:
            print("Veuillez réessayer")


def __find_by_id(id: int, contacts: list[dict[int, str]]) -> dict[int, str] | None:
    return next((c for c in contacts if c["id"] == id), None)


def show_contact(contacts: list[dict[int, str]]):
    """ """
    id = __ask_for_id(contacts)
    found = __find_by_id(id, contacts)

    print(found["id"])
    print(f"{found['lname'].upper()}")
    print(found["fname"])
    print(found["email"])


if __name__ == "__main__":
    # Création de dummies
    contacts: list[dict[int, str]] = [
        {
            "id": 1,
            "fname": "Rocky",
            "lname": "Lémoche",
            "email": "rocky.lemoche@local.lan",
        },
        {"id": 2, "fname": "Anne", "lname": "Onyme", "email": "anne.onyme@local.lan"},
    ]
    run_app(contacts)
