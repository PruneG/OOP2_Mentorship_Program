from Animals_Class import Animal
from Food_Class import Food

# Création des objets
chat = Animal("terrestre", "domestiqué", "poils","chat")
serpent = Animal("terrestre", "sauvage", "écailles","serpent")

poire = Food("froid", "dessert", "fruit", "arbre")
pizza = Food("chaud", "plat", "féculent", "plante")

# Le chat parle
chat.parler()