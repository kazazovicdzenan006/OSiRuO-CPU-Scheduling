# tests.py
from Algoritmi import (
    priority_preemptive,
    priority_scheduling,
    sjf_non_preemptive,
    srtf_preemptive,
    round_robin,
)
from Narudzba import Narudzba, TipPrioriteta
from Algoritmi import ispisi_rezultate

TEST_SETS = [
    [
        (1, 0, 8, TipPrioriteta.DOSTAVA),
        (2, 1, 4, TipPrioriteta.PONIJETI),
        (3, 2, 9, TipPrioriteta.RESTORAN),
    ],
    [
        (1, 0, 5, TipPrioriteta.PONIJETI),
        (2, 2, 3, TipPrioriteta.DOSTAVA),
        (3, 4, 1, TipPrioriteta.RESTORAN),
        (4, 5, 7, TipPrioriteta.DOSTAVA),
    ],
    [
        (1, 1, 6, TipPrioriteta.RESTORAN),
        (2, 3, 4, TipPrioriteta.PONIJETI),
        (3, 4, 2, TipPrioriteta.DOSTAVA),
        (4, 6, 5, TipPrioriteta.PONIJETI),
    ],
]


def kopiraj_set(podaci):
    return [Narudzba(id, dolazak, priprema, prioritet) for id, dolazak, priprema, prioritet in podaci]


def pokreni_test(ime, funkcija, quantum=None):
    print(f"\n=== Automatizovani testovi za {ime} ===")
    for index, podaci in enumerate(TEST_SETS, start=1):
        print(f"\n--- Set podataka {index} ---")
        lista = kopiraj_set(podaci)
        if quantum is not None:
            print(f"Kvant vremena: {quantum}")
            rezultati = funkcija(lista, quantum)
        else:
            rezultati = funkcija(lista)
        ispisi_rezultate(rezultati)


def testiraj_sjf():
    pokreni_test("SJF (Non-Preemptive)", sjf_non_preemptive)


def testiraj_srtf():
    pokreni_test("SRTF (Preemptive)", srtf_preemptive)


def testiraj_priority_non_preemptive():
    pokreni_test("Priority Scheduling (Non-Preemptive)", priority_scheduling)


def testiraj_priority_preemptive():
    pokreni_test("Priority Scheduling (Preemptive)", priority_preemptive)


def testiraj_round_robin():
    pokreni_test("Round Robin", round_robin, quantum=3)
