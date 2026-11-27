from personnage import Personnage


class Magicien(Personnage):
    """Lance une boule de feu (12 dégâts, coûte 5 de mana). Sans assez de mana : coup de bâton (2 dégâts)."""

    def __init__(self, nom: str, pv: int, mana: int) -> None:
        # Le parent initialise le nom et les points de vie.
        super().__init__(nom, pv)
        # Le mana de départ est aussi la quantité maximale que le magicien peut avoir.
        self._mana: int = mana
        self._mana_max: int = mana

    def get_mana(self) -> int:
        """Retourne la quantité de mana restante."""
        return self._mana

    def attaquer(self) -> int:
        """Lance une boule de feu si le mana suffit, sinon frappe avec son bâton."""
        if self._mana >= 5:
            # La boule de feu coûte 5 points de mana et inflige 12 dégâts.
            self._mana -= 5
            return 12
        # Sans assez de mana, le magicien fait une attaque faible sans coût.
        return 2

    def boire_potion(self) -> None:
        """Soigne le magicien et restaure tout son mana."""
        # Le parent applique le soin habituel de 15 PV, sans dépasser le maximum.
        super().boire_potion()
        # Une potion rend aussi au magicien tout son mana.
        self._mana = self._mana_max

    def __str__(self) -> str:
        """Affiche les informations de vie héritées et le mana restant."""
        return f"{super().__str__()} [{self._mana} mana]"
