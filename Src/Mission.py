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
    def __init__(self, id: int, jourDeLaSemaine: JOUR_DE_LA_SEMAINE, heureDebut: int, minutesDebut: int, heureFin: int, minutesFin: int, distances, specialite: SPECIALITE, competence: COMPETENCE):
        self.id = id
        self.jourDeLaSemaine = jourDeLaSemaine
        self.heureDebut = heureDebut
        self.minutesDebut = minutesDebut
        self.minutesFin = minutesFin
        self.heureFin = heureFin
        self.intervenant = None  
        self.distances = distances
        self.specialite = specialite
        self.competence = competence   
    
    # Affiche les données de la mission
    def printMission(self):
        print("Mission "+str(self.id))
        print(self.jourDeLaSemaine)
        print("Horaires " + str(self.heureDebut) + ":" + str(self.minutesDebut) +" - " + str(self.heureFin) + ":" + str(self.minutesFin))
        print(self.specialite)
        print(self.competence, "\n")
    
  