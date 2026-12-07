"""Logique de résolution des équations du second degré."""

from dataclasses import dataclass
from math import sqrt


@dataclass(frozen=True)
class Resultat:
    """Résultat du calcul d'une équation ax² + bx + c = 0."""

    discriminant: int
    racines: tuple[float, ...]


def resoudre(a: int, b: int, c: int) -> Resultat:
    """Calcule le discriminant et les racines réelles d'une équation.

    Les coefficients doivent être des entiers et ``a`` doit être non nul,
    car l'équation doit être du second degré.
    """
    if any(type(coefficient) is not int for coefficient in (a, b, c)):
        raise TypeError("Les coefficients a, b et c doivent être des entiers.")
    if a == 0:
        raise ValueError("Le coefficient a doit être différent de 0.")

    discriminant = b**2 - 4 * a * c
    if discriminant < 0:
        racines: tuple[float, ...] = ()
    elif discriminant == 0:
        racines = (-b / (2 * a),)
    else:
        racine_discriminant = sqrt(discriminant)
        racines = (
            (-b - racine_discriminant) / (2 * a),
            (-b + racine_discriminant) / (2 * a),
        )

    return Resultat(discriminant=discriminant, racines=racines)

