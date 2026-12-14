import networkx as nx
from database.dao import DAO

class Model:
    def __init__(self):
        self._graph = nx.Graph()
        self._artists_list = []
        self._artists_album_list = []
        self._generi_list = []
        self.load_all_artists()

    def load_all_artists(self):
        self._artists_list = DAO.get_all_artists()

    def load_artists_with_min_albums(self, min_albums):
        self._artists_album_list = DAO.get_all_artists_with_min_albums()

    def load_all_generi(self, min_albums):
        self._generi_list = DAO.get_generi_comuni()


    def build_graph(self):
        self._graph.clear()

        for a in self._artists_album_list:
            self._graph.add_node(a)

        for g in self._generi_list:
            if g.id1 in self._graph and g.id2 in self._graph:
                u = g.id1
                v = g.id2
                self._graph.add_edge(u, v, weight=g.n_genere)
        return self._graph


