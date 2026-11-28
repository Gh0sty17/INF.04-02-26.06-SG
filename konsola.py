from datetime import datetime


class Notatka:
    def __init__(self, tytul: str, tresc: str | None = None, wazna: bool = False) -> None:
        self.tytul: str = tytul
        if tresc is None:
            self.tresc: str = ""
            self.wazna: bool = False
        else:
            self.tresc = tresc
            self.wazna = wazna
        self.data_dodania: datetime = datetime.now()

    """
    nazwa: wypisz
    opis: Wyswietla sformatowana notatke wraz z ramka z podkreslnikow, statusem waznosci, trescia oraz data dodania
    parametry: brak
    zwracany typ: brak (None) - metoda nie zwraca wartosci
    autor: Julia
    """
    def wypisz(self) -> None:
        linia = "_" * 20
        naglowek = f"Notatka WAŻNA! {self.tytul}" if self.wazna else f"Notatka {self.tytul}"
        data_sformatowana = self.data_dodania.strftime("%d.%m.%Y %H:%M:%S")

        print(linia)
        print(naglowek)
        print(self.tresc)
        print(data_sformatowana)
        print(linia)


def main() -> None:
    notatka_wazna = Notatka("tenis", "Gra z Ewą w poniedziałek", True)

    tytul_z_klawiatury = input("Podaj tytuł notatki: ")
    notatka_zwykla = Notatka(tytul_z_klawiatury)

    notatka_wazna.wypisz()
    notatka_zwykla.wypisz()


if __name__ == "__main__":
    main()