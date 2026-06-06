# algorithms.py
from Narudzba import Narudzba, TipPrioriteta

def sjf_non_preemptive(lista_narudzbi):
    # 1. Sortiramo po vremenu dolaska kako bi smo znali ko je dosao prvi, a ko posljednji
    lista_narudzbi.sort(key=lambda x: x.dolazak)
    
    #definisemo pocetne vrijednosti, odnosno trenutno vrijeme postavljamo na 0 i to ce se mijenjati kroz algoritam
    # te prazan  niz za zavrsene procese (narudzbe) koje cemo popunjavati onako kako budemo izvrsavali narudzbe
    trenutno_vrijeme = 0 
    zavrseni_procesi = [] 
    broj_narudzbi = len(lista_narudzbi)
    
    # Radimo dok ne obradimo sve narudžbe
    while len(zavrseni_procesi) < broj_narudzbi:
        # Prvo pronalazimo sve narudžbe koje su stigle do trenutnog vremena i nisu još završene,
        #  one koje nisu stigle do trenutnog vremena ili su već završene 
        # ne uzimamo u obzir jer nas one trenutno ne zanimaju
        dostupne_narudzbe = [n for n in lista_narudzbi if n.dolazak <= trenutno_vrijeme and n not in zavrseni_procesi]
        
        if dostupne_narudzbe:
            # Glavna odlika SJF Algoritma: Od onih koji su tu, biraj onaj sa najkraćim vremenom izvrsavanja 
            # Metoda min uzima listu dostupnih narudzbi i iz nje uzima onu koja ima najmanje vrijeme pripreme
            aktuelna = min(dostupne_narudzbe, key=lambda x: x.priprema)
            
            # Racunamo vremena koja su nam vazna za statistiku i ispis rezultata
            aktuelna.vrijeme_zavrsetka = trenutno_vrijeme + aktuelna.priprema
            aktuelna.povratno_vrijeme = aktuelna.vrijeme_zavrsetka - aktuelna.dolazak
            aktuelna.vrijeme_cekanja = aktuelna.povratno_vrijeme - aktuelna.priprema
            
            # Pomicemo trenutno vrijeme naprijed za trajanje pripreme, 
            # jer niko ne prekida rad,
            # vec se svi izvrsavaju uzastopno do kraja bez prekida rada od najkraceg do najduzeg
            trenutno_vrijeme = aktuelna.vrijeme_zavrsetka

            # Nakon izvrsenja procesa (narudzbe) dodajemo ga u listu zavrsenih procesa
            zavrseni_procesi.append(aktuelna)
        else:
            # Ako nema dostupnih narudžbi, samo pomjerimo sat naprijed (kuhar čeka jer nema narudzbi)
            trenutno_vrijeme += 1
            
    return zavrseni_procesi



def srtf_preemptive(lista_narudzbi):
    n = len(lista_narudzbi)
    trenutno_vrijeme = 0
    zavrseni = 0
    min_preostalo = float('inf')
    aktuelna_indeks = -1
    zavrseni_procesi = []
    
    # Prije početka, svakoj narudžbi postavljamo preostalo vrijeme na njeno puno vrijeme pripreme.
    # Ovo radimo da bismo osigurali svježe podatke ukoliko su objekti već korišteni u SJF testu.
    for narudzba in lista_narudzbi:
        narudzba.preostalo_vrijeme = narudzba.priprema
    
    # Dok ne završimo sve narudžbe 
    while zavrseni != n:
        # Pronađi narudžbu sa najmanjim PREOSTALIM vremenom koja je stigla 
        aktuelna_indeks = -1 #postavljamo pocetnu vrijednost kako bi kasnije znali da li smo nesto pronasli ili ne 
        min_preostalo = float('inf')
        
        #prolazimo svaku nedovrsenu narudzbu i trazimo onu sa najmanjim preostalim vremenom pripreme koja je stigla do trenutnog vremena
        for i in range(n):
            if lista_narudzbi[i].dolazak <= trenutno_vrijeme and \
               lista_narudzbi[i].preostalo_vrijeme > 0 and \
               lista_narudzbi[i].preostalo_vrijeme < min_preostalo:
                min_preostalo = lista_narudzbi[i].preostalo_vrijeme
                #kada smo pronasli narudzbu sa najmanjim preostalim vremenom, 
                # spremamo njen indeks da bismo mogli da joj pristupimo i manipuliramo njome 
                # (smanjujemo preostalo vrijeme, postavljamo vrijeme zavrsetka itd.)
                aktuelna_indeks = i
        
        # Ako je aktuelna_indeks ostala -1 to znaci da nismo pronasli nijednu narudzbu 
        # koja je stigla do trenutnog vremena, a da pri tome nije vec izvrsena
        # u tom slucaju samo pomjerimo trenutno vrijeme naprijed za 1 i nista ne radimo (kuhar ceka)
        if aktuelna_indeks == -1:
            trenutno_vrijeme += 1
            continue
            
        # "Radimo" na narudžbi 1 minutu, poslije tog se ponovo provjerava da li je neka druga narudzba stigla sa manjim preostalim vremenom
        lista_narudzbi[aktuelna_indeks].preostalo_vrijeme -= 1
        
        # Ako je gotova 
        if lista_narudzbi[aktuelna_indeks].preostalo_vrijeme == 0:
            zavrseni += 1
            #kreiramo novi objekat Narudzba koji ce imati sve potrebne informacije za ispis rezultata
            p = lista_narudzbi[aktuelna_indeks]
            # novom objektu dodjeljujemo sve informacije od zavrsene narudzbe
            p.vrijeme_zavrsetka = trenutno_vrijeme + 1
            p.povratno_vrijeme = p.vrijeme_zavrsetka - p.dolazak 
            p.vrijeme_cekanja = p.povratno_vrijeme - p.priprema 
            # zavrsenu narudzbu dodajemo u listu zavrsenih procesa
            zavrseni_procesi.append(p)

        # Nakon obrade trenutne narudzbe, pomjerimo trenutno vrijeme naprijed za 1 minut    
        trenutno_vrijeme += 1
        #proces se ponavlja dok ne obradimo sve narudzbe, a nakon toga vracamo listu zavrsenih procesa sa svim potrebnim informacijama za ispis rezultata
    return zavrseni_procesi



def priority_scheduling(lista_narudzbi):
    n = len(lista_narudzbi)
    trenutno_vrijeme = 0
    zavrseni = 0
    zavrseni_procesi = []
    
    # Lista koja prati da li je narudžba već završena
    oznaceni_zavrseni = [False] * n
    
    while zavrseni < n:
        aktuelna_indeks = -1
        # Postavljamo na beskonačnost kako bi bilo koji stvarni prioritet (0, 1, 2) bio manji na početku
        minimalni_prioritet = float('inf') 
        
        # Prolazimo kroz sve narudžbe i tražimo onu koja je stigla,
        # nije završena i ima najveći prioritet (najmanji enum broj).
        for i in range(n):
            if lista_narudzbi[i].dolazak <= trenutno_vrijeme and not oznaceni_zavrseni[i]:
                trenutni_prioritet = lista_narudzbi[i].prioritet
                
                # Ako pronađemo strogo bolji prioritet (npr. 0 je bolje od 1)
                if trenutni_prioritet < minimalni_prioritet:
                    minimalni_prioritet = trenutni_prioritet
                    aktuelna_indeks = i
                
                # Ako imaju ISTI prioritet, primjenjuje se FCFS (First Come First Served - ko je prije stigao)
                elif trenutni_prioritet == minimalni_prioritet and aktuelna_indeks != -1:
                    if lista_narudzbi[i].dolazak < lista_narudzbi[aktuelna_indeks].dolazak:
                        aktuelna_indeks = i
                        
        # Ako u tom trenutku nema pristiglih narudžbi (prazan hod kuhinje)
        if aktuelna_indeks == -1:
            trenutno_vrijeme += 1
            continue
            
        # Pošto je Non-Preemptive, kuhar kuha jelo odjednom do kraja
        narudzba = lista_narudzbi[aktuelna_indeks]
        
        # Vrijeme završetka je trenutno vrijeme uvećano za vrijeme potrebno za pripremu
        narudzba.vrijeme_zavrsetka = trenutno_vrijeme + narudzba.priprema
        narudzba.povratno_vrijeme = narudzba.vrijeme_zavrsetka - narudzba.dolazak
        narudzba.vrijeme_cekanja = narudzba.povratno_vrijeme - narudzba.priprema
        
        # Pomjeramo sat za onoliko minuta koliko je priprema trajala
        trenutno_vrijeme += narudzba.priprema
        
        # Označavamo narudžbu kao gotovu i dodajemo je u rezultate
        oznaceni_zavrseni[aktuelna_indeks] = True
        zavrseni += 1
        zavrseni_procesi.append(narudzba)
        
    return zavrseni_procesi




def priority_preemptive(lista_narudzbi):
    n = len(lista_narudzbi)
    trenutno_vrijeme = 0
    zavrseni = 0
    zavrseni_procesi = []
    
    # Resetujemo preostalo vrijeme za svaki slučaj prije početka simulacije
    for narudzba in lista_narudzbi:
        narudzba.preostalo_vrijeme = narudzba.priprema
        
    while zavrseni < n:
        aktuelna_indeks = -1
        najveci_prioritet = float('inf') # Tražimo najmanji broj (0 je najveći prioritet)
        
        # Prolazimo kroz sve narudžbe i tražimo onu koja je stigla, 
        # nije završena i ima NAJVEĆI prioritet (TipPrioriteta.PONIJETI ima prednost)
        for i in range(n):
            if lista_narudzbi[i].dolazak <= trenutno_vrijeme and lista_narudzbi[i].preostalo_vrijeme > 0:
                # Poređenje radi direktno nad enum vrijednostima (0 < 1 < 2)
                if lista_narudzbi[i].prioritet < najveci_prioritet:
                    najveci_prioritet = lista_narudzbi[i].prioritet
                    aktuelna_indeks = i
                # Ako imaju isti prioritet, prednost ima ona koja je prije stigla (FCFS)
                elif lista_narudzbi[i].prioritet == najveci_prioritet:
                    if lista_narudzbi[i].dolazak < lista_narudzbi[aktuelna_indeks].dolazak:
                        aktuelna_indeks = i
                        
        # Ako nema pristiglih narudžbi (prazan hod)
        if aktuelna_indeks == -1:
            trenutno_vrijeme += 1
            continue
            
        # Radimo na odabranoj narudžbi tačno 1 minutu (moguć je prekid u sljedećoj minuti)
        lista_narudzbi[aktuelna_indeks].preostalo_vrijeme -= 1
        
        # Ako je narudžba završena u ovoj minuti
        if lista_narudzbi[aktuelna_indeks].preostalo_vrijeme == 0:
            zavrseni += 1
            aktuelna = lista_narudzbi[aktuelna_indeks]
            
            aktuelna.vrijeme_zavrsetka = trenutno_vrijeme + 1
            aktuelna.povratno_vrijeme = aktuelna.vrijeme_zavrsetka - aktuelna.dolazak
            aktuelna.vrijeme_cekanja = aktuelna.povratno_vrijeme - aktuelna.priprema
            
            zavrseni_procesi.append(aktuelna)
            
        # Vrijeme teče minutu po minutu
        trenutno_vrijeme += 1
        
    return zavrseni_procesi


def round_robin(lista_narudzbi, quantum):
    #Sortiramo narudzbe po vremenu dolaska kako bi smo znali ko je dosao prvi, a ko posljednji
    lista_narudzbi.sort(key=lambda x: x.dolazak)
    # Prije početka, svakoj narudžbi postavljamo preostalo vrijeme na njeno puno vrijeme pripreme.
    for narudzba in lista_narudzbi:
        narudzba.preostalo_vrijeme = narudzba.priprema

    trenutno_vrijeme = 0
    red = []
    zavrseni_procesi = []
    n = len(lista_narudzbi)
    indeks = 0

    while len(zavrseni_procesi) < n:
        # Dodajemo sve narudžbe koje su stigle do trenutnog vremena u red
        while indeks < n and lista_narudzbi[indeks].dolazak <= trenutno_vrijeme:
            red.append(lista_narudzbi[indeks])
            indeks += 1
        
        if not red:
            # Ako nema narudžbi u redu, pomjerimo trenutno vrijeme na dolazak sljedeće narudžbe
            if indeks < n:
                trenutno_vrijeme = lista_narudzbi[indeks].dolazak
                continue
            break
            # Ako nema narudžbi u redu i nema više narudžbi koje dolaze, završavamo simulaciju
        trenutna = red.pop(0)
        # Ako je trenutna narudžba već završena (može se desiti da je završila dok je bila u redu), preskačemo je
        if trenutna.preostalo_vrijeme <= 0:
            continue
        # Radimo na trenutnoj narudžbi maksimalno quantum minuta ili dok ne završi, šta god prije nastupi
        korak = min(quantum, trenutna.preostalo_vrijeme)
        # Smanjujemo preostalo vrijeme trenutne narudžbe za korak koji smo odabrali
        trenutna.preostalo_vrijeme -= korak
        # Pomjeramo trenutno vrijeme naprijed za korak minuta
        trenutno_vrijeme += korak
        # Dodajemo sve narudžbe koje su stigle do trenutnog vremena u red (nakon što smo pomjerili vrijeme)
        while indeks < n and lista_narudzbi[indeks].dolazak <= trenutno_vrijeme:
            red.append(lista_narudzbi[indeks])
            indeks += 1
        # Ako je trenutna narudžba završila, dodajemo je u listu završenih procesa sa svim potrebnim informacijama za ispis rezultata
        if trenutna.preostalo_vrijeme == 0:
            trenutna.vrijeme_zavrsetka = trenutno_vrijeme
            trenutna.povratno_vrijeme = trenutna.vrijeme_zavrsetka - trenutna.dolazak
            trenutna.vrijeme_cekanja = trenutna.povratno_vrijeme - trenutna.priprema
            zavrseni_procesi.append(trenutna)
        else:
            red.append(trenutna)

    return zavrseni_procesi


#Funkcija za ispis rezultata nakon izvršenja algoritama
def ispisi_rezultate(rezultati):
    # Sortiramo po ID-u za pregledniji ispis 
    rezultati.sort(key=lambda x: x.id)
    
    print("\n" + "-"*90)
    print(f"{'ID':<4} | {'T-Dolaska':<10} | {'T-Pripreme':<12} | {'T-Komp':<10} | {'TAT':<8} | {'T-Cekanja':<10}")
    print("-"*90)
    
    ukupno_cekanje = 0
    ukupni_tat = 0
    
    for n in rezultati:
        print(f"{n.id:<4} | {n.dolazak:<10} | {n.priprema:<12} | {n.vrijeme_zavrsetka:<10} | {n.povratno_vrijeme:<8} | {n.vrijeme_cekanja:<10}")
        ukupno_cekanje += n.vrijeme_cekanja 
        ukupni_tat += n.povratno_vrijeme 
    
    br = len(rezultati)
    print("-"*90)
    print(f"• Prosječno vrijeme čekanja = {ukupno_cekanje/br:.2f} (min)")
    print(f"• Prosječno ukupno vrijeme (TAT) = {ukupni_tat/br:.2f} (min)")
    print("-"*90)
