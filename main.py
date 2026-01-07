liste_depense = []

def depense():
        montant=int(input('Entrez le montant:'))
        categorie=str(input('Entrez la categorie:'))
        description=str(input('Entrez la description:'))

        depense={
        "montant":montant,
        "categorie":categorie,
        "description":description      
        }
        
        liste_depense.append(depense)
        print("Dépense bien ajoutée")


def Afficher_liste():
        
        print("Voici la liste de depense journaliere:" ,liste_depense)


def Calcul_depense():
        somme = 0
        for depense in liste_depense:
            somme = somme +  depense["montant"]
        print(f'La somme des depenses journalières {depense["categorie"]} est de:{somme}')


def categorie_depense():
        list_categorie = {}
        for depense in liste_depense:
            categorie = depense["categorie"]
            montant = depense["montant"]
            list_categorie[categorie] = list_categorie.get(categorie,0) + montant

        for categorie,montant in list_categorie.items():
             print(f'categories:{categorie},totales: {montant}')

 
        


while True:
    print("Bienvenu(e) dans Store ! Veuillez choisir une option:")
    print("1. Ajouter une dépense")
    print("2. Afficher toutes les dépenses")
    print("3. Totales des dépenses")
    print("4. Dépenses par categorie")
    print("5. Quitter")

    choix = input("Entrez une option:")
    if choix == "1":
      depense()
    elif choix == "2":
      Afficher_liste()
    elif choix == "3":
      Calcul_depense()
    elif choix == "4":
      categorie_depense()     
      break
    else:
      print("Choix invalide! Veuiilez saisir un choix valide")

