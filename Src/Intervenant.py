from Constants import SPECIALITE, COMPETENCE, JOUR_DE_LA_SEMAINE, QUOTA_DE_TRAVAIL
import Mission
from Contraintes import *

"""
Cette classe représente un intervenant.
Un intervenant est représenté par:
- un identifiant
- une specialité
- une compétence
- un quota de travail
- les missions assignées à l'intervenant et qui sont triées par jour de la semaine
- des distances par rapport aux autres missions et au centre SESSAD
"""
class Intervenant:
    def __init__(self, id: int, specialite: SPECIALITE, competence: COMPETENCE, quotaTravail : QUOTA_DE_TRAVAIL):
        self.id = id
        self.specialite = specialite
        self.competence = competence
        self.quotaTravail = quotaTravail
        self.missions = {
            JOUR_DE_LA_SEMAINE.Lundi: [],
            JOUR_DE_LA_SEMAINE.Mardi: [],
            JOUR_DE_LA_SEMAINE.Mercredi: [],
            JOUR_DE_LA_SEMAINE.Jeudi: [],
            JOUR_DE_LA_SEMAINE.Vendredi: []
        } 
    
    # ajoute une mission au planning de l'intervenant
    def setMission(self, mission: Mission):
        self.missions[mission.jourDeLaSemaine].append(mission)  
        self.missions[mission.jourDeLaSemaine].sort(key=sortMissionsParHoraire) 
    
    # Enleve une mission à l'intervenant
    def removeMission(self, mission: Mission):
        self.missions[mission.jourDeLaSemaine].remove(mission)
         
    # Affiche les données de l'intervenant
    def printIntervenant(self):
        print("Intervenant "+str(self.id))
        print(self.specialite)
        print(self.competence)
        print(self.quotaTravail)
        print("\n")
        for missionsDuJour in self.missions:
            for mission in self.missions[missionsDuJour]:
                mission.printMission()


# Cette fonction permet de trier le tableau des missions d'un jour par horaire de début
def sortMissionsParHoraire(mission):
    return mission.heureDebut + mission.minuteDebut / 60
  