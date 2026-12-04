from PyQt6.QtWidgets import QPushButton, QMainWindow, QVBoxLayout, QSpinBox, QProgressBar, QComboBox, QLineEdit, \
    QWidget, QHBoxLayout
from PyQt6.uic import loadUi
from typing import TYPE_CHECKING
from view import three_body_canvas
from view.three_body_canvas import ThreeBodyCanvas
from view.MPLCanvasCorp import MPLCanvasCorp

if TYPE_CHECKING:
    from controller.main_controller import MainController  # uniquement pour

class MainWindow(QMainWindow):
    centralLayout : QVBoxLayout
    tab_corp_1 : QWidget
    tab_corp_2 : QWidget
    tab_corp_3 : QWidget
    verticalLayoutTab1 : QVBoxLayout

    def __init__(self):
        super().__init__()
        loadUi("view/ui/main_window.ui", self)
        simulation = ThreeBodyCanvas()
        self.centralLayout.insertWidget(0, simulation)

        canvasCorp1 = MPLCanvasCorp()

        self.verticalLayoutTab1.addWidget(canvasCorp1)




        self.resize(1000,800)

        if TYPE_CHECKING:
            self.__controller: MainController | None = None

    def set_controller(self,controller):
        self.__controller = controller
