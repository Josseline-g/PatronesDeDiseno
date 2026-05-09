from abc import ABC, abstractmethod

class Builder(ABC):
    @abstractmethod
    def agregar_motor(self):
        pass

    @abstractmethod
    def agregar_llantas(self):
        pass

class AutoBuilder(Builder):
    def agregar_motor(self):
        print("Motor agregado")

    def agregar_llantas(self):
        print("Llantas agregadas")