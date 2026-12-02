import random
def get_player():
 players = ["player 1", "player 2", "player 3", "player 3", "player 4", "player 5",]
 random.shuffle(players)
 return players
 

PlayOrder = ["player 1", "player 2", "player 3", "player 3", "player 4", "player 5",]
random.shuffle(PlayOrder)
print("detta är vem som börjar:", PlayOrder)