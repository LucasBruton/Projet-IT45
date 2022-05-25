from Constants import SPECIALITE, COMPETENCE, JOUR_DE_LA_SEMAINE, QUOTA_DE_TRAVAIL
import Mission
from Contraintes import *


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
    
    def removeMission(self, mission: Mission):
        print("remove mission")
        print(len(self.missions[mission.jourDeLaSemaine]))
        self.missions[mission.jourDeLaSemaine].remove(mission)
        print(len(self.missions[mission.jourDeLaSemaine]))
         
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

        #Contraintes.verifPauseMidi(mission);


  