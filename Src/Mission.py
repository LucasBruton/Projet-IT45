from Intervenant import Intervenant
from Constants import COMPETENCE, SPECIALITE, JOUR_DE_LA_SEMAINE
"""
Cette classe représente une mission.
Une mission est caractérisé par:
- un identifiant
- un jour de la semaine
- une heure de début
- une heure de fin
- des coordonnées en x et en y
- une compétence
- une spécialité
- un intervenant
"""
class Mission:
    def __init__(self, id: int, jourDeLaSemaine: JOUR_DE_LA_SEMAINE, heureDebut: int, minuteDebut: int, heureFin: int, minuteFin: int, specialite: SPECIALITE, competence: COMPETENCE, distances):
        self.id = id
        self.jourDeLaSemaine = jourDeLaSemaine
        self.heureDebut = heureDebut
        self.minuteDebut = minuteDebut
        self.minuteFin = minuteFin
        self.heureFin = heureFin
        self.intervenant = None  
        self.distances = distances
        self.specialite = specialite
        self.competence = competence   
    
    # Affiche les données de la mission
    def printMission(self):
        print("Mission "+str(self.id))
        print(self.jourDeLaSemaine)
        print("Horaires " + str(self.heureDebut) + ":" + str(self.minuteDebut) +" - " + str(self.heureFin) + ":" + str(self.minuteFin))
        print(self.specialite)
        print(self.competence, "\n")
    
  