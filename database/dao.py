from database.DB_connect import DBConnect
from model.filiale import Filiale
from model.collegamento import Collegamento

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """

    @staticmethod
    def read_all_filiali() -> list[Filiale]:
        """Legge tutte le filiali (i nodi del grafo)."""
        conn = DBConnect.get_connection()
        if conn is None:  # connessione fallita: lista vuota
            return []

        # dictionary=True: ogni riga è un dizionario {colonna: valore}
        cursor = conn.cursor(dictionary=True)
        query = """
                SELECT id, codice, nome, citta, provincia, latitudine, longitudine
                FROM filiale
            """
        cursor.execute(query)

        # I nomi delle colonne coincidono con gli attributi di Filiale, quindi uso **row
        result = [Filiale(**row) for row in cursor]

        cursor.close()
        conn.close()  # restituisce la connessione al pool
        return result

    @staticmethod
    def read_collegamenti(threshold: float) -> list[Collegamento]:
        """Legge i collegamenti con importo medio >= threshold (gli archi del grafo)."""
        conn = DBConnect.get_connection()
        if conn is None:
            return []

        cursor = conn.cursor(dictionary=True)
        # LEAST/GREATEST ordinano la coppia di id: così A->B e B->A finiscono nello stesso gruppo.
        # AVG = somma degli importi / numero di bonifici del gruppo.
        # WHERE esclude i bonifici verso la stessa filiale (il grafo semplice non ha cappi).
        # HAVING applica la soglia dopo aver calcolato la media.
        query = """
                SELECT LEAST(id_filiale_origine, id_filiale_destinazione) AS id_filiale_a,
                       GREATEST(id_filiale_origine, id_filiale_destinazione) AS id_filiale_b,
                       AVG(importo) AS valore
                FROM bonifico
                WHERE id_filiale_origine <> id_filiale_destinazione
                GROUP BY id_filiale_a, id_filiale_b
                HAVING valore >= %s
            """
        cursor.execute(query, (threshold,))  # %s viene sostituito con la soglia

        # float() perché il database può restituire la media come Decimal
        result = [Collegamento(row["id_filiale_a"], row["id_filiale_b"], float(row["valore"]))
                  for row in cursor]

        cursor.close()
        conn.close()
        return result