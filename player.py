"""
Program Name: player.py
Author: Antoni Labsz
Purpose: file defines the Player dlass used in the Match Coins game
Each player has a name, a set of coins, and a Coin object that can be tossed
Starter Code: None
Date: June 28, 2026
"""

from coin import Coin

class Player:
    def __init__(self, name):
        self.__name = name
        self.__wallet = 20
        self.__coin = Coin()