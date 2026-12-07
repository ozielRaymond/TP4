import math
from PyQt6.QtWidgets import QWidget


class MPLCanvasCorp(QWidget):

    def __init__(self):
        super().__init__()

        self.sets_cords = list()

    def plot(self, pos: tuple):
        x, y = pos
        self.sets_cords.append(math.sqrt(x**2 + y**2))

        self.sets_cords = self.sets_cords[-200:]

        if not self.isVisible():
            return
