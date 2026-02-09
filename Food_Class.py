class Food:
    def __init__(self, temperature, type_repas, categorie, provenance):
        self.temperature = temperature          # "chaud" ou "froid"
        self.type_repas = type_repas            # entrée, plat, dessert, snack, boisson
        self.categorie = categorie              # féculent, protéines, légumes, etc.
        self.provenance = provenance            # animal, arbre, plante, mer, etc.

    def parler(self):
        print("Je suis un aliment délicieux !")

    def bouger(self):
        print("L'aliment se déplace mystérieusement...")

    def faire_des_blagues(self):
        print("Pourquoi la banane va chez le médecin ? Parce qu'elle n’a pas la pêche !")

    def avoir_des_relations_sociales(self):
        print("L'aliment se mélange avec d'autres aliments dans le plat.")

    def chanter(self):
        print("🎵 Je suis un aliment plein de saveurs 🎵")

    def avoir_des_emotions(self, emotion):
        emotions_possibles = ["triste", "heureux", "en colère", "déçu", "dégouté", "enthousiaste"]

        if emotion in emotions_possibles:
            print(f"L'aliment se sent maintenant {emotion}.")
        else:
            print("Cette émotion n'est pas reconnue.")
