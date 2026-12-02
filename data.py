import random

rewards = ["karta", "väg", "nyckel", "500kr",]
backpack =  []
reward = random.choice(rewards)
backpack.append(reward)
print("Du hittade:", reward)
print("din ryggsäck innehåller:",backpack)
