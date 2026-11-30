from typing import TYPE_CHECKING
from model.three_body_model import ThreeBodyModel

if TYPE_CHECKING:
    from controller.main_controller import MainController  # uniquement pour

class ThreeBodyCanvas:
    __cached_three_body_problem : ThreeBodyModel | None

    def __init__(self):
        super().__init__()
        if TYPE_CHECKING:
            self.__controller: MainController | None = None


        self.__cached_three_body_problem = None

    def set_controller(self,controller):
        self.__controller=controller

    # TODO Implémenter le gestion de la simulation
    def draw_graphics(self):
        return

    def on_three_body_changed(self,problem):
        self.__cached_three_body_problem = problem
        self.draw_graphics()

