

class Player():

    def __init__(self, name, symbol):
        self._name = name
        self._symbol = symbol

    def get_player_name(self):
        return self._name
    
    def get_player_symbol(self):
        return self._symbol