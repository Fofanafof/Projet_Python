import json
from datetime import date, datetime
from textwrap import indent
FICHIER_BIBLIOTHEQUE = "bibliotheque.json"

def charger_livres():
    try:
        with open(FICHIER_BIBLIOTHEQUE, "r", encoding="utf-8") as fichier:
            return json.load(fichier)
    except FileNotFoundError:
        return []
livres=charger_livres()
def ajouter_livre():
    print("====Ajout de livre======")
    titre=input("Donner le titre du livre: ")
    auteur=input("Donner l'auteur: ")
    id_livre=input("Donner l'identifiant du livre: ")
    
    if not id_livre or not titre or not auteur:
        print("Veuillez remplir tous les champs")
        return
    try:
        annee=int(input("Donner l'annee de pub:"))
        
    except ValueError:
        print("L'annee est un chiffre")
        return
    livre={
        "titre": titre,
        "auteur": auteur,
        "Annee_Pub":annee,
        "Identifiant": id_livre,
        "Disponible": True,
        "date_empriunt": None,
        "date_retour": None,
    }
    livres.append(livre)
    sauvegader_livres()
    print("Livre ajoute avec Succes")



def afficher_livres():
    print("==== Catalogue ====")

    if not livres:
        print("Aucun livre trouvé.")
        return

    print("-" * 85)
    print(
        f"{'ID':<12}"
        f"{'Titre':<25}"
        f"{'Auteur':<22}"
        f"{'Année':<10}"
        f"{'Statut':<15}"
        f"{'Date Emprunt':<15}"
        f"{'Date Retour':<15}"
    )
    print("-" * 85)

    for livre in livres:
        statut = "Disponible" if livre["Disponible"] else "Emprunté"
        date_emprunt = livre.get("date_emprunt") or "-"
        date_retour = livre.get("date_retour") or "-"
        print(
            f"{livre['Identifiant']:<12}"
            f"{livre['titre']:<25}"
            f"{livre['auteur']:<22}"
            f"{livre['Annee_Pub']:<10}"
            f"{statut:<15}"
            f"{date_emprunt:<15}"
            f"{date_retour:<15}"
        )

    print("-" * 85)
    
     
def trouver_livre(identifiant):
    for livre in livres:
        if livre["Identifiant"]== identifiant:
            return livre
    return None 


def emprunter_livre():
    identif=input("Donne l'identifiant du livre: ")
    livre=trouver_livre(identif)
    if  livre is None:
        print("Aucun livre trouve")             
    elif not livre["Disponible"]:
        print(f"Ce livre est deja emprunte!")
    else:
        livre["Disponible"]=False
        livre["date_emprunt"]=date.today().isoformat()
        livre["date_retour"]=None
        sauvegader_livres()
        print(f"Livre emprunte avec succes!")

def retourner_livre():
    print("====Retour de livre======")
    identif_R=input("Donner l'identifiant: ")
    livre=trouver_livre(identif_R)
    if livre:
        if livre["Disponible"]==False:
            livre["Disponible"]=True
            livre["date_retour"]=date.today().isoformat()
            sauvegader_livres()
            print("Livre retourne avec succes!")
        else:
            print("Le livre n'est pas emprunte")
    else:
        print("Aucun livre trouve")
        
def sauvegader_livres():
    with open(FICHIER_BIBLIOTHEQUE, "w") as f:
        json.dump(livres, f, ensure_ascii=False, indent=4)
    print("Bibliotheque sauvegardee avec succes!")

while True:
    print("\n1. Ajouter un livre \n2. Afficher Les livres \n3. Emprunter un livre\n4. Retourner un livre\n5. Quitter ")
    choix=input("Faites votre choix: ")

    if choix=="1":
        ajouter_livre()
    elif choix=="2":
        afficher_livres()
    elif choix=="3":
        emprunter_livre()
    elif choix=="4":
        retourner_livre()
    elif choix=="5":
        print("Merci Abientot!!!!")
        break
    else:
        print("Desole choix invalide")
        



    

    