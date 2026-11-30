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