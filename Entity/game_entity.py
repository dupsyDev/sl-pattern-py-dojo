
class GameEntity():
    def __init__(self, name, type):
        self._name = name
        self._start = None
        self._end = None
        self._type = type

    def get_name(self):
        return self._name

    def get_type(self):
        return self._type