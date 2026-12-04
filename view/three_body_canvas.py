from typing import TYPE_CHECKING
from model.three_body_model import ThreeBodyModel
from PyQt6.QtWidgets import QWidget
import pymunk
from pymunk import Vec2d
from PyQt6.QtWidgets import QApplication, QWidget
from PyQt6.QtGui import QPainter, QBrush
from PyQt6.QtCore import QTimer, Qt, QPointF
import math

if TYPE_CHECKING:
    from controller.main_controller import MainController  # uniquement pour

#class ThreeBodyCanvas:
#    __cached_three_body_problem : ThreeBodyModel | None
#
#    def __init__(self):
#        super().__init__()
#        if TYPE_CHECKING:
#            self.__controller: MainController | None = None
#
#
#        self.__cached_three_body_problem = None
#
#    def set_controller(self,controller):
#        self.__controller=controller
#
#    # TODO Implémenter le gestion de la simulation
#    def draw_graphics(self):
#        return
#
#    def on_three_body_changed(self,problem):
#        self.__cached_three_body_problem = problem
#        self.draw_graphics()

class ThreeBodyCanvas(QWidget):
    def __init__(self):

        super().__init__()
        if TYPE_CHECKING:
            self.__controller: MainController | None = None
        #
        #
            self.__cached_three_body_problem = None

        self.W, self.H = 600, 400
        self.setFixedSize(self.W, self.H)

        self.timer = QTimer()
        self.timer.timeout.connect(self.update_simulation)
        self.timer.start(16)

        self.init_simulation()

    def set_controller(self, controller):
        self.__controller=controller

    def init_simulation(self):
        # Espace
        self.space = pymunk.Space()
        #self.space.gravity = (0, -900)
        #self.space.damping=0.6

        # --- SOL -------------------------------------------------
        # Segment statique de (0, 50) à (600, 50)
        ground_y = 5

        #le static_body évite de créer un corps dynamique pour le sol, il est fixe
        ground_shape = pymunk.Segment(self.space.static_body,
                                (0, ground_y),
                                (600, ground_y),
                                2)
        ground_shape.elasticity = 0.8
        ground_shape.friction = 0.8
        self.space.add(ground_shape)

        #mur
        mur_droite = 595
        mur_gauche = 5

        mur_droite_shape = pymunk.Segment(self.space.static_body,(mur_droite,5),(mur_droite,1000),2)
        mur_droite_shape.elasticity = 0.8
        mur_droite_shape.friction = 0.8
        self.space.add(mur_droite_shape)

        mur_gauche_shape = pymunk.Segment(self.space.static_body, (mur_gauche, 5), (mur_gauche, 1000), 2)
        mur_gauche_shape.elasticity = 0.8
        mur_gauche_shape.friction = 0.8
        self.space.add(mur_gauche_shape)

        #plafond

        plafond_y = 400

        plafond_shape = pymunk.Segment(self.space.static_body,(0, plafond_y),(600, plafond_y),2)
        plafond_shape.elasticity = 0.8
        plafond_shape.friction = 0.8
        self.space.add(plafond_shape)


        # --- BOULE -----------------------------------------------
        mass = 5000
        self.ball_radius = 20
        # L'objet physique de la balle est créé avec un corps dynamique et une forme circulaire
        self.ball_body = pymunk.Body(mass, pymunk.moment_for_circle(mass, 0, self.ball_radius))
        self.ball_body.position = (300, 225)
        # L'objet forme de la balle est créé avec un cercle et associé au corps dynamique
        ball_shape = pymunk.Circle(self.ball_body, self.ball_radius)
        ball_shape.elasticity = 1.05
        ball_shape.friction = 1
        #self.ball_body.apply_impulse_at_local_point((1000,100),(0,15))

        self.space.add(self.ball_body, ball_shape)

        # --- BOULE 2-----------------------------------------------
        mass = 5

        self.ball2_radius = 20
        self.ball2_body = pymunk.Body(mass, pymunk.moment_for_circle(mass, 0, self.ball2_radius))
        self.ball2_body.position = (550, 100)

        ball2_shape = pymunk.Circle(self.ball2_body, self.ball2_radius)
        ball2_shape.elasticity = 1.05
        ball2_shape.friction = 1
        self.ball2_body.apply_impulse_at_local_point((-1000, -100), (0, -15))


        self.space.add(self.ball2_body, ball2_shape)



    def update_simulation(self):
        dt = 1 / 60
        self.force()
        self.space.step(dt)
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        #Améliore l'affichage des diagonales trop pixelisées
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        # Repère pymunk : origine en bas à gauche, Y vers le haut
        painter.translate(0, self.H)
        painter.scale(1, -1)

        # --- Dessine le sol ---
        painter.setBrush(Qt.GlobalColor.gray)
        painter.drawRect(0, 0, self.W, 5)

        #dessiner plafond<
        painter.setBrush(Qt.GlobalColor.gray)
        painter.drawRect(0, 398, 595, 450)

        #dessiner mur droite
        painter.setBrush(Qt.GlobalColor.gray)
        painter.drawRect(595, 5, 1000, 600)

        #dessiner mur gauche
        painter.setBrush(Qt.GlobalColor.gray)
        painter.drawRect(0, 0, 5, 1000)


        # --- Dessine la balle ---
        center = QPointF(self.ball_body.position.x, self.ball_body.position.y)
        painter.setBrush(Qt.GlobalColor.red)
        painter.drawEllipse(center, self.ball_radius, self.ball_radius)

        # --- Dessine la balle 2 ---
        center2 = QPointF(self.ball2_body.position.x, self.ball2_body.position.y)
        painter.setBrush(Qt.GlobalColor.blue)
        painter.drawEllipse(center2, self.ball2_radius, self.ball2_radius)

        # --- Décoration rotation (ligne orientée) ---
        self.draw_radius(painter, self.ball_body.angle, center, self.ball_radius)
        self.draw_radius(painter, self.ball2_body.angle, center2, self.ball2_radius)



    def draw_radius(self, painter, angle, center: QPointF, radius):
        #painter.save sauvegarde la position et la rotation actuelles du peintre.
        painter.save()
        painter.setPen(Qt.GlobalColor.white)
        #Autre approche ici on va deplacer le painter et l'orienter
        painter.translate(center)
        painter.rotate(math.degrees(angle))
        #On dessine dans le nouveau repère
        painter.drawLine(0,0,int(radius * 0.8),0)

        #painter.restore remet le peintre dans son état initial.
        painter.restore()

    #dans le modèle ?
    def force(self):
        pos1 = self.ball_body.position
        pos2 = self.ball2_body.position
        direction = pos2 - pos1
        distance = direction.length

        distance_influence = 200

        intensite = 50000000

        if distance < 1:
           return


        if distance <= distance_influence:

            #if distance < distance_influence/2:

                #intensite = intensite*2

            force_resultat = intensite / (distance**2)

            force = direction.normalized() * force_resultat

            point1 = (pos1.x, pos1.y)
            point2 = (pos2.x, pos2.y)

            #attraction
            self.ball_body.apply_force_at_world_point((force.x, force.y), point1)
            self.ball2_body.apply_force_at_world_point((-force.x, -force.y), point2)

            #repultion
            #self.ball_body.apply_force_at_world_point((-force.x, -force.y), point1)
            #self.ball2_body.apply_force_at_world_point((force.x, force.y), point2)


            print(f"force = {force_resultat}")

        if distance > distance_influence:
            print("force = 0")
