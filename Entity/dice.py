import random

class Dice():
    def __init__(self, no_of_dice):
        self._no_of_dice = no_of_dice
        self._no_dice_face = 6

    def roll(self):
        return random.randint(1, self._no_dice_face * self._no_of_dice)