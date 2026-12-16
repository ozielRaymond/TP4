from typing import TYPE_CHECKING

import pymunk

from PyQt6.QtWidgets import QWidget
from PyQt6.QtGui import QPainter
from PyQt6.QtCore import QTimer, Qt, QPointF
import math


if TYPE_CHECKING:
    from controller.main_controller import MainController  # uniquement pour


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

            self.__controller = None
            self.__cached_three_body_problem = None

        self.W, self.H = 1000, 425
        self.setFixedSize(self.W, self.H)

        # Utilisation de l'IA pour le calcul des positions et des vitesses initiales pour avoir la figure 8 (orbite de Moore–Chenciner–Montgomery)
        G = 2000000
        m = 5
        L = 200

        v = math.sqrt(G * m / L)

        x, y = 0.97000436, 0.24308753
        vx3, vy3 = -0.93240737, -0.86473146
        vx12, vy12 = 0.46620369, 0.43236573

        self.mass1 = 5
        self.mass2 = 5
        self.mass3 = 5

        self.velocity1 = v * vx12, v * vy12
        self.velocity2 = v * vx12, v * vy12
        self.velocity3 = v * vx3, v * vy3

        self.positon1 = 500 - L * x, 200 + L * y
        self.positon2 = 500 + L * x, 200 - L * y
        self.positon3 = 500, 200

        self.position_initiale1 = self.positon1
        self.position_initiale2 = self.positon2
        self.position_initiale3 = self.positon3

        self.init_simulation()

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

        self.position_initiale1 = self.positon1
        self.position_initiale2 = self.positon2
        self.position_initiale3 = self.positon3

        self.trace_boule1.clear()
        self.trace_boule2.clear()
        self.trace_boule3.clear()

        self.init_simulation()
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

        # Remettre les positions initiales
        self.positon1 = self.position_initiale1
        self.positon2 = self.position_initiale2
        self.positon3 = self.position_initiale3

        # Vider les traces
        self.trace_boule1.clear()
        self.trace_boule2.clear()
        self.trace_boule3.clear()

        # Recréer les corps avec les positions initiales
        self.init_simulation()

        self.update()

    def set_controller(self, controller):
        self.__controller = controller

    def init_simulation(self):
        self.__simulation_en_cours = False
        self.__corps_selectionne = None

        # Espace
        self.space = pymunk.Space()
        self.space.damping = 1

        self.space.iterations = 30
        self.space.collision_slop = 0.1

        ## --- SOL -------------------------------------------------
        ## Segment statique de (0, 50) à (600, 50)
        #ground_y = 5
#
        ## le static_body évite de créer un corps dynamique pour le sol, il est fixe
        #ground_shape = pymunk.Segment(
        #    self.space.static_body, (0, ground_y), (self.W, ground_y), 2)
#
        ## ground_shape.elasticity = 0.8
        ## ground_shape.friction = 0.8
        #self.space.add(ground_shape)
#
        ## mur
        #mur_droite = 995
        #mur_gauche = 5
#
        #mur_droite_shape = pymunk.Segment(self.space.static_body, (mur_droite, 5), (mur_droite, 1000), 2)
        ## mur_droite_shape.elasticity = 0.8
        ## mur_droite_shape.friction = 0.8
        #self.space.add(mur_droite_shape)
#
        #mur_gauche_shape = pymunk.Segment(self.space.static_body, (mur_gauche, 5), (mur_gauche, 1000), 2)
        ## mur_gauche_shape.elasticity = 0.8
        ## mur_gauche_shape.friction = 0.8
        #self.space.add(mur_gauche_shape)

        # plafond

        #plafond_y = 400

        #plafond_shape = pymunk.Segment(self.space.static_body, (0, plafond_y), (self.W, plafond_y), 2)
        # plafond_shape.elasticity = 0.8
        # plafond_shape.friction = 0.8
        #self.space.add(plafond_shape)

        # Utilisation de l'IA pour le calcul des positions et des vitesses initiales pour avoir la figure 8 (orbite de Moore–Chenciner–Montgomery)
        G = 2000000
        m = self.mass1  # les trois masses doivent être égales
        L = 200

        v = math.sqrt(G * m / L)

        x, y = 0.97000436, 0.24308753
        vx3, vy3 = -0.93240737, -0.86473146
        vx12, vy12 = 0.46620369, 0.43236573

        # --- BOULE 1 -----------------------------------------------
        self.ball1_radius = 20
        # L'objet physique de la balle est créé avec un corps dynamique et une forme circulaire
        self.ball1_body = pymunk.Body(self.mass1, pymunk.moment_for_circle(self.mass1, 0, self.ball1_radius))
        self.ball1_body.position = self.positon1
        self.ball1_body.velocity = self.velocity1

        # L'objet forme de la balle est créé avec un cercle et associé au corps dynamique
        ball_shape = pymunk.Circle(self.ball1_body, self.ball1_radius)
        ball_shape.filter = pymunk.ShapeFilter(group=1)
        # ball_shape.elasticity = 1.05
        # ball_shape.friction = 1
        # self.ball1_body.apply_impulse_at_local_point((-1000, -100), (0, -15))

        self.space.add(self.ball1_body, ball_shape)

        # --- BOULE 2 -----------------------------------------------
        self.ball2_radius = 20

        self.ball2_body = pymunk.Body(self.mass2, pymunk.moment_for_circle(self.mass2, 0, self.ball2_radius))
        self.ball2_body.position = self.positon2
        self.ball2_body.velocity = self.velocity2

        ball2_shape = pymunk.Circle(self.ball2_body, self.ball2_radius)
        ball2_shape.filter = pymunk.ShapeFilter(group=1)
        # ball2_shape.elasticity = 1.05
        # ball2_shape.friction = 1
        # self.ball2_body.apply_impulse_at_local_point((-1000, -100), (0, -15))

        self.space.add(self.ball2_body, ball2_shape)

        # --- BOULE 3 -----------------------------------------------
        self.ball3_radius = 20
        # L'objet physique de la balle est créé avec un corps dynamique et une forme circulaire
        self.ball3_body = pymunk.Body(self.mass3, pymunk.moment_for_circle(self.mass3, 0, self.ball3_radius))
        self.ball3_body.position = self.positon3
        self.ball3_body.velocity = self.velocity3

        # L'objet forme de la balle est créé avec un cercle et associé au corps dynamique
        ball3_shape = pymunk.Circle(self.ball3_body, self.ball3_radius)
        ball3_shape.filter = pymunk.ShapeFilter(group=1)
        # ball3_shape.elasticity = 1.05
        # ball3_shape.friction = 1
        # self.ball3_body.apply_impulse_at_local_point((-1000, -100), (0, -15))

        self.space.add(self.ball3_body, ball3_shape)

        self.__simulation_prete = True

    def mousePressEvent(self, event):

        if not self.__deplacement_autorise:
            return

        if self.__simulation_en_cours:
            return

        if event.button() == Qt.MouseButton.LeftButton:

            # Conversion des coordonnées Qt vers Pymunk
            x, y = self.scale_coordonee(event)

            boules = [self.ball1_body, self.ball2_body, self.ball3_body]

            for boule in boules:

                distance = (boule.position - (x, y)).length

                if distance <= self.ball1_radius:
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

                self.positon1 = tuple(self.ball1_body.position)
                self.positon2 = tuple(self.ball2_body.position)
                self.positon3 = tuple(self.ball3_body.position)

                self.position_initiale1 = self.positon1
                self.position_initiale2 = self.positon2
                self.position_initiale3 = self.positon3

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
            self.space.step(dt)

        self.update_graphs()

        self.trace_boule1.append(QPointF(self.ball1_body.position.x, self.ball1_body.position.y))
        self.trace_boule2.append(QPointF(self.ball2_body.position.x, self.ball2_body.position.y))
        self.trace_boule3.append(QPointF(self.ball3_body.position.x, self.ball3_body.position.y))

        self.trace_boule1 = self.trace_boule1[-80:]
        self.trace_boule2 = self.trace_boule2[-80:]
        self.trace_boule3 = self.trace_boule3[-80:]

        self.update()

    def paintEvent(self, event):
        if not self.__simulation_prete:
            return

        painter = QPainter(self)
        #fond noir
        painter.fillRect(self.rect(), Qt.GlobalColor.black)

        camera_x = self.W / 2
        camera_y = self.H / 2

        # Si une boule est suivie, déplacer la caméra vers elle
        boule_suivie = None

        if self.__boule_a_suivre == 1:
            boule_suivie = self.ball1_body
        elif self.__boule_a_suivre == 2:
            boule_suivie = self.ball2_body
        elif self.__boule_a_suivre == 3:
            boule_suivie = self.ball3_body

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

        center = QPointF(self.ball1_body.position.x, self.ball1_body.position.y)

        rayon_visuel1 = self.ball1_radius * self.scale

        painter.setBrush(Qt.GlobalColor.red)
        painter.drawEllipse(center, rayon_visuel1, rayon_visuel1)

        # --- Dessine la balle 2 ---
        center2 = QPointF(self.ball2_body.position.x, self.ball2_body.position.y)

        rayon_visuel2 = self.ball2_radius * self.scale

        painter.setBrush(Qt.GlobalColor.cyan)
        painter.drawEllipse(center2, rayon_visuel2, rayon_visuel2)

        # --- Dessine la balle 3 ---
        center3 = QPointF(self.ball3_body.position.x, self.ball3_body.position.y)
        rayon_visuel3 = self.ball3_radius * self.scale

        painter.setBrush(Qt.GlobalColor.yellow)
        painter.drawEllipse(center3, rayon_visuel3, rayon_visuel3)

    def update_graphs(self):
        ec1 = 0.5 * self.ball1_body.mass * (self.ball1_body.velocity.x ** 2 + self.ball1_body.velocity.y ** 2)
        ec2 = 0.5 * self.ball2_body.mass * (self.ball2_body.velocity.x ** 2 + self.ball2_body.velocity.y ** 2)
        ec3 = 0.5 * self.ball3_body.mass * (self.ball3_body.velocity.x ** 2 + self.ball3_body.velocity.y ** 2)

        self.__controller.modify_graph(ec1, ec2, ec3)

    def force(self):
        pos1 = self.ball1_body.position
        pos2 = self.ball2_body.position
        pos3 = self.ball3_body.position

        direction1 = pos2 - pos1
        direction2 = pos3 - pos1
        direction3 = pos3 - pos2

        distance1 = direction1.length
        distance2 = direction2.length
        distance3 = direction3.length

        self.__controller.appliquer_force(self.ball1_body, self.ball2_body, self.ball3_body, pos1, pos2, pos3,
                                          distance1, distance2, distance3, direction1, direction2,
                                          direction3)
