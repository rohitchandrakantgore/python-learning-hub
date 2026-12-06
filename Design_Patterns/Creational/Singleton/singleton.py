class Borg:
    _shared_data = {} # Attribute dict

    def __init__(self):
        self.__dict__= self._shared_data


class Singleton(Borg):
    """Singleton Class"""

    def __init__(self,**kwargs):
        Borg.__init__(self)
        self._shared_data.update(kwargs) # update

    def __str__(self):
        return str(self._shared_data) # return attribute dictionary


# singleton object
x = Singleton(HTTP="Hyper Text Transfer Protocol")
print(x)

# singleton object
y = Singleton(SNMP="Simple Network Managment Protol")
print(y)