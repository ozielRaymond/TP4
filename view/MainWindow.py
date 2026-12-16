import random
from typing import TYPE_CHECKING

from PyQt6.QtGui import QAction, QActionGroup
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QMainWindow, QVBoxLayout, QWidget, QPushButton, QMenu, QComboBox
from PyQt6.uic import loadUi
import math

from view.DialogWindow import DialogWindow
from view.CanvasCorp import CanvasCorp
from view.three_body_canvas import ThreeBodyCanvas

if TYPE_CHECKING:
    from controller.main_controller import MainController  # uniquement pour


class MainWindow(QMainWindow):
    centralLayout: QVBoxLayout
    tab_corp_1: QWidget
    tab_corp_2: QWidget
    tab_corp_3: QWidget
    verticalLayoutTab1: QVBoxLayout
    verticalLayoutTab2: QVBoxLayout
    verticalLayoutTab3: QVBoxLayout

    startButton: QPushButton
    clearButton: QPushButton
    pauseButton: QPushButton
    resumeButton: QPushButton

    menuOptions: QMenu
    actionAl_atoire: QAction

    actionModifier_les_param_de_simul: QAction
    actionorbite_de_Moore_Chenciner_Montgomery_Demo: QAction
    actionChoisir_Positions: QAction
    actionDeux_planetes_orbite: QAction
    actionTriangle_de_lagrange : QAction


    def __init__(self):
        super().__init__()
        loadUi("view/ui/main_window.ui", self)

        # Création d'un groupe d'actions exclusives
        self.groupe_disposition = QActionGroup(self)

        self.groupe_disposition.addAction(self.actionAl_atoire)
        self.groupe_disposition.addAction(
            self.actionorbite_de_Moore_Chenciner_Montgomery_Demo
        )
        self.groupe_disposition.addAction(self.actionDeux_planetes_orbite)
        self.groupe_disposition.addAction(self.actionChoisir_Positions)
        self.groupe_disposition.addAction(self.actionTriangle_de_lagrange)


        # Une seule option peut être cochée à la fois
        self.groupe_disposition.setExclusive(True)

        self.simulation = ThreeBodyCanvas()

        self.centralLayout.insertWidget(0, self.simulation, alignment=Qt.AlignmentFlag.AlignCenter)

        self.combo_suivi = QComboBox()

        self.combo_suivi.addItems([
            "Aucune caméra",
            "Suivre la boule rouge",
            "Suivre la boule bleu",
            "Suivre la boule jaune"
        ])

        self.centralLayout.insertWidget(
            1,
            self.combo_suivi,
            alignment=Qt.AlignmentFlag.AlignCenter
        )

        self.combo_suivi.currentIndexChanged.connect(
            self.simulation.suivre_boule
        )

        self.canvas_corp1 = CanvasCorp("Red")
        self.canvas_corp2 = CanvasCorp("Cyan")
        self.canvas_corp3 = CanvasCorp("Yellow")

        self.verticalLayoutTab1.addWidget(self.canvas_corp1)
        self.verticalLayoutTab2.addWidget(self.canvas_corp2)
        self.verticalLayoutTab3.addWidget(self.canvas_corp3)

        self.resize(1000, 800)

        if TYPE_CHECKING:
            self.__controller: MainController | None = None

        self.actionChoisir_Positions.setChecked(True)
        self.simulation.set_deplacement_autorise(True)

        self.startButton.setEnabled(True)
        self.clearButton.setEnabled(False)
        self.pauseButton.setEnabled(False)
        self.resumeButton.setEnabled(False)
        self.actionModifier_les_param_de_simul.triggered.connect(self.open_parametres_simulation)
        self.actionAl_atoire.triggered.connect(self.random_preset)
        self.actionorbite_de_Moore_Chenciner_Montgomery_Demo.triggered.connect(self.orbite_demo)
        self.actionDeux_planetes_orbite.triggered.connect(self.deux_planetes_orbite)
        self.actionChoisir_Positions.triggered.connect(self.position_choisis)
        self.groupe_disposition.triggered.connect(self.changer_mode_disposition)
        self.actionTriangle_de_lagrange.triggered.connect(self.triangle_lagrange)

    def changer_mode_disposition(self, action):

        if action == self.actionChoisir_Positions:
            self.simulation.set_deplacement_autorise(True)

        else:
            self.simulation.set_deplacement_autorise(False)

    def triangle_lagrange(self):
        G = 2000000
        m = 5
        L = 200
        centre_x = 500
        centre_y = 200

        self.__controller.set_gravitation(G)
        self.__controller.set_mass1(m)
        self.__controller.set_mass2(m)
        self.__controller.set_mass3(m)

        # Rayon du cercle passant par les sommets du triangle
        R = L / math.sqrt(3)

        # Vitesse d'une masse sur son orbite circulaire
        v = math.sqrt(G * m / L)
        vx = v * math.sqrt(3) / 2
        vy = v / 2

        # Positions des trois sommets
        position1 = (centre_x + R, centre_y)
        position2 = (centre_x - R / 2, centre_y + L / 2)
        position3 = (centre_x - R / 2, centre_y - L / 2)

        self.__controller.set_position_1(position1)
        self.__controller.set_position_2(position2)
        self.__controller.set_position_3(position3)

        # Vitesses tangentielles pour une rotation antihoraire
        self.__controller.set_veloctiy1((0, v))
        self.__controller.set_veloctiy2((-vx, -vy))
        self.__controller.set_veloctiy3((vx, -vy))

        self.__controller.appliquer_disposition()

    def position_choisis(self):
        gravity_factor = 1000000

        random_gravitation = random.randint(gravity_factor, 10 * gravity_factor)
        self.__controller.set_gravitation(random_gravitation)

        self.__controller.set_mass1(random.randint(1, 10))
        self.__controller.set_mass2(random.randint(1, 10))
        self.__controller.set_mass3(random.randint(1, 10))

        pos_1 = random.randint(100, 900), random.randint(80, 320)
        pos_2 = random.randint(100, 900), random.randint(80, 320)
        pos_3 = random.randint(100, 900), random.randint(80, 320)

        self.__controller.set_position_1(pos_1)
        self.__controller.set_position_2(pos_2)
        self.__controller.set_position_3(pos_3)

        options_vitesse = list(range(0, 10))

        v = options_vitesse[random.randint(0, len(options_vitesse) - 1)]

        # Modifier les signes et normes
        # Utilisation de l'IA pour le calcul d'un range de vitesse raisonable
        velocity_1 = (v * 0.46620369, v * 0.43236573)
        velocity_2 = (v * 0.46620369, v * 0.43236573)
        velocity_3 = (v * -0.93240737, v * -0.86473146)

        self.__controller.set_veloctiy1(velocity_1)
        self.__controller.set_veloctiy2(velocity_2)
        self.__controller.set_veloctiy3(velocity_3)

    def orbite_demo(self):
        G = 2000000
        m = 5  # les trois masses doivent être égales
        L = 200

        self.__controller.set_gravitation(G)

        self.__controller.set_mass1(m)
        self.__controller.set_mass2(m)
        self.__controller.set_mass3(m)

        v = math.sqrt(G * m / L)

        x, y = 0.97000436, 0.24308753
        vx3, vy3 = -0.93240737, -0.86473146
        vx12, vy12 = 0.46620369, 0.43236573

        position1 = 500 - L * x, 200 + L * y
        position2 = 500 + L * x, 200 - L * y
        position3 = 500, 200

        self.__controller.set_position_1(position1)
        self.__controller.set_position_2(position2)
        self.__controller.set_position_3(position3)

        velocity1 = v * vx12, v * vy12
        velocity2 = v * vx12, v * vy12
        velocity3 = v * vx3, v * vy3

        self.__controller.set_veloctiy1(velocity1)
        self.__controller.set_veloctiy2(velocity2)
        self.__controller.set_veloctiy3(velocity3)

    def deux_planetes_orbite(self):
        # Deux petites boules (rouge et cyan) tournent autour d'une grosse boule centrale (jaune).
        # Valeurs validées en simulation : les deux orbites restent presque circulaires.
        G = 1000000
        masse_centre = 10
        masse_planete = 0.2
        centre_x, centre_y = 500, 200
        rayon_interne = 150
        rayon_externe = 300

        self.__controller.set_gravitation(G)

        self.__controller.set_mass1(masse_planete)
        self.__controller.set_mass2(masse_planete)
        self.__controller.set_mass3(masse_centre)

        # Vitesse circulaire = racine(G * masse de ce qui est à l'intérieur / rayon)
        v_interne = math.sqrt(G * (masse_centre + masse_planete) / rayon_interne)
        v_externe = math.sqrt(G * (masse_centre + 2 * masse_planete) / rayon_externe)

        # Vitesse du système (centre + planète interne) pour que la quantité de mouvement totale soit nulle
        masse_totale = masse_centre + 2 * masse_planete
        v_systeme = -masse_planete * v_externe / masse_totale
        v_centre = v_systeme + masse_planete * v_interne / (masse_centre + masse_planete)

        # Planète 1 à gauche, planète 2 à droite, les deux tournent dans le sens antihoraire
        self.__controller.set_position_1((centre_x - rayon_interne, centre_y))
        self.__controller.set_position_2((centre_x + rayon_externe, centre_y))
        self.__controller.set_position_3((centre_x, centre_y))

        self.__controller.set_veloctiy1((0, v_centre - v_interne))
        self.__controller.set_veloctiy2((0, v_systeme + v_externe))
        self.__controller.set_veloctiy3((0, v_centre))

    def random_preset(self):
        gravity_factor = 1000000

        random_gravitation = random.randint(gravity_factor, 10 * gravity_factor)
        self.__controller.set_gravitation(random_gravitation)

        self.__controller.set_mass1(random.randint(1, 10))
        self.__controller.set_mass2(random.randint(1, 10))
        self.__controller.set_mass3(random.randint(1, 10))

        # TODO Fixe les positions

        random_pos_1 = random.randint(100, 900), random.randint(80, 320)
        random_pos_2 = random.randint(100, 900), random.randint(80, 320)
        random_pos_3 = random.randint(100, 900), random.randint(80, 320)

        self.__controller.set_position_1(random_pos_1)
        self.__controller.set_position_2(random_pos_2)
        self.__controller.set_position_3(random_pos_3)

        random_speed_1X = random.randint(0, 300)
        random_speed_2X = random.randint(0, 300)
        random_speed_3X = random.randint(0, 300)

        random_speed_1Y = random.randint(0, 300)
        random_speed_2Y = random.randint(0, 300)
        random_speed_3Y = random.randint(0, 300)

        random_sign_1X = random.randint(0, 1) * 2 - 1
        random_sign_2X = random.randint(0, 1) * 2 - 1
        random_sign_3X = random.randint(0, 1) * 2 - 1

        random_sign_1Y = random.randint(0, 1) * 2 - 1
        random_sign_2Y = random.randint(0, 1) * 2 - 1
        random_sign_3Y = random.randint(0, 1) * 2 - 1


        # TODO Modifier les signes et normes
        # Utilisation de l'IA pour le calcul d'un range de vitesse raisonable
        velocity_1 = (random_speed_1X*random_sign_1X, random_speed_1Y*random_sign_1Y)
        velocity_2 = (random_speed_2X*random_sign_2X, random_speed_2Y*random_sign_2Y)
        velocity_3 = (random_speed_3X*random_sign_3X, random_speed_3Y*random_sign_3Y)

        self.__controller.set_veloctiy1(velocity_1)
        self.__controller.set_veloctiy2(velocity_2)
        self.__controller.set_veloctiy3(velocity_3)

    def open_parametres_simulation(self):
        dialog = DialogWindow(self)
        dialog.set_controller(self.__controller)
        dialog.init_valeurs()
        dialog.exec()

    def set_controller(self, controller):
        self.__controller = controller
        self.simulation.set_controller(controller)
