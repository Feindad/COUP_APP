### Coup Game ###
import random

cards=("Ambassador","Assassin","Captain","Contessa","Duke")
deck=[]
hand=[]
players=0

for x in range(0,3):
    for card in cards:
        deck.append(card)

        
random.shuffle(deck)

players = input("Number of Players  ")



    
    
class Player:

    def __init__(self, name, coins, hand):
        self.__name = name
        self.__coins = coins
        self.__hand = hand
        self.__score = 0

    # TODO define getter and setter methods
    
    def get_name(self):
        return self.__name

    def set_name(self, name):
        self.__name = name


