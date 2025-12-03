#imports
from arts import blackjack_logo as logo
import random

#data
playing_cards_values = {
    '2': [2],
    '3': [3],
    '4': [4],
    '5': [5],
    '6': [6],
    '7': [7],
    '8': [8],
    '9': [9],
    '10': [10],
    'J': [10],
    'Q': [10],
    'K': [10],
    'A': [11, 1]
    }
suits = ['Hearts', 'Diamonds', 'Clubs', 'Spades']
player_cards = []
player_score = 0
dealer_cards = []
dealer_score = 0
play_again = True
another_card = True

#functions

if __name__ == "__main__":
    while play_again:

        #print logo
        print(logo)

        #create deck
        deck = [(rank,suits) for suits in suits for rank in playing_cards_values]

        #selecting dealer and player cards
        player_cards = random.sample(deck, k=2)
        player_score = sum([playing_cards_values[card[0]][0] for card in player_cards])
        for card in player_cards:
                deck.remove(card)
        dealer_cards = random.sample(deck, k=2)
        dealer_score = sum([playing_cards_values[card[0]][0] for card in dealer_cards])
        for card in dealer_cards:
                deck.remove(card)

        print(f"Your cards: {player_cards}, current score: {player_score}")
        print(f"Computer's first card: {dealer_cards[0]}")

        #player's pick another card
        while player_score <= 21 and another_card:
            another_card = True if input("Type 'y' to get another card, type 'n' to pass: ") == 'y' else False
            if another_card:
                player_cards.append(random.choice(deck))
                player_score = sum([playing_cards_values[card[0]][0] for card in player_cards])
                deck.remove(player_cards[-1])
                print(f"Your cards: {player_cards}, current score: {player_score}")
                print(f"Computer's first card: {dealer_cards[0]}")
        
        print(f"Your final hand: {player_cards}, final score: {player_score}")
        print(f"Computer's final hand: {dealer_cards}, final score: {dealer_score}")
        
        if player_score > 21:
            print("You went over. You lose 😭")
        
        while dealer_score < 21 or dealer_score < player_score:
            dealer_cards.append(random.choice(deck))
            dealer_score = sum([playing_cards_values[card[0]][0] for card in dealer_cards])
            deck.remove(dealer_cards[-1])
        print
                    
        play_again = True if input("Do you want to play a game of Blackjack? Type 'y' or 'n': ") == 'y' else False