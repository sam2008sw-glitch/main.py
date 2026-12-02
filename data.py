import random
def get_drinks():
   drinks = ["Fanta","cola","zingo"]
   drinks = random.choices(drinks)
   return drinks 

for i in range (5):
   print("du ska köpa",get_drinks())
