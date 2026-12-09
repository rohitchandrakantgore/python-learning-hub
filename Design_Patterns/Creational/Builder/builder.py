from abc import ABC, abstractmethod


class Director:
    """Coordinates the construction steps without building parts itself."""

    def __init__(self, builder):
        self._builder = builder

    def construct_car(self):
        self._builder.create_new_car()
        self._builder.add_model()
        self._builder.add_tyres()
        self._builder.add_engine()

    def get_car(self):
        return self._builder.car


class Builder(ABC):
    """Declares construction steps shared by concrete builders."""

    def __init__(self):
        self.car = None

    def create_new_car(self):
        self.car = Car()

    @abstractmethod
    def add_model(self):
        """Add the model-specific part."""

    @abstractmethod
    def add_tyres(self):
        """Add the tyre configuration."""

    @abstractmethod
    def add_engine(self):
        """Add the engine configuration."""


class SkyLarkBuilder(Builder):
    """Builds a car with the SkyLark configuration."""

    def add_model(self):
        self.car.model = "Skylark"

    def add_tyres(self):
        self.car.tyres = "Regular Tyres"

    def add_engine(self):
        self.car.engine = "Turbo"


class Car:
    """The product assembled by the builder."""

    def __init__(self):
        self.model = None
        self.tyres = None
        self.engine = None

    def __str__(self):
        return "{} | {} | {}".format(self.model, self.tyres, self.engine)


# The director applies the same sequence of steps through the builder contract.
builder = SkyLarkBuilder()
director = Director(builder)
director.construct_car()
car = director.get_car()
print(car)