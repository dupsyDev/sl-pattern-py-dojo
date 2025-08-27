


class Turn():
    def __init__(self, players):
        self._queue = players

    def get_turn(self):
        current_player = self._queue.pop(0)
        self._queue.append(current_player)
        return current_player
    