

class Criatura:
    def __init__(self, nombre, hambre=50, energia= 50, higiene=50, felicidad= 50, exp=0):
        self.nombre = nombre
        self.hambre = hambre
        self.energia = energia
        self.higiene = higiene
        self.felicidad = felicidad
        self.viva = True
        self.exp = exp


    def _limitar(self, valor):
            return max(min(valor, 100), 0)


    def tick(self):
        self.hambre = self._limitar(self.hambre -5)
        self.energia = self._limitar(self.energia -3)
        self.felicidad = self._limitar(self.felicidad -4)
        if self.hambre == 0 or self.energia == 0:
            self.felicidad = self._limitar(self.felicidad -10)
        else:
            self.felicidad = self._limitar(self.felicidad -2)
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
            "exp": self.exp
        }


    def __str__(self):
            return (f"{self.nombre} / Hambre:{self.hambre} / "
                    f"Energia:{self.energia} / Experiencia:{self.exp} /"
                    f"Higiene:{self.higiene} / Felicidad:{self.felicidad} / ")


    def buff(self):
        if (self.energia >= 98 and self.hambre >= 98) and (self.higiene >= 98
            and self.exp == 100) and self.viva == True:
            print(f"{self.nombre} esta creciendo")





