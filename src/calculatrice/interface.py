"""Interface console de la calculatrice."""

from calculatrice.calcul import Resultat, resoudre


def lire_entier(nom: str, *, non_nul: bool = False) -> int:
    """Demande un entier à l'utilisateur et répète la demande si besoin."""
    while True:
        valeur = input(f"{nom} = ").strip()
        try:
            resultat = int(valeur)
        except ValueError:
            print("Veuillez saisir un nombre entier.")
            continue

        if non_nul and resultat == 0:
            print("a doit être différent de 0 pour une équation du second degré.")
            continue
        return resultat


def formater_resultat(resultat: Resultat) -> str:
    """Construit le texte français à afficher pour le résultat."""
    lignes = [f"Discriminant Delta = {resultat.discriminant}"]
    if resultat.discriminant < 0:
        lignes.append("Pas de solution réelle.")
    elif resultat.discriminant == 0:
        lignes.append(f"Une solution réelle : x = {resultat.racines[0]:g}")
    else:
        lignes.append(f"Deux solutions réelles : x1 = {resultat.racines[0]:g}, x2 = {resultat.racines[1]:g}")
    return "\n".join(lignes)


def lancer() -> None:
    """Lance l'application console."""
    print("Calculatrice d'équations du second degré : ax^2 + bx + c = 0")
    a = lire_entier("a", non_nul=True)
    b = lire_entier("b")
    c = lire_entier("c")
    print(formater_resultat(resoudre(a, b, c)))

