#11. Write a program to generate a card guessing game for the users in an interesting way. The card should have properties such as name and value (e.g., Ace 10). Specifications are as mentioned below:
# I. The program should have a list of card values like 2, 3, 4, …, Jack, Queen, King, Ace.
# II. The program should have a list of card suits like Heart, Diamond, Club, Spades.
# III. The program should randomly pick up a number and a suit and keep as an answer in a separate list.
# IV. The program should ask the player to guess the card value and the suit.
# V. The program should check the player guessed value with the computer answer value. If both the parts don’t match, the program should show a broken heart and game over to the player. If any one part of the answer matches, the program should show a smiley face to the player. If both guesses of the player match with the program answer, the program should show a heart and a smiley face to the user.

import random

card_values = [
    "2", "3", "4", "5", "6", "7",
    "8", "9", "10",
    "Jack", "Queen", "King", "Ace"
]

card_suits = [
    "Heart",
    "Diamond",
    "Club",
    "Spades"
]

# Random card selection
answer_value = random.choice(card_values)
answer_suit = random.choice(card_suits)

print("===== CARD GUESSING GAME =====")

guess_value = input("Enter card value: ")
guess_suit = input("Enter card suit: ")

print("\nActual Card:", answer_value, "of", answer_suit)

# Checking result
if guess_value == answer_value and guess_suit == answer_suit:

    print("❤️ 😊 PERFECT MATCH! YOU WON!")

elif guess_value == answer_value or guess_suit == answer_suit:

    print("😊 PARTIAL MATCH!")

else:

    print("💔 GAME OVER!")