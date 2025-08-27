import math
import random
from play_game import PlayGame
from Entity.player import Player
from Entity.dice import Dice
from Entity.board import Board
from Constant.game_constant import Constants
from Entity.game_entity import GameEntity

def populate_board(game_board, game_entity):
    size = game_board._board_size
    root = math.isqrt(board_size)//2
    print(f"Root: {root}")
    for entity in game_entity:
        job_done = False
        if entity.get_type() == "good":
            while job_done != True:
                start = random.randint(1, size - 1 - root)
                end = random.randint(start + root, size - 1)
                print(f"Type: {entity.get_type()} Start: {start}. End: {end}")
                if len(game_board._cells[start]._entities) == 0:
                    entity._start = start
                    entity._end = end
                    game_board._cells[start]._entities.append(entity)
                    job_done = True
        else:
            while job_done != True:
                start = random.randint(root, size - 1)
                end = random.randint(1, start - root)
                print(f"Type: {entity.get_type()} Start: {start}. End: {end}")
                if len(game_board._cells[start]._entities) == 0:
                    entity._start = start
                    entity._end = end
                    game_board._cells[start]._entities.append(entity)
                    job_done = True
    return game_board


if __name__ == "__main__":
    print("Welcome to SGN Snaked and Ladders version!!!")
    # Takes board size input
    board_size = 100
    # Get Dice size
    no_of_dice = 1
    dice = Dice(no_of_dice)
    #  No. of player
    no_of_players = 3
    # Names of players and create players object
    # for i in range(0,no_of_players):
    #     players.append(Player("Dupsy", "$"))
    players = [Player("Prakhar", "@" ), Player("Vinod", "#"), Player("Ankit", "$")]
    game_board = Board(board_size)
    # Entities creation
    entity_types = Constants().get_entity_types()
    # No. of entities to create for each type    
    root = math.isqrt(board_size)//2
    game_entity = []
    for name, type in entity_types.items():
        # for each enity type populate root(board_size) entity
        for i in range(0, root):
            game_entity.append(GameEntity(name, type))
    # Populate entities on board -> class/method -> depending on entity_type(good/bad), populate
    game_board = populate_board(game_board, game_entity)
    for idx, item in enumerate(game_board._cells):
        if len(item._entities) !=0 :
            print(f"Cell -> {idx + 1}")
            for entity in item._entities:
                print(f"{entity._name}: Start-> {entity._start} End-> {entity._end}")


    player_board_mapping = {}
    for player in players:
        player_board_mapping[player.get_player_name()] = {
            "instance" : player,
            "position" : 1
        }
    
    game = PlayGame(game_board, players, player_board_mapping, dice)
    game.start_game()
        


    