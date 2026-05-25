# tests.py
from Algoritmi import priority_preemptive, priority_scheduling, sjf_non_preemptive, srtf_preemptive
from Narudzba import Narudzba, TipPrioriteta
from Algoritmi import ispisi_rezultate

def testiraj_sjf():
    print("\nAutomatizovani test za SJF (Non-Preemptive):")

   # podaci = [
     #   Narudzba(1, 0, 7),
    #    Narudzba(2, 6, 3),
     #   Narudzba(3, 1, 6),
     #   Narudzba(4, 13, 7),
     #   Narudzba(5, 3, 9)
   # ]

    podaci = [
        Narudzba(1, 0, 8),  # Stiže u 0, traje 8
        Narudzba(2, 2, 2),  # Stiže u 2, traje 2
        Narudzba(3, 3, 4),  # Stiže u 3, traje 4
    ]
    rezultati = sjf_non_preemptive(podaci)
    ispisi_rezultate(rezultati)



def testiraj_srtf():
    print("\nPokrećem automatizovani test za SRTF (SJF Preemptive)...")
    
    podaci = [
        Narudzba(1, 0, 8),  # Stiže u 0, traje 8
        Narudzba(2, 2, 2),  # Stiže u 2, traje 2
        Narudzba(3, 3, 4),  # Stiže u 3, traje 4
    ]
    
    # Pokrećemo SRTF algoritam koji simulira rad minutu po minutu
    rezultati = srtf_preemptive(podaci)
    
    
    ispisi_rezultate(rezultati)    





def testiraj_priority_non_preemptive():
    print("\n=======================================================")
    print(" Pokrećem test za PRIORITY SCHEDULING (Non-Preemptive)")
    print("=======================================================")
    
  
    podaci = [
        Narudzba(1, 0, 7, TipPrioriteta.DOSTAVA),   
        Narudzba(2, 2, 3, TipPrioriteta.PONIJETI),  
        Narudzba(3, 4, 5, TipPrioriteta.RESTORAN), 
        Narudzba(4, 5, 2, TipPrioriteta.PONIJETI)   
    ]
    
    rezultati = priority_scheduling(podaci)
    ispisi_rezultate(rezultati)


def testiraj_priority_preemptive():
    print("\n=======================================================")
    print("   Pokrećem test za PRIORITY SCHEDULING (Preemptive)")
    print("=======================================================")
    

    podaci = [
        Narudzba(1, 0, 7, TipPrioriteta.DOSTAVA),   
        Narudzba(2, 2, 3, TipPrioriteta.PONIJETI),  
        Narudzba(3, 4, 5, TipPrioriteta.RESTORAN),  
        Narudzba(4, 5, 2, TipPrioriteta.PONIJETI)   
    ]
    
    rezultati = priority_preemptive(podaci)
    ispisi_rezultate(rezultati)    