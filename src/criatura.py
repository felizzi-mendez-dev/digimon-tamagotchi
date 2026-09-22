class Criatura:
    def __init__(self, nombre, hambre=50, energia=50, higiene=50, felicidad=50):
        self.nombre = nombre
        self.hambre = hambre
        self.energia = energia
        self.higiene = higiene
        self.felicidad = felicidad
        self.viva = True

    def _limitar(self, valor):
        return max(0, min(100, valor))

    def tick(self):
        self.hambre = self._limitar(self.hambre - 5)
        self.energia = self._limitar(self.energia - 3)
        self.higiene = self._limitar(self.higiene - 4)
        if self.hambre == 0 or self.energia == 0:
            self.felicidad = self._limitar(self.felicidad - 10)
        else:
            self.felicidad = self._limitar(self.felicidad - 2)
        if self.felicidad == 0 and self.hambre == 0:
            self.viva = False

    def estado(self):
        return {
            "nombre": self.nombre,
            "hambre": self.hambre,
            "energia": self.energia,
            "higiene": self.higiene,
            "felicidad": self.felicidad,
            "viva": self.viva,
        }

    def __str__(self):
        return (f"{self.nombre} | Hambre: {self.hambre} | Energia: {self.energia} "
                f"| Higiene: {self.higiene} | Felicidad: {self.felicidad}")