from model.three_body_model import ThreeBodyModel
from view.three_body_canvas import ThreeBodyCanvas
from view.MainWindow import MainWindow

class MainController :
    __view:MainWindow
    __model:ThreeBodyModel
    __canvas:ThreeBodyCanvas

    def __init__(self,view,model,canvas):
        self.__view = view
        self.__model = model
        self.__canvas = canvas

        self.__canvas.signaltest.connect(self.appliquer_force)



    def appliquer_force(self,ball_body, ball2_body, pos1, pos2, distance, direction):
        return self.__model.appliquer_force(ball_body, ball2_body, pos1, pos2, distance, direction)