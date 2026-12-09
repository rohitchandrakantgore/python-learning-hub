import copy

class Prototype:
    """Registry of objects that can be copied to create new instances."""

    def __init__(self):
        self._objects = {}

    def register_object(self,name,obj):
        """Register an object under a key for later cloning."""
        self._objects[name]=obj

    def unregister_object(self,name):
        """Remove a previously registered object."""
        del self._objects[name]

    def clone(self,name,**attr):
        """Deep-copy a registered object and apply optional attribute changes."""
        obj = copy.deepcopy(self._objects[name])
        obj.__dict__.update(attr)
        return obj


class Car:
    """Example prototype product with mutable attributes."""

    def __init__(self):
        self.name = "Tesla"
        self.color = "White"
        self.options = "EX"

    def __str__(self):
        return "{}| {} | {}".format(self.name, self.color, self.options)


c = Car()
prototype = Prototype()

# The registered object is a template; clone returns an independent deep copy.
prototype.register_object("Tesla",c)

c1 = prototype.clone('Tesla')

print(c1)