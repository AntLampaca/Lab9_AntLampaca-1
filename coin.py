"""
Program Name: coin.py
Author: Antoni Labsz
Purpose: file defines the Coin class used in the coin game
this class represents a single coin that can be tossed and will land on either heads or tails
Starter Code: None
Date: June 28, 2026
"""

import random

class Coin:
    def __init__(self):
        if random.randint(0,1) == 0:
            self.__sideup = 'Heads'
        else:
            self.__sideup = 'Tails'

    def toss(self)
        if random.randint(0,1) == 0:
            self.__sideup = 'Heads'
        else:
            self.__sideup = 'Tails'

    def get_sideup(self):
        return self.__sideup