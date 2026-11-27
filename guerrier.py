from personnage import Personnage


class Guerrier(Personnage):
    """Frappe fort (autant que sa force) et son armure absorbe une partie des coups."""

    def __init__(self, nom: str, pv: int, force: int, armure: int = 2) -> None:
        super().__init__(nom, pv)       # le parent s'occupe du nom et des PV
        self._force: int = force
        self._armure: int = armure

    def get_force(self) -> int:
        return self._force

    def get_armure(self) -> int:
        """Retourne le nombre de points de dégâts que l'armure bloque."""
        return self._armure

    def attaquer(self) -> int:
        """Le guerrier inflige un nombre de dégâts égal à sa force."""
        return self._force

    def subir_degats(self, degats: int) -> None:
        """Réduit les dégâts avec l'armure, puis laisse le parent retirer les PV."""
        # L'armure ne peut pas transformer les dégâts en soin.
        degats_apres_armure: int = max(0, degats - self._armure)
        # La méthode du parent empêche les PV de descendre sous zéro.
        super().subir_degats(degats_apres_armure)
