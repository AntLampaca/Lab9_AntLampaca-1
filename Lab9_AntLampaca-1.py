"""
Program Name: Lab9_AntLampaca-1.py
Author: Antoni Labsz
Purpose: Program is a simulation of a coin toss game, where each player (two of them) tosses a coin. If both coins land on the same side
Player 1 wins a coin, otherwise Player 2 wins a coin. The game can be stopped at any moment, or when one of the players loses all coins
Starter Code: None
Date: June 28, 2026
"""

from player import Player

def main():
    print("--- Coin Match Game ---")

    player1 = Player("Player 1")
    player2 = Player("Player 2")

    print(player1.get_name(), "has", player1.get_wallet(), "coins.")
    print(player2.get_name(), "has", player2.get_wallet(), "coins.")
    print()

    choice = input("Do you want to toss the coins? (y/n): ")

    while choice.lower() == 'y':
        print("\nTossing...")

        player1.toss_coin()
        player2.toss_coin()

        side1 = player1.get_coin_side()
        side2 = player2.get_coin_side()

        print(player1.get_name(), "tossed", side1)
        print(player2.get_name(), "tossed", side2)

        if side1 == side2:
            player1.win_coin()
            player2.lose_coin()
            print("...It's a Match!", player1.get_name(), "wins a coin.")

        else:
            player2.win_coin()
            player1.lose_coin()
            print("... No Match!", player2.get_name(), "Wins a coin")

        print()
        print(player1.get_name(), "has", player1.get_wallet(), "coins.")
        print(player2.get_name(), "has", player2.get_wallet(), "coins.")
        print()

        if player1.get_wallet() == 0 or player2.get_wallet() == 0:
            print("Game over! A player run out of coins.")
            break

        choice = input("Do you want to toss the coins? (y/n): ")

    print("\n--- Final Score ---")
    print(player1.get_name() + ":", player1.get_wallet())
    print(player2.get_name() + ":", player2.get_wallet())

    if player1.get_wallet() > player2.get_wallet():
        print(player1.get_name(), "wins the game!")
    elif player2.get_wallet() > player1.get_wallet():
        print(player2.get_name(), "wins the game!")
    else:
        print("It's a draw!")
    
main()