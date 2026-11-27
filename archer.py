import random

from personnage import Personnage


class Archer(Personnage):
    """Tire des flèches (10 dégâts si le tir réussit). Sans flèche : coup de dague (2 dégâts)."""

    def __init__(self, nom: str, pv: int, dexterite: float, fleches: int) -> None:
        # Le parent initialise le nom et les points de vie.
        super().__init__(nom, pv)
        # La dextérité représente la probabilité de réussir un tir.
        self._dexterite: float = dexterite
        # Le nombre de flèches restant est conservé dans un attribut protégé.
        self._fleches: int = fleches

    def get_fleches(self) -> int:
        """Retourne le nombre de flèches encore disponibles."""
        return self._fleches

    def attaquer(self) -> int:
        """Tire une flèche si possible, sinon attaque avec sa dague."""
        if self._fleches == 0:
            # L'archer garde une attaque faible même lorsqu'il n'a plus de flèches.
            return 2

        # Chaque tir consomme une flèche, qu'il touche ou qu'il rate.
        self._fleches -= 1
        if random.random() < self._dexterite:
            return 10
        return 0

    def __str__(self) -> str:
        """Affiche les points de vie et le nombre de flèches restantes."""
        return f"{super().__str__()} [{self._fleches} flèches]"
