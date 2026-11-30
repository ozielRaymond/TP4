import networkx as nx
from PyQt6.QtCore import Qt

from matplotlib import pyplot as plt
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg

from networkx import NetworkXError, Graph
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from controller.main_controller import MainController  # uniquement pour

class GraphCanvas(FigureCanvasQTAgg):
    __cached_graph:Graph| None
    __cached_pos:dict| None

    def __init__(self):
        # Crée une figure matplotlib
        self.fig, self.ax = plt.subplots(figsize=(10, 10))
        super().__init__(self.fig)
        if TYPE_CHECKING:
            self.__controller: MainController | None = None
        #Permet de faire fonctionner l'ecoute des touches dans un canvas
        self.setFocus()
        self.setFocusPolicy(Qt.FocusPolicy.StrongFocus)

        self.__cached_graph = None
        self.__cached_pos = None


    def set_controller(self,controller):
        self.__controller=controller


    def __convert_pos(self, event):
        """ Cette methode permet de transformer les coordonnées d'un mouseEvenyt
         (coordonnées QT) en coordonnées figure matplotlib """
        # coordonnées de l’événement en pixels figure
        x_fig, y_fig = self.mouseEventCoords(event)

        # transformation : des pixels figure → data coords
        return self.ax.transData.inverted().transform((x_fig, y_fig))

    def draw_graphe(self):
        # Effacer le contenu précédent
        self.ax.clear()
        self.__draw_graphe()
        self.draw()

    def __draw_graphe(self) :
        graphe = self.__cached_graph
        position= self.__cached_pos

        if graphe is None:
            print("Le graphe est None, ca ne dervrait pas arriver... Erreur")
            return
        try :
            print(f"Va dessiner le graphe: {graphe}, {position}")
            # Dessiner le graphe dans l'axe du canvas
            nx.draw(graphe, position , with_labels=True, node_color='skyblue')
            # Ecrire les poids des arêtes
            labels = nx.get_edge_attributes(graphe, "weight")
            # Ecrire les  arêtes
            nx.draw_networkx_edge_labels(graphe, position , edge_labels=labels)


        except NetworkXError as nxe :
            print("__draw_graphe, Erreur inattendue:",nxe)
        except Exception as e :
            print("__draw_graphe, Erreur inattendue:",e)

    def on_graph_changed(self,graphe,position):
        self.__cached_graph=graphe
        self.__cached_pos=position
        self.draw_graphe()

