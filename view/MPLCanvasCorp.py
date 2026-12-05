from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg
import matplotlib.pyplot as plt
import numpy as np

class MPLCanvasCorp(FigureCanvasQTAgg):
    def __init__(self):
        # Création de la figure matplotlib
        self.__fig, self.__ax = plt.subplots()
        # Appel du constructeur de FigureCanvas avec la fig créée en paramètre
        super().__init__(self.__fig)
        self.plot()

    def plot(self):
        # Add specific code to the canvas!
        x = np.linspace(0, 10, 100)
        y = np.sin(x)
        self.__ax.plot(x, y)
        self.__ax.set_title("Exemple Sin(x)")
