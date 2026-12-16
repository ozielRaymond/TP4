from typing import TYPE_CHECKING

from PyQt6.QtCore import Qt
from PyQt6.QtGui import QAction, QActionGroup
from PyQt6.QtWidgets import QMainWindow, QVBoxLayout, QWidget, QPushButton, QMenu, QComboBox
from PyQt6.uic import loadUi

from view.CanvasCorp import CanvasCorp
from view.DialogWindow import DialogWindow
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
    actionTriangle_de_lagrange: QAction

    def __init__(self):
        super().__init__()
        loadUi("view/ui/main_window.ui", self)

        self.groupe_disposition = QActionGroup(self)

        self.groupe_disposition.addAction(self.actionAl_atoire)
        self.groupe_disposition.addAction(self.actionorbite_de_Moore_Chenciner_Montgomery_Demo)
        self.groupe_disposition.addAction(self.actionDeux_planetes_orbite)
        self.groupe_disposition.addAction(self.actionChoisir_Positions)
        self.groupe_disposition.addAction(self.actionTriangle_de_lagrange)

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

        self.actionorbite_de_Moore_Chenciner_Montgomery_Demo.setChecked(True)
        self.simulation.set_deplacement_autorise(False)

        self.startButton.setEnabled(True)
        self.clearButton.setEnabled(False)
        self.pauseButton.setEnabled(False)
        self.resumeButton.setEnabled(False)

        self.actionModifier_les_param_de_simul.triggered.connect(self.open_parametres_simulation)
        self.actionAl_atoire.triggered.connect(self.random_preset)
        self.actionorbite_de_Moore_Chenciner_Montgomery_Demo.triggered.connect(self.orbite_demo)
        self.actionDeux_planetes_orbite.triggered.connect(self.deux_planetes_orbite)
        self.actionTriangle_de_lagrange.triggered.connect(self.triangle_lagrange)
        self.groupe_disposition.triggered.connect(self.changer_mode_disposition)

    def changer_mode_disposition(self, action):

        if action == self.actionChoisir_Positions:
            self.simulation.set_deplacement_autorise(True)

        else:
            self.simulation.set_deplacement_autorise(False)

    def triangle_lagrange(self):
        self.__controller.charger_disposition("triangle_lagrange")

    def orbite_demo(self):
        self.__controller.charger_disposition("orbite_demo")

    def deux_planetes_orbite(self):
        self.__controller.charger_disposition("deux_planetes")

    def random_preset(self):
        self.__controller.charger_disposition("aleatoire")

    def open_parametres_simulation(self):
        dialog = DialogWindow(self)
        dialog.set_controller(self.__controller)
        dialog.init_valeurs()
        dialog.exec()

    def set_controller(self, controller):
        self.__controller = controller
        self.simulation.set_controller(controller)
