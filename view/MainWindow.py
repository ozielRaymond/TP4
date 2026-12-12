from typing import TYPE_CHECKING

from PyQt6.QtGui import QAction
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QMainWindow, QVBoxLayout, QWidget, QPushButton, QMenu
from PyQt6.uic import loadUi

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

    actionModifier_les_param_de_simul: QAction

    def __init__(self):
        super().__init__()
        loadUi("view/ui/main_window.ui", self)
        self.simulation = ThreeBodyCanvas()

        self.centralLayout.insertWidget(0, self.simulation, alignment=Qt.AlignmentFlag.AlignCenter)

        self.canvas_corp1 = CanvasCorp("Red")
        self.canvas_corp2 = CanvasCorp("Blue")
        self.canvas_corp3 = CanvasCorp("Green")

        self.verticalLayoutTab1.addWidget(self.canvas_corp1)
        self.verticalLayoutTab2.addWidget(self.canvas_corp2)
        self.verticalLayoutTab3.addWidget(self.canvas_corp3)

        self.resize(1000, 800)

        if TYPE_CHECKING:
            self.__controller: MainController | None = None

        self.startButton.setEnabled(True)
        self.clearButton.setEnabled(False)
        self.pauseButton.setEnabled(False)
        self.resumeButton.setEnabled(False)
        self.actionModifier_les_param_de_simul.triggered.connect(self.open_parametres_simulation)

    def open_parametres_simulation(self):
        dialog = DialogWindow(self)
        dialog.set_controller(self.__controller)
        dialog.init_valeurs()
        dialog.exec()

    def set_controller(self, controller):
        self.__controller = controller
        self.simulation.set_controller(controller)
