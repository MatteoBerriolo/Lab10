import math
import flet as ft
from UI.view import View
from model.model import Model


class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def mostra_collegamenti(self, e):
        """
        Funzione che controlla prima se il valore dell'importo inserito sia valido (es. non deve essere una stringa) e
        poi popola "self._view.lista_visualizzazione" con le seguenti info
        * Numero di Filiali presenti
        * Numero di Collegamenti
        * Lista di Collegamenti che superano l'importo indicato come soglia
        """
        # 1. Leggo il testo inserito: tolgo gli spazi e accetto anche la virgola decimale
        testo = (self._view.importo_medio_minimo.value or "").strip().replace(",", ".")

        # 2. Campo vuoto: mostro l'alert e mi fermo
        if testo == "":
            self._view.show_alert("Inserire un importo medio minimo")
            return

        # 3. Converto in numero: se non è possibile, float() genera ValueError
        try:
            soglia = float(testo)
        except ValueError:
            self._view.show_alert("L'importo deve essere un numero")
            return

        # 4. float() accetta anche "nan" e "inf": li escludo insieme ai negativi
        if not math.isfinite(soglia) or soglia < 0:
            self._view.show_alert("L'importo deve essere un numero maggiore o uguale a 0")
            return

        # 5. Il model costruisce il grafo con la soglia scelta
        self._model.costruisci_grafo(soglia)

        # 6. Svuoto la lista per cancellare i risultati precedenti
        lista = self._view.lista_visualizzazione.controls
        lista.clear()

        # 7. Scrivo il numero di nodi e di archi
        lista.append(ft.Text(f"Numero di filiali: {self._model.get_num_nodes()}"))
        lista.append(ft.Text(f"Numero di collegamenti: {self._model.get_num_edges()}"))

        # 8. Una riga per ogni arco: u e v sono Filiali, dati contiene il peso
        for u, v, dati in self._model.get_all_edges():
            lista.append(ft.Text(f"{u} <-> {v}: {dati['weight']:.2f} €"))

        # 9. Aggiorno la pagina per rendere visibili le modifiche
        self._view.update()
