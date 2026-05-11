# tests.py
from Algoritmi import sjf_non_preemptive
from Narudzba import Narudzba
from Algoritmi import ispisi_rezultate

def testiraj_sjf():
    print("\nAutomatizovani test za SJF (Non-Preemptive):")

    podaci = [
        Narudzba(1, 0, 7),
        Narudzba(2, 6, 3),
        Narudzba(3, 1, 6),
        Narudzba(4, 13, 7),
        Narudzba(5, 3, 9)
    ]
    rezultati = sjf_non_preemptive(podaci)
    ispisi_rezultate(rezultati)