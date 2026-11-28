from database.dao import DAO
import networkx as nx
from model.filiale import Filiale

class Model:
    def __init__(self):
        self._nodes = None
        self._edges = None
        self.G = nx.Graph()

    def costruisci_grafo(self, threshold):
        """
        Costruisce il grafo (self.G) inserendo tutte le Filiali (i nodi) presenti e filtrando i Collegamenti con
        importo medio per bonifico >= threshold (euro)
        """
        # Svuoto il grafo per non conservare gli archi dell'analisi precedente
        self.G.clear()

        # Nodi: tutte le filiali, anche quelle che resteranno senza archi
        self._nodes = DAO.read_all_filiali()
        self.G.add_nodes_from(self._nodes)

        # Dizionario id -> oggetto Filiale, per risalire ai nodi partendo dagli id
        mappa_filiali = {f.id: f for f in self._nodes}

        # Archi: solo i collegamenti sopra soglia, con la media come peso
        self._edges = DAO.read_collegamenti(threshold)
        for c in self._edges:
            self.G.add_edge(mappa_filiali[c.id_filiale_a],
                            mappa_filiali[c.id_filiale_b],
                            weight=c.valore)

    def get_num_edges(self):
        """
        Restituisce il numero di Collegamenti (edges) del grafo
        :return: numero di edges del grafo
        """
        # Conta gli archi del grafo, cioè i collegamenti
        return self.G.number_of_edges()


    def get_num_nodes(self):
        """
        Restituisce il numero di Filiali (nodi) del grafo
        :return: numero di nodi del grafo
        """
        # Conta i nodi del grafo, cioè le filiali
        return self.G.number_of_nodes()

    def get_all_edges(self):
        """
        Restituisce tutti i Collegamenti (gli edges) con i corrispondenti pesi
        :return: gli edges del grafo con gli attributi (il weight)
        """
        # data=True include il peso: (nodo1, nodo2, {"weight": valore})
        return self.G.edges(data=True)
