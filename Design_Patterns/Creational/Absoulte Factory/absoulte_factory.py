
from abc import ABC, abstractmethod


class Dog:

    def speak(self):
        return "Woof!"

    def __str__(self):
        return "Dog"

class PetFactory(ABC):
    """Contract for factories that create related pet products."""

    @abstractmethod
    def get_pet(self):
        """Create a pet product."""

    @abstractmethod
    def get_food(self):
        """Create food that belongs with the pet product."""


class DogFactory(PetFactory):
    """Concrete factory for the dog-and-dog-food product family."""

    def get_pet(self):
        """Return a dog."""
        return Dog()

    def get_food(self):
        """Return food for a dog."""
        return "Dog Food!"


class PetStore:
    """Uses a factory without depending on its concrete product classes."""

    def __init__(self, pet_factory):
        self._pet_factory = pet_factory

    def show_pet(self):
        """Display the pet and the related food created by the factory."""
        pet = self._pet_factory.get_pet()
        pet_food = self._pet_factory.get_food()
        print("our pet is {}!".format(pet))
        print("Our pet says hello by {}".format(pet.speak()))
        print("its food is {}".format(pet_food))


# The client selects a concrete factory; the store uses only its interface.
factory = DogFactory()
shop = PetStore(factory)
shop.show_pet()