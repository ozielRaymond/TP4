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

    @staticmethod
    def appliquer_force(ball1_body, ball2_body, ball3_body, pos1, pos2, pos3, distance1, distance2, distance3, distance4, direction1, direction2, direction3, direction4):
        intensite = 50000000

        force_resultat1 = intensite / (distance1 ** 2)
        force1 = direction1.normalized() * force_resultat1

        force_resultat2 = intensite / (distance2 ** 2)
        force2 = direction2.normalized() * force_resultat2

        force_resultat3 = intensite / (distance3 ** 2)
        force3 = direction3.normalized() * force_resultat3

        force_resultat4 = intensite / (distance4 ** 2)
        force4 = direction4.normalized() * force_resultat4

        point1 = (pos1.x, pos1.y)
        point2 = (pos2.x, pos2.y)
        point3 = (pos3.x, pos3.y)

        # attraction
        ball1_body.apply_force_at_world_point(force1, point1)
        ball2_body.apply_force_at_world_point(-force1, point2)

        ball1_body.apply_force_at_world_point(force2, point1)
        ball3_body.apply_force_at_world_point(-force2, point3)

        ball2_body.apply_force_at_world_point(force3, point2)
        ball3_body.apply_force_at_world_point(-force3, point3)
