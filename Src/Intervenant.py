from Constants import SPECIALITE, COMPETENCE

class Intervenant:
    def __init__(self, id: int, specialite: SPECIALITE, competence: COMPETENCE):
        self.id = id
        self.specialite = specialite
        self.competence = competence
        self.missionsDuJour = []