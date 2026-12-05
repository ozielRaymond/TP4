from model.three_body_model import ThreeBodyModel
from view.three_body_canvas import ThreeBodyCanvas
from view.MainWindow import MainWindow


class MainController:
    __view: MainWindow
    __model: ThreeBodyModel
    __canvas: ThreeBodyCanvas

    def __init__(self, view, model, canvas):
        self.__view = view
        self.__model = model
        self.__canvas = canvas

    def appliquer_force(self, ball1_body, ball2_body, ball3_body, pos1, pos2, pos3, distance1, distance2, distance3, distance4, direction1, direction2, direction3, direction4):
        self.__model.appliquer_force(ball1_body, ball2_body, ball3_body, pos1, pos2, pos3, distance1, distance2, distance3, distance4, direction1, direction2, direction3, direction4)