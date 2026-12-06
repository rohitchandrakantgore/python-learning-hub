
class Pet:
    def __init__(self, name):
        self._name = name
        self._sound = "Silence"

    def __eq__(self, value):
        if isinstance(value, Pet):
            return (self._sound) == (value._sound)
        return NotImplemented

    def __str__(self):
        return "{}|{}".format(self._name, self._sound)

    def speak(self):
        return self._sound

class Dog(Pet):
    def __init__(self,name):
        Pet.__init__(self,name)
        self._sound = "Woof!"

class Cat(Pet):
    def __init__(self,name):
        Pet.__init__(self,name)
        self._sound = "Meow!"

class Pig(Pet):
    def __init__(self,name):
        Pet.__init__(self,name)
        self._sound = "Oink!"


def get_pet(pet="dog"):
    """ Factory Method """
    pets = dict(dog=Dog("Hope"), cat=Cat("Peace"), pig=Pig("Love"))
    return pets[pet]

d = get_pet("dog")
print(d.speak())

c = get_pet("cat")
print(c.speak())

p = get_pet("pig")
print(p)