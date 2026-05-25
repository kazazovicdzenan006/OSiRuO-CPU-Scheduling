
from Helpers.PomocneFunkcije import prikaziMeni, unesi_podatke
from Helpers.test import testiraj_priority_non_preemptive, testiraj_priority_preemptive, testiraj_sjf, testiraj_srtf

#Glavni meni aplikacije
def meni():
    while True:
        prikaziMeni()
        izbor = input("Vas izbor: ")
        if izbor == '1':
            testiraj_sjf()

        elif izbor == '2':
            testiraj_srtf()
        elif izbor == '3':
            testiraj_priority_non_preemptive()
        elif izbor == '4':
            testiraj_priority_preemptive()
        elif izbor == '5':
            print("Izlaz iz aplikacije. Sretno!")
            break
        else:
            print("Nevalidna opcija, pokušajte ponovo.")

def main():

    # Glavni prikaz menija aplikacije
   meni()
if __name__ == "__main__":
    main()