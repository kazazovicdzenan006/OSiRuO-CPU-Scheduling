
# Funkcija za ispis menija
from Narudzba import Narudzba


def prikaziMeni():
    print("\n---- Sistem za porudzbinu hrane ----")
    print("Izaberite neki od ponudenih algoritama:")
    print("[1] Shortest Job First (SJF - Non-Preemptive)")
    print("[2] Shortest Remaining Time First (SRTF - SJF Preemptive)")
    print("[3] Priority Scheduling Non Preemptive")
    print("[4] Priority Scheduling Preemptive")
    print("[5] Izlaz")


#Funkcija za unos podataka o narudžbama
def unesi_podatke():
    try:
        n = int(input("Unesite ukupan broj narudžbi: ")) 
        lista_narudzbi = []

        for i in range(n):
            print(f"\nPodaci za narudžbu br. {i+1}:")
            # Unosimo vrijeme dolaska i pripreme
            dolazak = int(input(f"Vrijeme dolaska narudžbe (min): "))
            priprema = int(input(f"Vrijeme pripremanja (min): "))
            
            
            nova = Narudzba(i + 1, dolazak, priprema)
            lista_narudzbi.append(nova)
            
        return lista_narudzbi
    except ValueError:
        print("Greška! Molimo unesite cijeli broj.")
        return []






