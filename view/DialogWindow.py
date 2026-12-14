from PyQt6.QtWidgets import QDialog, QSpinBox, QSlider, QDoubleSpinBox
from PyQt6.uic import loadUi
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from controller.main_controller import MainController


class DialogWindow(QDialog):
    doubleSpinBoxCorp1: QSpinBox
    doubleSpinBoxCorp2: QSpinBox
    doubleSpinBoxCorp3: QSpinBox
    doubleSpinBoxConstanteGravitationnelle: QSpinBox

    horizontalSliderCorp1: QSlider
    horizontalSliderCorp2: QSlider
    horizontalSliderCorp3: QSlider
    horizontalSliderConstanteGravitationnelle: QSlider

    doubleSpinBox1X : QDoubleSpinBox
    doubleSpinBox2X : QDoubleSpinBox
    doubleSpinBox3X : QDoubleSpinBox

    doubleSpinBox1Y : QDoubleSpinBox
    doubleSpinBox2Y : QDoubleSpinBox
    doubleSpinBox3Y : QDoubleSpinBox


    def __init__(self, parent=None):
        super().__init__(parent)
        loadUi("view/ui/dialog_window.ui", self)

        if TYPE_CHECKING:
            self.__controller: MainController | None = None

        self.gravity_factor = 1000000

        self.doubleSpinBoxCorp1.valueChanged.connect(self.horizontalSliderCorp1.setValue)
        self.doubleSpinBoxCorp2.valueChanged.connect(self.horizontalSliderCorp2.setValue)
        self.doubleSpinBoxCorp3.valueChanged.connect(self.horizontalSliderCorp3.setValue)

        self.doubleSpinBoxConstanteGravitationnelle.valueChanged.connect(self.horizontalSliderConstanteGravitationnelle.setValue)

        self.horizontalSliderCorp1.valueChanged.connect(self.doubleSpinBoxCorp1.setValue)
        self.horizontalSliderCorp2.valueChanged.connect(self.doubleSpinBoxCorp2.setValue)
        self.horizontalSliderCorp3.valueChanged.connect(self.doubleSpinBoxCorp3.setValue)

        self.horizontalSliderConstanteGravitationnelle.valueChanged.connect(self.doubleSpinBoxConstanteGravitationnelle.setValue)

        self.accepted.connect(self.set_valeurs)

    def set_valeurs(self):
        self.__controller.set_mass1(self.doubleSpinBoxCorp1.value())
        self.__controller.set_mass2(self.doubleSpinBoxCorp2.value())
        self.__controller.set_mass3(self.doubleSpinBoxCorp3.value())

        velocity1 = self.doubleSpinBox1X.value(), self.doubleSpinBox1Y.value()
        self.__controller.set_veloctiy1(velocity1)

        velocity2 = self.doubleSpinBox2X.value(), self.doubleSpinBox2Y.value()
        self.__controller.set_veloctiy2(velocity2)

        velocity3 = self.doubleSpinBox3X.value(), self.doubleSpinBox3Y.value()
        self.__controller.set_veloctiy3(velocity3)

        self.__controller.set_gravitation(self.doubleSpinBoxConstanteGravitationnelle.value()*self.gravity_factor)

    def set_controller(self, controller):
        self.__controller = controller

    def init_valeurs(self):
        self.doubleSpinBox1X.setRange(-300, 300)
        self.doubleSpinBox2X.setRange(-300, 300)
        self.doubleSpinBox3X.setRange(-300, 300)

        self.doubleSpinBox1Y.setRange(-300, 300)
        self.doubleSpinBox2Y.setRange(-300, 300)
        self.doubleSpinBox3Y.setRange(-300, 300)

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

        self.doubleSpinBox1X.setValue(velocity1[0])
        self.doubleSpinBox2X.setValue(velocity2[0])
        self.doubleSpinBox3X.setValue(velocity3[0])

        self.doubleSpinBox1Y.setValue(velocity1[1])
        self.doubleSpinBox2Y.setValue(velocity2[1])
        self.doubleSpinBox3Y.setValue(velocity3[1])


        self.doubleSpinBoxConstanteGravitationnelle.setRange(0, 10)
        self.horizontalSliderConstanteGravitationnelle.setRange(0, 10)
        self.horizontalSliderConstanteGravitationnelle.setSingleStep(1)

        self.doubleSpinBoxConstanteGravitationnelle.setValue(int(self.__controller.get_gravitation()/self.gravity_factor))
        self.horizontalSliderConstanteGravitationnelle.setValue(int(self.__controller.get_gravitation()/self.gravity_factor))


        self.doubleSpinBoxCorp1.setRange(0, 10)
        self.doubleSpinBoxCorp2.setRange(0, 10)
        self.doubleSpinBoxCorp3.setRange(0, 10)

        self.doubleSpinBoxCorp1.setValue(self.__controller.get_mass1())
        self.doubleSpinBoxCorp2.setValue(self.__controller.get_mass2())
        self.doubleSpinBoxCorp3.setValue(self.__controller.get_mass3())

        self.horizontalSliderCorp1.setRange(0, 10)
        self.horizontalSliderCorp1.setSingleStep(1)
        self.horizontalSliderCorp1.setValue(self.__controller.get_mass1())

        self.horizontalSliderCorp2.setRange(0, 10)
        self.horizontalSliderCorp2.setSingleStep(1)
        self.horizontalSliderCorp2.setValue(self.__controller.get_mass2())

        self.horizontalSliderCorp3.setRange(0, 10)
        self.horizontalSliderCorp3.setSingleStep(1)
        self.horizontalSliderCorp3.setValue(self.__controller.get_mass3())