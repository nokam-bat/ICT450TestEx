# test_calcul_prix_complement.py
# COMPLÉMENT : ce fichier n'est PAS fourni par le corrigé Moodle (qui ne contient que la fonction).
# Il teste la fonction du corrigé Moodle (copiée dans calcul_prix.py) dans l'ordre de l'énoncé.
# Lancer depuis ce dossier :  pytest -v
import pytest
from calcul_prix import calculerPrixAvecRemise


# 1. Test de base
def test_remise_10_pourcent_sur_200():
    # Arrange
    totalHT, remise = 200, 10
    # Act
    resultat = calculerPrixAvecRemise(totalHT, remise)
    # Assert
    assert resultat == 180


# 2. Cas limites
def test_remise_0_pourcent_prix_inchange():
    assert calculerPrixAvecRemise(200, 0) == 200


def test_totalHT_0_donne_0():
    assert calculerPrixAvecRemise(0, 10) == 0


# 3. Gestion des erreurs
def test_remise_negative_leve_ValueError():
    with pytest.raises(ValueError):
        calculerPrixAvecRemise(200, -5)


def test_remise_superieure_100_leve_ValueError():
    with pytest.raises(ValueError):
        calculerPrixAvecRemise(200, 150)


def test_type_incorrect_leve_TypeError():
    with pytest.raises(TypeError):
        calculerPrixAvecRemise("200", 10)
