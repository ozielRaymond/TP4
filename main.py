from controller.main_controller import MainController
from model.three_body_model import ThreeBodyModel
from view.three_body_canvas import ThreeBodyCanvas
from view.MainWindow import MainWindow
from PyQt6.QtWidgets import QApplication

import sys
import traceback

if __name__ == "__main__":
    def qt_exception_hook(exctype, value, tb):
        traceback.print_exception(exctype, value, tb)

    sys.excepthook = qt_exception_hook

    app = QApplication(sys.argv)
    canvas = ThreeBodyCanvas()
    fenetre = MainWindow()
    model = ThreeBodyModel()
    controller = MainController(fenetre,model,canvas)
    fenetre.set_controller(controller)
    canvas.set_controller(controller)
    fenetre.show()


    sys.exit(app.exec())
