from PyQt6.QtCore import pyqtSignal, QObject

CONSTANTE_GRAVITATIONNELLE = 6.6743 * 10 ** -11


class ThreeBodyModel(QObject):
    __masse_body_one: float = None
    __masse_body_two: float = None
    __masse_body_three: float = None

    __position_body_one: float = None
    __position_body_two: float = None
    __position_body_three: float = None

    __G: float = None

    bodiesChanged = pyqtSignal()

    def __init__(self):
        super().__init__()
        self.__masse_body_one = 5
        self.__masse_body_two = 3
        self.__masse_body_three = 10

        # TODO Ajouter positions initiales
        self.__position_body_one = None
        self.__position_body_two = None
        self.__position_body_three = None

        self.__G = CONSTANTE_GRAVITATIONNELLE

    def appliquer_force(self, ball_body, ball2_body, pos1, pos2, distance, direction):

        intensite = 50000000
        force_resultat = intensite / (distance ** 2)

        force = direction.normalized() * force_resultat

        point1 = (pos1.x, pos1.y)
        point2 = (pos2.x, pos2.y)

        # attraction
        ball_body.apply_force_at_world_point((force.x, force.y), point1)
        ball2_body.apply_force_at_world_point((-force.x, -force.y), point2)

        print(f"force = {force_resultat}")


