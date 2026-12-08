import csv


def carte_noua(carte_id: int, titlu: str, autor: str, an: int) -> dict:
    pass


def descrie(carte: dict) -> str:
    pass


def prelungeste(imprumut: dict, zile: int) -> dict:
    pass


def citeste_imprumuturi(nume_fisier: str) -> list:
    pass


def citeste_carti(nume_fisier: str) -> list:
    pass


def total_zile(imprumuturi: list) -> int:
    pass


def medie_zile(imprumuturi: list) -> float:
    pass


def total_pe(imprumuturi: list, cheie: str) -> dict:
    pass


def carti_dupa_id(carti: list) -> dict:
    pass


def imprumuturi_cu_carte(imprumuturi: list, carti: list) -> list:
    pass


def total_pe_gen(imprumuturi: list, carti: list) -> dict:
    pass


def carti_neimprumutate(imprumuturi: list, carti: list) -> list:
    pass


def vechime(carte: dict) -> str:
    pass


def total_pe_vechime(imprumuturi: list, carti: list) -> dict:
    pass


def imprumuturi_orfane(imprumuturi: list, carti: list) -> list:
    pass


def raport(imprumuturi: list, carti: list, fisier_iesire: str) -> None:
    pass
