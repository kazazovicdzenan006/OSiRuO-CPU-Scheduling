# Funkcija za ispis menija
def prikaziMeni():
    print("\n---- Sistem za porudzbinu hrane ----")
    print("Izaberite neki od ponudenih algoritama:")
    print("[1] Shortest Job First (SJF - Non-Preemptive)")
    print("[2] Shortest Remaining Time First (SRTF - SJF Preemptive)")
    print("[3] Priority Scheduling")
    print("[4] Izlaz")

def main():

    # Glavni prikaz menija aplikacije
    while True: 
        prikaziMeni()
        izbor = input("Vas izbor: ")
        if izbor == '1':
            print("Pokrećem SJF (Non-Preemptive)...")
        elif izbor == '2':
            print("Pokrećem SRTF (Preemptive)...")
        elif izbor == '3':
            print("Pokrećem Priority Scheduling...")
        elif izbor == '4':
            print("Izlaz iz aplikacije. Sretno!") 
            break
        else:
            print("Nevalidna opcija, pokušajte ponovo.")

if __name__ == "__main__":
    main()