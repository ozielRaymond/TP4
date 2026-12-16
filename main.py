from controller.main_controller import MainController
from model.three_body_model import ThreeBodyModel
from view.MainWindow import MainWindow
from PyQt6.QtWidgets import QApplication

import sys
import traceback


def qt_exception_hook(exctype, value, tb):
    traceback.print_exception(exctype, value, tb)


if __name__ == "__main__":
    sys.excepthook = qt_exception_hook

    app = QApplication(sys.argv)

    fenetre = MainWindow()
    model = ThreeBodyModel()

    controller = MainController(fenetre, model)
    fenetre.set_controller(controller)
    fenetre.show()

    sys.exit(app.exec())
