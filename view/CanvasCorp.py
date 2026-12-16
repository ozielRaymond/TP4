from PyQt6.QtCore import QPointF
from PyQt6.QtGui import QPaintEvent, QPainter, QColor
from PyQt6.QtWidgets import QWidget


class CanvasCorp(QWidget):

    def __init__(self, ball_color):
        super().__init__()

        self.ball_color = ball_color
        self.sets_cords = list()

    def clear(self):
        self.sets_cords.clear()
        self.update()

    def plot(self, valeur: float):
        self.sets_cords.append(valeur)
        self.sets_cords = self.sets_cords[-200:]
        self.update()

    def paintEvent(self, event: QPaintEvent):
        super().paintEvent(event)

        painter = QPainter(self)

        # Suggestion de l'IA : Utiliser QPainter.RenderHint.Antialiasing pour lisser le graphique
        # Fonctionne en ajustant les couleur les des pixels sur les contours
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        w = self.width()
        h = self.height()
        marge = 10

        painter.setPen(QColor("Black"))
        painter.drawLine(35, 0, 35, h)
        painter.drawLine(0, h - marge, w, h - marge)
        painter.drawText(QPointF(50, 10), "Énergie cinétique")

        painter.drawLine(35, 0, 30, 8)
        painter.drawLine(35, 0, 40, 8)

        painter.drawLine(w, h - marge, w - 8, h - marge - 5)
        painter.drawLine(w, h - marge, w - 8, h - marge + 5)

        painter.drawText(QPointF(w - marge * 5, h - marge * 2), "Temps")

        valeur_max = max(max(self.sets_cords, default=0) * 1.1, 1)
        intervalle_point_x = (w - 35) / 200

        point_x = 35
        precedente = None

        painter.setPen(QColor(self.ball_color))
        for valeur in self.sets_cords:
            point_y = (h - marge) - (valeur / valeur_max) * (h - 2 * marge)

            point = QPointF(point_x, point_y)

            if precedente is not None:
                painter.drawLine(precedente, point)

            precedente = point
            point_x += intervalle_point_x
