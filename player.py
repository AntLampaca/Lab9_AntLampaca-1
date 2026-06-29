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
        """
        Initializes the player with a name, wallet, and coin.
        """
        self.__name = name
        self.__wallet = 20
        self.__coin = Coin()
    
    def toss_coin(self):
        """
        uses coin toss from coin.py
        """
        self.__coin.toss()
    
    def get_coin_side(self):
        """
        returns the side up
        """
        return self.__coin.get_sideup()
    
    def win_coin(self):
        """
        Adds coins to wallet if winning condition is met
        """
        self.__wallet += 1
    
    def lose_coin(self):
        """
        Removes coins from wallet if losing condition is met
        """
        self.__wallet -= 1

    def get_wallet(self):
        """
        shows wallet contents
        """
        return self.__wallet
    
    def get_name(self):
        """
        Returns the players name
        """
        return self.__name