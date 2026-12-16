from typing import TYPE_CHECKING

from PyQt6.QtWidgets import QWidget
from PyQt6.QtGui import QPainter
from PyQt6.QtCore import QTimer, Qt, QPointF

if TYPE_CHECKING:
    from controller.main_controller import MainController
    from model.three_body_model import ThreeBodyModel


class ThreeBodyCanvas(QWidget):

    def __init__(self):
        self.__decalage_souris = None
        self.__corps_selectionne = None
        self.__simulation_en_cours = False
        self.__simulation_prete = False
        self.__deplacement_autorise = True
        self.__vitesse_avant_deplacement = None
        self.__vitesse_angulaire_avant_deplacement = None

        self.scale = 0.6
        self.__boule_a_suivre = 0

        super().__init__()

        if TYPE_CHECKING:
            self.__controller: MainController | None
            self.__model: ThreeBodyModel | None
            self.__controller = None
            self.__model = None

        self.W, self.H = 1000, 425
        self.setFixedSize(self.W, self.H)

        self.trace_boule1 = []
        self.trace_boule2 = []
        self.trace_boule3 = []

    def suivre_boule(self, numero):
        self.__boule_a_suivre = numero
        self.update()

    def set_deplacement_autorise(self, autorise):
        self.__deplacement_autorise = autorise

    def appliquer_disposition(self):
        # Recrée les corps avec les positions, vitesses et masses actuelles du canvas
        if self.__simulation_en_cours:
            return

        self.__model.position_initiale1 = self.__model.positon1
        self.__model.position_initiale2 = self.__model.positon2
        self.__model.position_initiale3 = self.__model.positon3

        self.trace_boule1.clear()
        self.trace_boule2.clear()
        self.trace_boule3.clear()

        self.__model.init_simulation()
        self.__simulation_prete = self.__model.simulation_prete
        self.update()

    def commencer_simulation(self):

        if self.__simulation_en_cours:
            return

        self.__simulation_en_cours = True

        self.trace_boule1.clear()
        self.trace_boule2.clear()
        self.trace_boule3.clear()

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_simulation)
        self.timer.start(16)

        self.update()

    def pause_simulation(self):
        self.timer.stop()

    def resume_simulation(self):
        self.timer.start()

    def clear_simulation(self):

        self.timer.stop()
        self.__simulation_en_cours = False
        self.__corps_selectionne = None

        # Remettre les positions initiales
        self.__model.positon1 = self.__model.position_initiale1
        self.__model.positon2 = self.__model.position_initiale2
        self.__model.positon3 = self.__model.position_initiale3

        # Vider les traces
        self.trace_boule1.clear()
        self.trace_boule2.clear()
        self.trace_boule3.clear()

        # Recréer les corps avec les positions initiales
        self.__model.init_simulation()
        self.__simulation_prete = self.__model.simulation_prete

        self.update()

    def set_controller(self, controller):
        self.__controller = controller

    def set_model(self, model):
        self.__model = model
        self.__simulation_prete = model.simulation_prete

    def mousePressEvent(self, event):

        if not self.__deplacement_autorise:
            return

        if self.__simulation_en_cours:
            return

        if event.button() == Qt.MouseButton.LeftButton:

            # Conversion des coordonnées Qt vers Pymunk
            x, y = self.scale_coordonee(event)

            boules = [self.__model.ball1_body, self.__model.ball2_body, self.__model.ball3_body]

            for boule in boules:

                distance = (boule.position - (x, y)).length

                if distance <= self.__model.ball1_radius:
                    self.__corps_selectionne = boule

                    self.__decalage_souris = (
                        boule.position.x - x,
                        boule.position.y - y
                    )

                    self.__vitesse_avant_deplacement = (boule.velocity.x, boule.velocity.y)
                    self.__vitesse_angulaire_avant_deplacement = boule.angular_velocity

                    # Empêche la boule de continuer à bouger
                    boule.velocity = (0, 0)
                    boule.angular_velocity = 0

                    break

    def mouseMoveEvent(self, event):
        if not self.__deplacement_autorise:
            return

        if self.__simulation_en_cours:
            return

        if self.__corps_selectionne is not None:
            x, y = self.scale_coordonee(event)

            x += self.__decalage_souris[0]
            y += self.__decalage_souris[1]

            # Modifier la position de la boule
            self.__corps_selectionne.position = (x, y)

            # Éviter que la boule conserve une ancienne vitesse
            self.__corps_selectionne.velocity = (0, 0)

            self.update()

    def mouseReleaseEvent(self, event):

        if not self.__deplacement_autorise:
            return

        if event.button() == Qt.MouseButton.LeftButton:

            if self.__corps_selectionne is not None:

                self.__model.positon1 = tuple(self.__model.ball1_body.position)
                self.__model.positon2 = tuple(self.__model.ball2_body.position)
                self.__model.positon3 = tuple(self.__model.ball3_body.position)

                self.__model.position_initiale1 = self.__model.positon1
                self.__model.position_initiale2 = self.__model.positon2
                self.__model.position_initiale3 = self.__model.positon3

                if self.__vitesse_avant_deplacement is not None:
                    self.__corps_selectionne.velocity = self.__vitesse_avant_deplacement
                    self.__corps_selectionne.angular_velocity = self.__vitesse_angulaire_avant_deplacement
                    self.__vitesse_avant_deplacement = None
                    self.__vitesse_angulaire_avant_deplacement = None

                self.__corps_selectionne = None

                self.__decalage_souris = None

                self.update()

    def scale_coordonee(self, event):
        x_souris = event.position().x()
        y_souris = event.position().y()

        x = self.W / 2 + (x_souris - self.W / 2) / self.scale

        y = self.H / 2 - (y_souris - self.H / 2) / self.scale

        return x, y

    def update_simulation(self):
        dt = 1 / 6000

        for i in range(100):
            self.force()
            self.__model.space.step(dt)

        self.update_graphs()

        self.trace_boule1.append(QPointF(self.__model.ball1_body.position.x, self.__model.ball1_body.position.y))
        self.trace_boule2.append(QPointF(self.__model.ball2_body.position.x, self.__model.ball2_body.position.y))
        self.trace_boule3.append(QPointF(self.__model.ball3_body.position.x, self.__model.ball3_body.position.y))

        self.trace_boule1 = self.trace_boule1[-80:]
        self.trace_boule2 = self.trace_boule2[-80:]
        self.trace_boule3 = self.trace_boule3[-80:]

        self.update()

    def paintEvent(self, event):
        if not self.__simulation_prete:
            return

        painter = QPainter(self)
        # fond noir
        painter.fillRect(self.rect(), Qt.GlobalColor.black)

        camera_x = self.W / 2
        camera_y = self.H / 2

        # Si une boule est suivie, déplacer la caméra vers elle
        boule_suivie = None

        if self.__boule_a_suivre == 1:
            boule_suivie = self.__model.ball1_body
        elif self.__boule_a_suivre == 2:
            boule_suivie = self.__model.ball2_body
        elif self.__boule_a_suivre == 3:
            boule_suivie = self.__model.ball3_body

        if boule_suivie is not None:
            camera_x = boule_suivie.position.x
            camera_y = boule_suivie.position.y

        # Repère pymunk : origine en bas à gauche, Y vers le haut
        painter.translate(self.W / 2, self.H / 2)
        painter.scale(self.scale, -self.scale)
        painter.translate(-camera_x, -camera_y)

        # Améliore l'affichage des diagonales trop pixelisées
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        # --- Dessine les traces ---
        painter.setPen(Qt.GlobalColor.red)
        for i in range(1, len(self.trace_boule1)):
            painter.drawLine(self.trace_boule1[i - 1], self.trace_boule1[i])

        painter.setPen(Qt.GlobalColor.cyan)
        for i in range(1, len(self.trace_boule2)):
            painter.drawLine(self.trace_boule2[i - 1], self.trace_boule2[i])

        painter.setPen(Qt.GlobalColor.yellow)
        for i in range(1, len(self.trace_boule3)):
            painter.drawLine(self.trace_boule3[i - 1], self.trace_boule3[i])

        painter.setPen(Qt.GlobalColor.black)

        # --- Dessine la balle ---
        center = QPointF(self.__model.ball1_body.position.x, self.__model.ball1_body.position.y)

        rayon_visuel1 = self.__model.ball1_radius * self.scale

        painter.setBrush(Qt.GlobalColor.red)
        painter.drawEllipse(center, rayon_visuel1, rayon_visuel1)

        # --- Dessine la balle 2 ---
        center2 = QPointF(self.__model.ball2_body.position.x, self.__model.ball2_body.position.y)

        rayon_visuel2 = self.__model.ball2_radius * self.scale

        painter.setBrush(Qt.GlobalColor.cyan)
        painter.drawEllipse(center2, rayon_visuel2, rayon_visuel2)

        # --- Dessine la balle 3 ---
        center3 = QPointF(self.__model.ball3_body.position.x, self.__model.ball3_body.position.y)

        rayon_visuel3 = self.__model.ball3_radius * self.scale

        painter.setBrush(Qt.GlobalColor.yellow)
        painter.drawEllipse(center3, rayon_visuel3, rayon_visuel3)

    def update_graphs(self):
        ec1 = 0.5 * self.__model.ball1_body.mass * (
                    self.__model.ball1_body.velocity.x ** 2 + self.__model.ball1_body.velocity.y ** 2)
        ec2 = 0.5 * self.__model.ball2_body.mass * (
                    self.__model.ball2_body.velocity.x ** 2 + self.__model.ball2_body.velocity.y ** 2)
        ec3 = 0.5 * self.__model.ball3_body.mass * (
                    self.__model.ball3_body.velocity.x ** 2 + self.__model.ball3_body.velocity.y ** 2)

        self.__controller.modify_graph(ec1, ec2, ec3)

    def force(self):
        pos1 = self.__model.ball1_body.position
        pos2 = self.__model.ball2_body.position
        pos3 = self.__model.ball3_body.position

        direction1 = pos2 - pos1
        direction2 = pos3 - pos1
        direction3 = pos3 - pos2

        distance1 = direction1.length
        distance2 = direction2.length
        distance3 = direction3.length

        self.__controller.appliquer_force(
            self.__model.ball1_body, self.__model.ball2_body, self.__model.ball3_body, pos1, pos2, pos3,
            distance1, distance2, distance3, direction1, direction2,
            direction3
        )
