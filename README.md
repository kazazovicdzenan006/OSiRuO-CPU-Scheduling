# Projektni zadatak: Automatizirani sistem za porudžbu hrane

Ovaj projekat predstavlja implementaciju različitih algoritama za raspoređivanje procesa (CPU Scheduling) primijenjenih na optimizaciju rada restorana.

## Opis zadatka
Sistem omogućava simulaciju naručivanja hrane koristeći sljedeće algoritme:
1. **Shortest Job First (SJF - Non-Preemptive)**: Za dostavu hrane na kućnu adresu.
2. **Shortest Remaining Time First (SRTF)**: Za efikasnije upravljanje pripremom hrane.
3. **Priority Scheduling (Non-Preemptive i Preemptive)**: Raspoređivanje na osnovu tipa korisnika (ponijeti, restoran, dostava).
4. **Round Robin**: Kvantizirani raspored kojim se dijeli vrijeme pripreme na kraće intervale.

## Tehničke informacije
* **Jezik**: Python
* **Tip aplikacije**: Konzola

## Bonus segmenti koji su implementirani, a nisu traženi u projektnom zadatku
- Interaktivni meni s dvije glavne opcije: ručni unos podataka i automatsko testiranje.
- Implementiran Priority Scheduling Preemptive 
- Implementiran Round Robin algoritam.
- Automatsko testiranje koristi **3 iste skupine podataka** za sve algoritme (testove možete vidjeti ovdje: [Helpers/test.py](Helpers/test.py)).
- Ručni unos podržava unos prioriteta za Priority algoritme i kvant za Round Robin.

## Važni fajlovi
- `main.py` — glavni program i interaktivni meni. (Pokretanje ručno ili za testiranje)
- [Algoritmi.py](Algoritmi.py) — implementacije SJF, SRTF, Priority (non/preemptive), Round Robin i funkcija za ispis rezultata.
- [Helpers/PomocneFunkcije.py](Helpers/PomocneFunkcije.py) — pomoćne funkcije za prikaz menija i unos podataka.
- [Helpers/test.py](Helpers/test.py) — automatizirani testovi i zajednički test setovi.
- [Narudzba.py](Narudzba.py) — model `Narudzba` i `TipPrioriteta` enum.

## Uputstva za pokretanje

Preduvjeti: instaliran Python 3 (preporučeno 3.8+).

- Pokretanje glavnog programa (interaktivni meni):

```powershell
python main.py
```

	- U glavnom meniju izaberite:
		- `1` — Rucni unos podataka: slijedite upite za broj narudžbi, vremena dolaska/pripreme, i (ako je potrebno) prioritet ili kvant.
		- `2` — Automatsko testiranje: zatim izaberite algoritam da se pokrenu tri unaprijed definirana seta podataka.
		- `3` — Izlaz.

- Pokretanje automatiziranih testova direktno (primjer pokretanja samo Round Robin testa):

```powershell
python -c "import Helpers.test as t; t.testiraj_round_robin()"
```

- Pokretanje svih testova iz komandne linije (primjer):

```powershell
python -c "import Helpers.test as t; t.testiraj_sjf(); t.testiraj_srtf(); t.testiraj_priority_non_preemptive(); t.testiraj_priority_preemptive(); t.testiraj_round_robin()"
```

## Napomene
- Automatski testovi koriste iste skupove podataka kako bi se omogućila direktna usporedba performansi i metrika (prosječno vrijeme čekanja i TAT) između algoritama.
- Zadani kvant za Round Robin u automatiziranim testovima je 3 minute; pri ručnom unosu možete postaviti vlastiti kvant.

## Autor
Kazazović Dženan

Student: Softversko inženjerstvo, Politehnički fakultet Univerziteta u Zenici

Predmet: Operativni sistemi i računarstvo u oblaku




---




# English version of Readme

# Project assignment: Automated food ordering system

This project implements several process scheduling algorithms (CPU Scheduling) applied to restaurant order processing.

## Task description
The system allows simulating food ordering using the following algorithms:
1. **Shortest Job First (SJF - Non-Preemptive)**: For food delivery.
2. **Shortest Remaining Time First (SRTF)**: For more efficient food preparation management.
3. **Priority Scheduling (Non-Preemptive and Preemptive)**: Scheduling based on customer type (takeaway, restaurant, delivery).
4. **Round Robin**: Time-sliced scheduling that divides preparation time into shorter intervals.

## Technical information
* **Language**: Python
* **Application type**: Console

## Added features
- Interactive menu with two main options: manual data entry and automated testing.
- Implemented Priority Scheduling Preemptive.
- Implemented Round Robin algorithm.
- Automated tests use **3 identical data sets** for all algorithms (see [Helpers/test.py](Helpers/test.py)).
- Manual input supports priority entry for Priority algorithms and quantum entry for Round Robin.

## Important files
- `main.py` — main program and interactive menu. (Run manually or for testing)
- [Algoritmi.py](Algoritmi.py) — implementations of SJF, SRTF, Priority (non/preemptive), Round Robin and result formatting.
- [Helpers/PomocneFunkcije.py](Helpers/PomocneFunkcije.py) — helper functions for menu display and data entry.
- [Helpers/test.py](Helpers/test.py) — automated tests and shared test data sets.
- [Narudzba.py](Narudzba.py) — `Narudzba` model and `TipPrioriteta` enum.

## Running instructions

Prerequisite: installed Python 3 (recommended 3.8+).

- Run the main program (interactive menu):

```powershell
python main.py
```

  - In the main menu choose:
    - `1` — Manual data entry: follow prompts for number of orders, arrival/preparation times, and (if needed) priority or quantum.
    - `2` — Automated testing: then choose an algorithm to run three predefined data sets.
    - `3` — Exit.

- Run automated tests directly (example for Round Robin):

```powershell
python -c "import Helpers.test as t; t.testiraj_round_robin()"
```

- Run all tests from the command line (example):

```powershell
python -c "import Helpers.test as t; t.testiraj_sjf(); t.testiraj_srtf(); t.testiraj_priority_non_preemptive(); t.testiraj_priority_preemptive(); t.testiraj_round_robin()"
```

## Notes
- Automated tests use the same data sets to enable direct comparison of performance and metrics (average waiting time and TAT) across algorithms.
- The default quantum for Round Robin in automated tests is 3 minutes; manual input can set a custom quantum.

## Author
Kazazović Dženan

Student: Software Engineering, Polytechnic Faculty, University of Zenica

Course: Operating Systems and Cloud Computing
