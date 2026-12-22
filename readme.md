# Gestion de contacts

Le but de l’exercice est de concevoir un logiciel de gestion de contacts simple, en TUI.

## Les mantras

- **KISS**  : _Keep It Simple Stupid_, fais au plus simple.
- **DRY**   : _Don’t Repeat Yourself_, ne te répète pas.
- **YAGNI** : _You Aren’t Gonna Need It_, ne code pas ce dont tu n’as pas besoin.
- **RTFM**  : _Read The F… Manual_, lis la doc.
- **WTFM**  : _Write The F… Manual_, écris la doc (pour que d’autre la lise…).
- **SPOT**  : _Single Point Of Truth_, un seul point de vérité (pas de _hard code_).
- **SOC**   : _Separation of Concerns_, chaque fonction a une responsabilité.
## Dictionnaire de données

Le stockage en mémoire se fait via une _liste_ de **dicts**:

- id
- nom
- prenom
- email

## Actions de l’application

Les actions s’afficheront dans un **menu de sélection**

- [x] Afficher le menu.
- [x] Créer le sélecteur.
- [x] Voir tous les contacts.
- [x] Afficher les détails d’un contact.
- [x] Trouver un contact (par son nom).
- [x] Ajouter un contact.
- [x] Modifier un contact.
- [x] Supprimer un contact.
- [ ] Sauvegarder les données (persistance).
- [ ] Charger les données.

Chaque action sera gérée par des **fonctions** spécialisées.

## Affichage du menu

Prototypage de la TUI:

```
Gestion de contacts
~~~~~~~~~~~~~~~~~~~
1.  Voir tous les contacts
2.  Afficher les détails d’un contact
3.  Rechercher un contact
4.  Ajouter un contact
5.  Modifier un contact
6.  Supprimer un contact

0.  Quitter
```

> [!NOTE]
> La TUI est susceptible d’être modifiée.

## Gestion de la sélection du menu
Il est nécessaire de créer une fonction qui vérifie l’entrée utilisateur pour la sélection dans le menu.

## Voir tous les contacts
Une question se pose : _comment_ stocker les contacts ?

## Afficher les détails d’un contact
L’intérêt ici est de passer l’*id* (existant) d’un contact afin d’afficher toute la fiche contact.

## Chercher un contact par son nom
La fonction doit renvoyer **tous** les contacts dont le *nom* ou le *prénom* contient la recherche.

## Ajouter un contact
La fonction doit créer un dictionnaire puis l’ajouter à la liste. L’*id* doit être censément unique.
Il serait également nécessaire de vérifier que l’on rentre a minima un **lname** et un **email**.
=> extraction de __show_contact_details.

## Modification de contact
Il s'agit de retrouver le contact à modifier, de mettre à jour ses valeurs, puis de le remplacer dans la liste. Les fonctions déjà écrites peuvent être réutilisées pour y parvenir.

## Supprimer un contact
Il s’agit de supprimer le contact en fonction de l’id dans la liste.

## Persistence
Ajouter la sauvegarde et le chargement. Pour le format, nous allons prendre un fichier ouvert tel que le **JSON**.

## Améliorations (demande des *librairies*)
- ajouter *colorama* pour ajouter des couleurs.
- utiliser *TypedDict* pour le typage plus fin.
- passer en *POO* pour supprimer la contrainte de passer `contacts` dans toutes les fonctions.

