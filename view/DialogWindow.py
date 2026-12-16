from PyQt6.QtWidgets import QDialog, QSpinBox, QDoubleSpinBox
from PyQt6.uic import loadUi
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from controller.main_controller import MainController


class DialogWindow(QDialog):
    doubleSpinBoxCorp1: QDoubleSpinBox
    doubleSpinBoxCorp2: QDoubleSpinBox
    doubleSpinBoxCorp3: QDoubleSpinBox
    doubleSpinBoxConstanteGravitationnelle: QSpinBox

    doubleSpinBox1X: QDoubleSpinBox
    doubleSpinBox2X: QDoubleSpinBox
    doubleSpinBox3X: QDoubleSpinBox

    doubleSpinBox1Y: QDoubleSpinBox
    doubleSpinBox2Y: QDoubleSpinBox
    doubleSpinBox3Y: QDoubleSpinBox

    def __init__(self, parent=None):
        super().__init__(parent)
        loadUi("view/ui/dialog_window.ui", self)

        if TYPE_CHECKING:
            self.__controller: MainController | None = None

        self.gravity_factor = 1000000

        self.accepted.connect(self.set_valeurs)

    def set_valeurs(self):
        self.__controller.set_mass1(self.doubleSpinBoxCorp1.value())
        self.__controller.set_mass2(self.doubleSpinBoxCorp2.value())
        self.__controller.set_mass3(self.doubleSpinBoxCorp3.value())

        velocity1 = (self.valeur_champ(self.doubleSpinBox1X, self._vitesses_origine[0][0]),
                     self.valeur_champ(self.doubleSpinBox1Y, self._vitesses_origine[0][1]))
        self.__controller.set_veloctiy1(velocity1)

        velocity2 = (self.valeur_champ(self.doubleSpinBox2X, self._vitesses_origine[1][0]),
                     self.valeur_champ(self.doubleSpinBox2Y, self._vitesses_origine[1][1]))
        self.__controller.set_veloctiy2(velocity2)

        velocity3 = (self.valeur_champ(self.doubleSpinBox3X, self._vitesses_origine[2][0]),
                     self.valeur_champ(self.doubleSpinBox3Y, self._vitesses_origine[2][1]))
        self.__controller.set_veloctiy3(velocity3)

        self.__controller.set_gravitation(self.doubleSpinBoxConstanteGravitationnelle.value() * self.gravity_factor)

        self.__controller.appliquer_disposition()

    def set_controller(self, controller):
        self.__controller = controller

    def valeur_champ(self, spinbox, valeur_origine):
        if spinbox.value() == round(valeur_origine, spinbox.decimals()):
            return valeur_origine
        return spinbox.value()

    def init_valeurs(self):
        self.doubleSpinBoxCorp1.setDecimals(2)
        self.doubleSpinBoxCorp2.setDecimals(2)
        self.doubleSpinBoxCorp3.setDecimals(2)

        self.doubleSpinBoxCorp1.setRange(0.05, 10)
        self.doubleSpinBoxCorp2.setRange(0.05, 10)
        self.doubleSpinBoxCorp3.setRange(0.05, 10)

        self.doubleSpinBoxCorp1.setSingleStep(0.1)
        self.doubleSpinBoxCorp2.setSingleStep(0.1)
        self.doubleSpinBoxCorp3.setSingleStep(0.1)

        self.doubleSpinBox1X.setRange(-1000, 1000)
        self.doubleSpinBox2X.setRange(-1000, 1000)
        self.doubleSpinBox3X.setRange(-1000, 1000)

        self.doubleSpinBox1Y.setRange(-1000, 1000)
        self.doubleSpinBox2Y.setRange(-1000, 1000)
        self.doubleSpinBox3Y.setRange(-1000, 1000)

        self.doubleSpinBox1X.setSingleStep(0.1)
        self.doubleSpinBox2X.setSingleStep(0.1)
        self.doubleSpinBox3X.setSingleStep(0.1)

        self.doubleSpinBox1Y.setSingleStep(0.1)
        self.doubleSpinBox2Y.setSingleStep(0.1)
        self.doubleSpinBox3Y.setSingleStep(0.1)

        self.doubleSpinBox1X.setDecimals(1)
        self.doubleSpinBox2X.setDecimals(1)
        self.doubleSpinBox3X.setDecimals(1)

        self.doubleSpinBox1Y.setDecimals(1)
        self.doubleSpinBox2Y.setDecimals(1)
        self.doubleSpinBox3Y.setDecimals(1)

        velocity1 = self.__controller.get_velocity1()
        velocity2 = self.__controller.get_velocity2()
        velocity3 = self.__controller.get_velocity3()

        self._vitesses_origine = ((velocity1[0], velocity1[1]), (velocity2[0], velocity2[1]),
                                  (velocity3[0], velocity3[1]),)

        self.doubleSpinBox1X.setValue(velocity1[0])
        self.doubleSpinBox2X.setValue(velocity2[0])
        self.doubleSpinBox3X.setValue(velocity3[0])

        self.doubleSpinBox1Y.setValue(velocity1[1])
        self.doubleSpinBox2Y.setValue(velocity2[1])
        self.doubleSpinBox3Y.setValue(velocity3[1])

        self.doubleSpinBoxConstanteGravitationnelle.setRange(1, 10)
        self.doubleSpinBoxConstanteGravitationnelle.setValue(
            int(self.__controller.get_gravitation() / self.gravity_factor))

        self.doubleSpinBoxCorp1.setValue(self.__controller.get_mass1())
        self.doubleSpinBoxCorp2.setValue(self.__controller.get_mass2())
        self.doubleSpinBoxCorp3.setValue(self.__controller.get_mass3())
