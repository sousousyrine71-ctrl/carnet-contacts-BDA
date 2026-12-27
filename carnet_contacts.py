contacts = {}

def ajouter_contact(nom, telephone, email):
    contacts[nom] = {"telephone": telephone, "email": email}
    print(f"Contact {nom} ajouté avec succès.")

def afficher_contacts():
    for nom, infos in contacts.items():
        print(f"- {nom} : {infos['telephone']} | {infos['email']}")

if name == "main":
    ajouter_contact("Syrine", "22123456", "syrine@email.com")
    afficher_contacts()
