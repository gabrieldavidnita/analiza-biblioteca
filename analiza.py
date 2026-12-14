import csv


def carte_noua(carte_id: int, titlu: str, autor: str, an: int) -> dict:
    carte_noua={"carte_id":carte_id, "titlu":titlu, "autor":autor, "an":an}
    return carte_noua


def descrie(carte: dict) -> str:
    return f"{carte['titlu']},de {carte['autor']}, {carte['an']}"


def prelungeste(imprumut: dict, zile: int) -> dict:
    imprumut_nou=imprumut.copy()
    imprumut_nou["zile"]=imprumut_nou["zile"]+zile
    return imprumut_nou


def citeste_imprumuturi(nume_fisier: str) -> list:
       imprumuturi=[]
       with open(nume_fisier) as f:
            for rand in csv.DictReader(f):
                rand["id"]=int(rand["id"])
            rand["carte_id"]=int(rand["carte_id"])
            rand["zile"]=int(rand["zile"])
            imprumuturi.append(rand)
       return imprumuturi


def citeste_carti(nume_fisier: str) -> list:
    pass


def total_zile(imprumuturi: list) -> int:
     s=0
     for n in imprumuturi:
        s+=n["zile"]
     return s


def medie_zile(imprumuturi: list) -> float:
    pass

def total_pe(imprumuturi: list, cheie: str) -> dict:
    totaluri={}
    for imprumut in imprumuturi:
        grup=imprumut[cheie]
        if grup in totaluri:
            totaluri[grup]+=imprumut["zile"]
        else:
            totaluri[grup]=imprumut["zile"]
    return totaluri


def carti_dupa_id(carti: list) -> dict:
        index={}
        for carte in carti:
          index[carte["carte_id"]]=carte
        return index


def imprumuturi_cu_carte(imprumuturi: list, carti: list) -> list:
        index=carti_dupa_id(carti)
        legate=[]
        for imprumut in imprumuturi:
            id=imprumut["carte_id"]
        if id in index:
            rand=imprumut.copy()
            rand["titlu"]=index[id]["titlu"]
            rand["gen"]=index[id]["gen"]
            legate.append(rand)
        return legate


def total_pe_gen(imprumuturi: list, carti: list) -> dict:
     legate=imprumuturi_cu_carte(imprumuturi, carti)
     return total_pe(legate, "gen")


def carti_neimprumutate(imprumuturi: list, carti: list) -> list:
    totaluri=total_pe(imprumuturi,"carte_id")
    titluri=[]
    for carte in carti:
        if carte["carte_id"] not in totaluri:
            titluri.append(carte["titlu"])
    return titluri


def vechime(carte: dict) -> str:
    if carte["an"]<1950:
        return "clasica"
    if carte["an"]<2000:
        return "moderna"
    return "noua"



def total_pe_vechime(imprumuturi: list, carti: list) -> dict:
    pass


def imprumuturi_orfane(imprumuturi: list, carti: list) -> list:
    index=carti_dupa_id(carti)
    orfane=[]
    for imprumut in imprumuturi:
        if imprumut["carte_id"] not in index:
            orfane.append(imprumut)
    return orfane


def raport(imprumuturi: list, carti: list, fisier_iesire: str) -> None:
    pass
