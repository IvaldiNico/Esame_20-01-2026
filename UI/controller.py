import flet as ft
from UI.view import View
from model.model import Model

class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def handle_create_graph(self, e):
        numero = self._view.txtMaxArtists.value
        if not numero.isdigit():
            self._view.show_alert("Inserisci un numero valido")
            return
        if numero <=0:
            self._view.show_alert("Inserisci un numero maggiore di zero")
            return
        self._model.load_artists_with_min_albums(numero)
        graph = self._model.build_graph()
        self._view.txt_result.controls.clear()
        self._view.txt_result.controls.append(ft.Text(f"Grafo creato: {graph.number_of_nodes()} nodi(artisti), {graph.number_of_edges()} archi"))




    def handle_connected_artists(self, e):
        pass


