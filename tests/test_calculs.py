import pytest

from calculs import mention, moyenne


def test_moyenne_simple():
    assert moyenne([10, 20]) == 15


def test_moyenne_arrondie():
    assert moyenne([10, 11, 11]) == 10.67


def test_moyenne_liste_vide():
    with pytest.raises(ValueError):
        moyenne([])


def test_moyenne_note_invalide():
    with pytest.raises(ValueError):
        moyenne([12, 25])


@pytest.mark.parametrize(
    "moy, attendu",
    [(18, "Très bien"), (14.5, "Bien"), (12, "Assez bien"), (10, "Passable"), (8, "Ajourné")],
)
def test_mention(moy, attendu):
    assert mention(moy) == attendu
