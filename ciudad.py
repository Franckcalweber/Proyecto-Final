
from utils import calcular_distancia


class Ciudad:
    """Representa una ciudad con su ubicación geográfica."""

    def __init__(self, nombre, pais, latitud, longitud):
        """Inicializa los atributos de la ciudad."""
        self.nombre = nombre
        self.pais = pais
        self.latitud = float(latitud)
        self.longitud = float(longitud)

    def distancia_a(self, otra):
        """Calcula y devuelve la distancia en kilómetros."""
        return calcular_distancia(
            self.latitud, self.longitud,
            otra.latitud, otra.longitud
        )

    def __str__(self):
        """Devuelve una representación legible de la ciudad."""
        return (
            f"{self.nombre}, {self.pais} "
            f"({self.latitud:.4f}, {self.longitud:.4f})"
        )



