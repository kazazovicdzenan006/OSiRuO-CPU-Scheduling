
from Helpers.PomocneFunkcije import (
    prikazi_glavni_meni,
    prikazi_algoritmi_meni,
    unesi_podatke,
    unesi_quantum,
)
from Helpers.test import (
    testiraj_priority_non_preemptive,
    testiraj_priority_preemptive,
    testiraj_sjf,
    testiraj_srtf,
    testiraj_round_robin,
)
from Algoritmi import (
    sjf_non_preemptive,
    srtf_preemptive,
    priority_scheduling,
    priority_preemptive,
    round_robin,
)


def odaberi_algoritam():
    prikazi_algoritmi_meni()
    return input("Vas izbor: ").strip()


def pokreni_rucni_unos(izbor):
    if izbor in ['3', '4']:
        lista_narudzbi = unesi_podatke(require_prioritet=True)
    else:
        lista_narudzbi = unesi_podatke()

    if not lista_narudzbi:
        print("Podaci nisu uneseni. Vracam se na glavni meni.")
        return

    if izbor == '1':
        rezultati = sjf_non_preemptive(lista_narudzbi)
    elif izbor == '2':
        rezultati = srtf_preemptive(lista_narudzbi)
    elif izbor == '3':
        rezultati = priority_scheduling(lista_narudzbi)
    elif izbor == '4':
        rezultati = priority_preemptive(lista_narudzbi)
    elif izbor == '5':
        quantum = unesi_quantum()
        rezultati = round_robin(lista_narudzbi, quantum)
    else:
        print("Nevalidna opcija algoritma.")
        return

    from Algoritmi import ispisi_rezultate
    ispisi_rezultate(rezultati)


def pokreni_automatski_test(izbor):
    if izbor == '1':
        testiraj_sjf()
    elif izbor == '2':
        testiraj_srtf()
    elif izbor == '3':
        testiraj_priority_non_preemptive()
    elif izbor == '4':
        testiraj_priority_preemptive()
    elif izbor == '5':
        testiraj_round_robin()
    else:
        print("Nevalidna opcija algoritma.")


def meni():
    while True:
        prikazi_glavni_meni()
        izbor = input("Vas izbor: ").strip()

        if izbor == '1':
            algoritam = odaberi_algoritam()
            pokreni_rucni_unos(algoritam)

        elif izbor == '2':
            algoritam = odaberi_algoritam()
            pokreni_automatski_test(algoritam)

        elif izbor == '3':
            print("Izlaz iz aplikacije. Sretno!")
            break

        else:
            print("Nevalidna opcija, pokušajte ponovo.")


def main():
    meni()


if __name__ == "__main__":
    main()