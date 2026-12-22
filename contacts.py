import json
from pathlib import Path

TITLE = "Kleio - Gestion de contacts"
FILE = Path(__file__).with_name(
    "contacts.json"
)  # place le fichier de sauvegarde à côté du script Python.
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
    return "".join(
        f"\n{i}\t{option}." for i, option in enumerate(MENU_OPTIONS, start=1)
    )


def __select_menu() -> int:  # Refactoring SOC
    """ """
    while True:
        sel = input("Votre choix > ")
        if sel.isdecimal() and int(sel) <= len(MENU_OPTIONS):
            return int(sel)


def __ask_for_id(contacts: list[dict]):
    """ """
    valid_ids = {c["id"] for c in contacts}
    while True:
        try:
            contact_id = int(input("Entrez l’id > "))
            if contact_id in valid_ids:
                return contact_id
            else:
                print("Id inexistant")
        except ValueError:
            print("Veuillez réessayer")


def __find_by_id(id: int, contacts: list[dict]):
    """ """
    return next((c for c in contacts if c["id"] == id), None)


def __find_by_name(contacts: list[dict], search: str) -> list[dict]:
    """ """
    search = search.lower()
    return [
        c
        for c in contacts
        if search in c["fname"].lower() or search in c["lname"].lower()
    ]


def __next_id(contacts: list[dict]) -> int:
    """ """
    return max([c for c in contacts["id"]]) + 1


def __make_contact(id: int, fname: str, lname: str, email: str) -> dict:
    """ """
    if not lname.strip():
        raise ValueError("Le nom est obligatoire")
    if "@" not in email or "." not in email:
        raise ValueError("Adresse email incorrecte")

    return {"id": id, "fname": fname, "lname": lname, "email": email}


def __show_contact_details(contact: dict):
    """ """
    print(contact["id"])
    print(f"{contact['lname'].upper()}")
    print(contact["fname"])
    print(contact["email"])


def __replace_contact(contacts: list[dict], old: dict, new: dict):
    """ """
    contacts[contacts.index(old)] = new


def __delete_contact(contacts: list[dict], id: int):
    """ """
    contacts[:] = [c for c in contacts if c["id"] != id]


def __save_contacts(contacts: list[dict]):
    """ """
    FILE.write_text(
        json.dumps(contacts, ensure_ascii=False, indent=2), encoding="utf-8"
    )


def __load_contacts() -> list[dict]:
    """ """
    if not FILE.exists():
        return []
    return json.loads(FILE.read_text(encoding="utf-8"))


def run_app(contacts: list[dict]):  # Composition du menu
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
                find_contacts(contacts)
            case 4:
                add_contact(contacts)
            case 5:
                edit_contact(contacts)
            case 6:
                remove_contact(contacts)
            case 0:
                print("Au revoir")
            case _:
                print("Choix invalide")


def show_all_contacts(contacts: list[dict]):
    """ """
    for contact in contacts:
        print(f"{contact['id']} — {contact['lname'].upper()} {contact['lname']} ")


def find_contacts(contacts: list[dict]):
    """ """
    search = input("Chercher par nom/prénom > ")
    found = __find_by_name(contacts, search)
    show_all_contacts(found)


def show_contact(contacts: list[dict]):
    """ """
    id = __ask_for_id(contacts)
    found = __find_by_id(id, contacts)
    __show_contact_details(found)


def add_contact(contacts: list[dict]):
    """ """
    id = __next_id(contacts)
    fname = input("Entrez le prénom > ")
    lname = input("Entrez le nom > ")
    email = input("Entrez l’adresse email > ")

    try:
        contact = __make_contact(id, fname, lname, email)
    except ValueError as e:
        print(e)
        return
    contacts.append(contact)
    __show_contact_details(contact)


def edit_contact(contact: list[dict]):
    """ """
    id = __ask_for_id(contacts)
    old = __find_by_id(id, contacts)

    fname = input(f"Prénom [{old['fname']}] > ") or old["fname"]
    lname = input(f"Nom [{old['lname']}] > ") or old["lname"]
    email = input(f"Email [{old['email']}] > ") or old["email"]

    try:
        new = __make_contact(id, fname, lname, email)
    except ValueError as e:
        print(e)
        return

    __replace_contact(contacts, old, new)

    __show_contact_details(new)


def remove_contact(contacts: list[dict]):  # Répétition de code: DRY !
    """ """
    id = __ask_for_id(contacts)
    __delete_contact(contacts, id)


if __name__ == "__main__":
    # Création de dummies
    contacts: list[dict] = __load_contacts()
    run_app(contacts)
    __save_contacts(contacts)
