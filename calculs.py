"""Logique métier : calcul de moyenne et de mention."""


def moyenne(notes):
    """Retourne la moyenne d'une liste de notes (sur 20), arrondie à 2 décimales."""
    if not notes:
        raise ValueError("La liste de notes est vide")
    for n in notes:
        if n < 0 or n > 20:
            raise ValueError(f"Note invalide : {n} (doit être entre 0 et 20)")
    return round(sum(notes) / len(notes), 2)


def mention(moy):
    """Retourne la mention correspondant à une moyenne."""
    if moy >= 16:
        return "Très bien"
    if moy >= 14:
        return "Bien"
    if moy >= 12:
        return "Assez bien"
    if moy >= 10:
        return "Passable"
    return "Ajourné"
