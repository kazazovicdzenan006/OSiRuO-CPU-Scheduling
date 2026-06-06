from Narudzba import Narudzba, TipPrioriteta


def prikazi_glavni_meni():
    print("\n---- Sistem za porudzbinu hrane ----")
    print("[1] Rucni unos podataka")
    print("[2] Automatsko testiranje")
    print("[3] Izlaz")


def prikazi_algoritmi_meni():
    print("\nIzaberite algoritam:")
    print("[1] Shortest Job First (SJF - Non-Preemptive)")
    print("[2] Shortest Remaining Time First (SRTF - SJF Preemptive)")
    print("[3] Priority Scheduling (Non-Preemptive)")
    print("[4] Priority Scheduling (Preemptive)")
    print("[5] Round Robin")


def prikaziMeni():
    prikazi_algoritmi_meni()


def unesi_podatke(require_prioritet=False):
    try:
        n = int(input("Unesite ukupan broj narudzbi: "))
        lista_narudzbi = []

        for i in range(n):
            print(f"\nPodaci za narudzbu br. {i + 1}:")
            dolazak = int(input("Vrijeme dolaska narudzbe (min): "))
            priprema = int(input("Vrijeme pripremanja (min): "))

            if require_prioritet:
                prioritet = unesi_prioritet()
            else:
                prioritet = TipPrioriteta.DOSTAVA

            nova = Narudzba(i + 1, dolazak, priprema, prioritet)
            lista_narudzbi.append(nova)

        return lista_narudzbi
    except ValueError:
        print("Greska! Molimo unesite cijeli broj.")
        return []


def unesi_prioritet():
    print("Unesite prioritet narudzbe:")
    print("[0] PONIJETI")
    print("[1] RESTORAN")
    print("[2] DOSTAVA")
    izbor = input("Prioritet: ").strip()

    if izbor == '0':
        return TipPrioriteta.PONIJETI
    if izbor == '1':
        return TipPrioriteta.RESTORAN
    if izbor == '2':
        return TipPrioriteta.DOSTAVA

    print("Nevalidan prioritet, postavljen je DOSTAVA.")
    return TipPrioriteta.DOSTAVA


def unesi_quantum():
    try:
        quantum = int(input("Unesite kvant vremena za Round Robin (min): "))
        if quantum <= 0:
            print("Kvant mora biti veći od nule. Koristim kvant 1.")
            return 1
        return quantum
    except ValueError:
        print("Greska! Koristim kvant 1.")
        return 1


