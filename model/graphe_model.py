import random
import networkx as nx
from PyQt6.QtCore import pyqtSignal, QObject
from networkx import Graph

RAYON_NOEUD:float=.1

class GrapheModel(QObject):
    #Le graphe 0 à afficher
    __graphe:Graph = nx.Graph()
    #_pos contient le layout, soit le mapping noeud -> position pour l'Affichage
    __pos:dict=None

    # probabilité qu'une arête existe entre deux nœuds pour la generation
    __proba=0.5
    # Le nombre de noeuds par défaut pour la generation
    __default_graphe_order =10
    # le poids min d'une arete pour la generation
    __poids_min = 1
    # le poids max d'une arete pour la generation
    __poids_max = 10

    # signal qui envoie le graphe complet et sa position
    grapheChanged = pyqtSignal(Graph,dict)


    def __init__(self):
        super().__init__()
        self.__pos = nx.spring_layout(self.__graphe, seed=42)

    def graphe_order(self):
        return self.__graphe.number_of_nodes()

    @property
    def default_graphe_order(self):
        return self.__default_graphe_order

    @default_graphe_order.setter
    def default_graphe_order(self, value):
        self.__default_graphe_order=value

    @property
    def graphe(self):
        return self.__graphe

    @property
    def pos(self):
        return self.__pos

    def edge_weight(self,edge):
        return  self.__graphe[edge[0]][edge[1]]['weight']

    def generate_graph(self):
        # Générer un graphe aléatoire non orienté avec une probabilité d'Arete donnée
        self.__graphe = nx.gnp_random_graph(self.default_graphe_order, self.__proba, directed=False)

        # Ajouter un poids aléatoire à chaque arête
        for u, v in self.__graphe.edges():
            self.__graphe[u][v]['weight'] = random.randint(self.__poids_min, self.__poids_max)

        # stocke le nouveau layout
        self.__pos  = nx.spring_layout(self.__graphe, seed=42)

        # Notif des vues
        self.grapheChanged.emit(self.__graphe,self.__pos)

    def delete_graph(self):
        # Effacer les references au graphe
        self.__graphe = nx.empty_graph()
        # stocke le nouveau layout
        self.__pos = nx.spring_layout(self.__graphe, seed=42)
        # Notif des vues
        self.grapheChanged.emit(self.__graphe,self.__pos)

