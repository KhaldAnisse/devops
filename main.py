"""Script exécuté au stage "Run" du pipeline."""
from calculs import mention, moyenne

if __name__ == "__main__":
    notes = [12, 15.5, 9, 17, 13]
    moy = moyenne(notes)
    print(f"Notes   : {notes}")
    print(f"Moyenne : {moy}")
    print(f"Mention : {mention(moy)}")
