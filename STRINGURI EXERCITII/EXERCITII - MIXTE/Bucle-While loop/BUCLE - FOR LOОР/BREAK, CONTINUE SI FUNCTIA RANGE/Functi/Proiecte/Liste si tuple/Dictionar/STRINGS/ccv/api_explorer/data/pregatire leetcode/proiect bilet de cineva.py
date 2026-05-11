class BiletCinema:
    TVA = 0.19
    REDUCERE_STUDENT = 0.5
    NR_BILETE = 0
    NR_SALI = 20

    def __init__(self, film, sala, pret_baza, redus=False):
        self.film = film
        self.sala = sala
        self.pret_baza = pret_baza
        self.redus = redus
        BiletCinema.NR_BILETE += 1

    def descriere(self):
        print(f" {self.film} - sala {self.sala} - {self.total()} lei")

    def total(self):
        pret_final = self.pret_baza
        if self.redus:
            pret_final -= pret_final * BiletCinema.REDUCERE_STUDENT

        pret_final = pret_final + pret_final * BiletCinema.TVA

        return round(pret_final, 2)

    def schimba_sala(self, noua):
        if 1 <= noua <= 20:
            self.sala = noua
            print(f"Sala a fost schimbata")  # ← 12 spații

    @staticmethod
    def valideaza_sala(s):
        return 1 <= s <= 20

    @classmethod
    def from_string(cls, text):
        parti = text.split(",")
        film = parti[0]
        sala = int(parti[1])
        pret_baza = float(parti[2])
        redus = parti[3] == "S"
        return cls(film, sala, pret_baza, redus)


class Bilet3D(BiletCinema):
    Supliment_3D = 5

    def __init__(self, film, sala, pret_baza, redus=False):
        super().__init__(film, sala, pret_baza, redus)

    def total(self):
        pret_final = self.pret_baza
        if self.redus:
            pret_final -= pret_final * BiletCinema.REDUCERE_STUDENT

        pret_final = pret_final + pret_final * BiletCinema.TVA

        return pret_final


if __name__ == "__main__":
    bilet1 = BiletCinema("Baieti de la oras", 4, 10)
    bilet2 = BiletCinema("DR HOUSE", 2, 25)
    bilet3 = BiletCinema("Mihai Bendeac", 4, 15)

    bilet1.descriere()
    bilet2.descriere()

    bilet3.schimba_sala(2)

