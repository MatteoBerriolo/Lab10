from dataclasses import dataclass

#Devo creare questo file di collegamento per mettere in relazione le filiali con l'importo dei binifici
#cosa che devo fare all'interno del file model.py

@dataclass
class Collegamento:

    id_filiale_a: int
    id_filiale_b: int
    valore: float