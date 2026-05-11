
from Helpers.PomocneFunkcije import prikaziMeni, unesi_podatke
from Helpers.test import testiraj_sjf

#Glavni meni aplikacije
def meni():
    while True:
        prikaziMeni()
        izbor = input("Vas izbor: ")
        if izbor == '1':
            testiraj_sjf()

        elif izbor == '2':
            print("Pokrećem SRTF (Preemptive)...")
        elif izbor == '3':
            print("Pokrećem Priority Scheduling...")
        elif izbor == '4':
            print("Izlaz iz aplikacije. Sretno!")
            break
        else:
            print("Nevalidna opcija, pokušajte ponovo.")

def main():

    # Glavni prikaz menija aplikacije
   meni()
if __name__ == "__main__":
    main()