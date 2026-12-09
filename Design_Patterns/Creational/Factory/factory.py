
class Pet:
    """Product base class shared by the concrete pet products."""

    def __init__(self, name):
        self._name = name
        self._sound = "Silence"

    def __eq__(self, value):
        """Treat pets with the same sound as equal, regardless of their name."""
        if isinstance(value, Pet):
            return (self._sound) == (value._sound)
        return NotImplemented

    def __str__(self):
        return "{}|{}".format(self._name, self._sound)

    def speak(self):
        return self._sound

class Dog(Pet):
    """Concrete pet product that barks."""

    def __init__(self, name):
        Pet.__init__(self,name)
        self._sound = "Woof!"


class Cat(Pet):
    """Concrete pet product that meows."""

    def __init__(self, name):
        Pet.__init__(self,name)
        self._sound = "Meow!"


class Pig(Pet):
    """Concrete pet product that oinks."""

    def __init__(self, name):
        Pet.__init__(self,name)
        self._sound = "Oink!"


def get_pet(pet="dog"):
    """Simple factory: choose and create a pet based on a key.

    Unlike the GoF Factory Method pattern, this function is not overridden by
    subclasses; it centralizes the creation decision in one place.
    """
    creators = {
        "dog": lambda: Dog("Hope"),
        "cat": lambda: Cat("Peace"),
        "pig": lambda: Pig("Love"),
    }
    try:
        create_pet = creators[pet]
    except KeyError:
        raise ValueError("Unknown pet type: {!r}".format(pet)) from None
    return create_pet()


# Each call creates only the requested product.
d = get_pet("dog")
print(d.speak())

c = get_pet("cat")
print(c.speak())

p = get_pet("pig")
print(p)