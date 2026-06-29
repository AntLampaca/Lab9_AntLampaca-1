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
        """
        Initializes the coin witha random side up.
        """
        if random.randint(0,1) == 0:
            self.__sideup = 'Heads'
        else:
            self.__sideup = 'Tails'

    def toss(self):
        """
        Tosses coin and randomly sets the side (Heads or Tails)
        """
        if random.randint(0,1) == 0:
            self.__sideup = 'Heads'
        else:
            self.__sideup = 'Tails'

    def get_sideup(self):
        """
        Returns the side that is facing up for the coins
        """
        return self.__sideup