etudiants = []

def ajouter_etudiants(nom, notes):
    if not nom.strip():
        raise ValueError("Le nom ne peut pas etre vide")

    if not notes:
        raise ValueError("L'etudiant doit avoir au moins une note")
    if any(note < 0 or note > 20 for note in notes):
        raise ValueError("Les notes doivent etre comprises entre 0 et 20")

    nouvel_etudiant = {
        "id": max([i["id"] for i in etudiants], default=0) + 1,
        "nom": nom,
        "notes": notes,
    }
    etudiants.append(nouvel_etudiant)
    return nouvel_etudiant

def afficher_etudiants():
    if not etudiants:
        print('Aucun etudiant enregistré')
        return
    for etudiant in etudiants:
        print(f"ID:{etudiant['id']}")
        print(f"Nom:{etudiant['nom']}")
        print(f"Notes:{etudiant['notes']}")
        print("-" * 30)

def rechercher_etudiants(id_etudiant):
    for etudiant in etudiants:
        if etudiant['id']==id_etudiant:
            return etudiant
        return None

def calculer_moyenne(id_etudiant):
    etudiant= rechercher_etudiants(id_etudiant)
    if etudiant is None:
        return None
    notes= etudiant['notes']
    if not notes:
        return 0,
    return sum(notes)/len(notes)

def supprimer_etudiant(id_etudiant):
    etudiant= rechercher_etudiants(id_etudiant)
    if etudiant is None:
        return False
    etudiants.remove(etudiant)
    return True









    