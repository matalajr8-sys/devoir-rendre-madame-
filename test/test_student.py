import pytest
from src.student import*

@pytest.fixture(autouse=True)
def nettoyer_etudiants():
    etudiants.clear()

def test_ajout():
    etudiant = ajouter_etudiants('Aminata',[12,15,16])
    assert etudiant ['nom']=='Aminata'
    assert etudiant ['notes']==[12,15,16]
    assert etudiant ['id']== 1

def test_recherche():
    ajouter_etudiants('Moussa',[14,16])
    resultat =rechercher_etudiants(1)
    assert resultat['nom']=='Moussa'

def test_moyenne():
    ajouter_etudiants('Marcelle',[10,15,20])
    moyenne = calculer_moyenne(1)
    assert moyenne== 15

def test_suppression():
    ajouter_etudiants('Christ', [10,13])
    resultat= supprimer_etudiant(1)
    assert resultat is True 
    assert rechercher_etudiants (1) is None

def test_nom_vide():
    with pytest.raises(ValueError):
        ajouter_etudiants('',[10,11])

