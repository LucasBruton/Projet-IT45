from Intervenant import Intervenant
from Constants import COMPETENCE, SPECIALITE, JOUR_DE_LA_SEMAINE

class Mission:
    def __init__(self, id: int, jourDeLaSemaine: JOUR_DE_LA_SEMAINE, heureDebut: int, heureFin: int, posX: int, posY: int, competence: COMPETENCE, specialite: SPECIALITE):
        self.id = id
        self.jourDeLaSemaine = jourDeLaSemaine
        self.heureDebut = heureDebut
        self.heureFin = heureFin
        self.posX = posX
        self.posY = posY
        self.intervenant = None  
        self.specialite = specialite
        self.competence = competence   
        
    def printMission(self):
        print("Mission "+str(self.id))
        print(self.jourDeLaSemaine)
        print("Horaires " + str(self.heureDebut) + "h - " + str(self.heureFin) + "h")
        print(self.specialite)
        print(self.competence)
        print("Coordonnées " + str(self.posX) + " " + str(self.posY)+"\n")
    
  