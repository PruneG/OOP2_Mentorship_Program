class Animal:
    def __init__(self, milieu, statut, type_peau,type):
        self.milieu = milieu          # terrestre, marin, ou volatile
        self.statut = statut          # sauvage ou domestiqué
        self.type_peau = type_peau    # poils, plumes ou écailles
        self.type = type              # nom de l'animaml

    def parler(self):
        print("Salut je suis ", self.type)

    def bouger(self):
        print("L'animal se déplace dans son environnement.")

    def faire_des_blagues(self):
        print("Pourquoi les poissons détestent l'ordinateur ? Parce qu'ils ont peur du net !")

    def avoir_des_relations_sociales(self):
        print("L'animal interagit avec d'autres animaux.")

    def chanter(self):
        print("🎵 L'animal chante à sa manière 🎵")

    def avoir_des_emotions(self, emotion):
        emotions_possibles = ["triste", "heureux", "en colère", "déçu", "dégouté", "enthousiaste"]

        if emotion in emotions_possibles:
            print(f"L'animal se sent maintenant {emotion}.")
        else:
            print("Cette émotion n'est pas reconnue.")