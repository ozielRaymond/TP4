from model.three_body_model import ThreeBodyModel
from view.three_body_canvas import ThreeBodyCanvas
from view.MainWindow import MainWindow


class MainController:
    __view: MainWindow
    __model: ThreeBodyModel
    __canvas: ThreeBodyCanvas

    def __init__(self, view, model):
        self.__view = view
        self.__model = model
        self.__canvas = view.simulation
        self.__canvas.set_model(self.__model)

        self.__view.startButton.clicked.connect(self.commencer_simulation)
        self.__view.pauseButton.clicked.connect(self.pause_simulation)
        self.__view.resumeButton.clicked.connect(self.resume_simulation)
        self.__view.clearButton.clicked.connect(self.clear_simulation)

    def set_velocity1(self, velocity1):
        self.__model.velocity1 = velocity1

    def set_velocity2(self, velocity2):
        self.__model.velocity2 = velocity2

    def set_velocity3(self, velocity3):
        self.__model.velocity3 = velocity3

    def set_position_1(self, position):
        self.__model.positon1 = position

    def set_position_2(self, position):
        self.__model.positon2 = position

    def set_position_3(self, position):
        self.__model.positon3 = position

    def charger_disposition(self, nom):
        if nom == "triangle_lagrange":
            self.__model.triangle_lagrange()
        elif nom == "orbite_demo":
            self.__model.orbite_demo()
        elif nom == "deux_planetes":
            self.__model.deux_planetes_orbite()
        elif nom == "aleatoire":
            self.__model.random_preset()

        self.appliquer_disposition()

    def appliquer_disposition(self):
        self.__canvas.appliquer_disposition()
        self.__view.canvas_corp1.clear()
        self.__view.canvas_corp2.clear()
        self.__view.canvas_corp3.clear()

    def get_gravitation(self):
        return self.__model.G

    def set_gravitation(self, gravitation):
        self.__model.G = gravitation

    def appliquer_force(self, ball1_body, ball2_body, ball3_body, pos1, pos2, pos3, distance1, distance2, distance3,
                        direction1, direction2, direction3):
        self.__model.appliquer_force(ball1_body, ball2_body, ball3_body, pos1, pos2, pos3, distance1, distance2,
                                     distance3, direction1, direction2, direction3)

    def get_mass1(self):
        return self.__model.mass1

    def get_mass2(self):
        return self.__model.mass2

    def get_mass3(self):
        return self.__model.mass3

    def set_mass1(self, mass1):
        self.__model.mass1 = mass1

    def set_mass2(self, mass2):
        self.__model.mass2 = mass2

    def set_mass3(self, mass3):
        self.__model.mass3 = mass3

    def get_velocity1(self):
        return self.__model.ball1_body.velocity

    def get_velocity2(self):
        return self.__model.ball2_body.velocity

    def get_velocity3(self):
        return self.__model.ball3_body.velocity

    def commencer_simulation(self):
        self.__canvas.commencer_simulation()
        self.__view.pauseButton.setEnabled(True)
        self.__view.clearButton.setEnabled(True)
        self.__view.resumeButton.setEnabled(False)
        self.__view.menuOptions.setEnabled(False)

    def pause_simulation(self):
        self.__canvas.pause_simulation()
        self.__view.resumeButton.setEnabled(True)
        self.__view.pauseButton.setEnabled(False)

    def resume_simulation(self):
        self.__canvas.resume_simulation()
        self.__view.resumeButton.setEnabled(False)
        self.__view.pauseButton.setEnabled(True)

    def clear_simulation(self):
        self.__canvas.clear_simulation()
        self.__view.canvas_corp1.clear()
        self.__view.canvas_corp2.clear()
        self.__view.canvas_corp3.clear()
        self.__view.menuOptions.setEnabled(True)
        self.__view.pauseButton.setEnabled(False)
        self.__view.resumeButton.setEnabled(False)

    def modify_graph(self, ec1, ec2, ec3):
        self.__view.canvas_corp1.plot(ec1)
        self.__view.canvas_corp2.plot(ec2)
        self.__view.canvas_corp3.plot(ec3)
