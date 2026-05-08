

class Narudzba: 
    # koristenje __init__ kako bi odmah automatski inicijalizovali i postavili
    #  vrijednosti svih atributa pri kreiranju svakog objekta klase Narudzba  
    def __init__(self, id, dolazak, priprema, prioritet = 0, tipKupca = ""): 
        #atributi koji se prosljeduju jer su poznati na samom pocetku
        self.id = id
        self.dolazak = dolazak 
        self.priprema = priprema 
        self.prioritet = prioritet
        self.tipKupca = tipKupca

        #atributi koje popunjavamo nakon izvrsenja algoritama
        self.vrijeme_zavrsetka = 0
        self.vrijeme_cekanja = 0
        self.povratno_vrijeme = 0
        self.preostalo_vrijeme = priprema