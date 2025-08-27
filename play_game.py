from Entity.dice import Dice
from turn import Turn
from Entity.player import Player


class PlayGame():
    def __init__(self, board, players, player_mapping, dice:Dice):
        self._board = board
        self._players = players
        self._player_board_mapping = player_mapping
        self._dice = dice

    def start_game(self):
        player_names = [player.get_player_name() for player in self._players]
        turn = Turn(player_names) 
        while True:
            current_player = turn.get_turn()
            input(f"{current_player} your turn. Press enter to roll dice!")
            roll_no = self._dice.roll()
            print(f"{current_player} rolled {roll_no}")
            new_position = self._player_board_mapping[current_player]["position"] + roll_no
            if new_position > 100:
                print(f"Please wait for your next turn!")
            elif new_position == 100:
                print(f"Hurray! {current_player} won the game.")
                break
            else:
                if len(self._board._cells[new_position]._entities) != 0:
                    new_position = self._board._cells[new_position]._entities[0]._end
                temp = self._player_board_mapping[current_player]["position"]
                print(f"{current_player} moved from: {temp} -> {new_position}")
                self._player_board_mapping[current_player]["position"] = new_position
                
            




