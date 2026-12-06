
class Dog:

    def speak(self):
        return "Woof!"

    def __str__(self):
        return "Dog"

class DogFactory:
    """Concrete Factory"""

    def get_pet(self):
        """return dog object"""
        return Dog()

    def get_food(self):
        """returns dog food"""
        return "Dog Food!"

class PetStore:
    """Pet Store houses our abstract Factory"""

    def __init__(self, pet_factory=None):
        """pet_factory is abstract factory"""
        self._pet_factory = pet_factory


    def show_pet(self):
        """Utility Method to display all the details"""
        pet = self._pet_factory.get_pet()
        pet_food = self._pet_factory.get_food()
        print("our pet is {}!".format(pet))
        print("Our pet says hello by {}".format(pet.speak()))
        print("its food is {}".format(pet_food))

# Create a Concrete Factory
factory = DogFactory()

# Create Pet Store housing our abstract factory

shop = PetStore(factory)

# invokde utitlity method to show details

shop.show_pet()