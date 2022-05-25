from Mission import Mission
from Constants import *
import random

class CentreSESSAD:
    def __init__(self, nbMissions: int, nbIntervenants: int):
        self.posX = 0
        self.posY = 0
        self.intervenants = []
        self.missions = {
            JOUR_DE_LA_SEMAINE.Lundi: [],
            JOUR_DE_LA_SEMAINE.Mardi: [],
            JOUR_DE_LA_SEMAINE.Mercredi: [],
            JOUR_DE_LA_SEMAINE.Jeudi: [],
            JOUR_DE_LA_SEMAINE.Vendredi: []
        } 
        for i in range(nbMissions):
            mission = self.generateMission(i)
            self.missions[mission.jourDeLaSemaine].append(mission)
            
        for missionsDuJour in self.missions:
            for mission in self.missions[missionsDuJour]:
                mission.printMission()
        
    def generateMission(self, id: int):
        jourDeLaSemaine = JOUR_DE_LA_SEMAINE(random.randint(1, 5))
        horaireDebut = random.randint(6, 17)
        horaireFin = horaireDebut + random.randint(1, 4)
        if(horaireFin > 18):
            horaireFin = 18
        specilaite = SPECIALITE(random.randint(1, 5))
        competence = COMPETENCE(random.randint(1, 2))
        posX = random.randint(-80, 80)
        posY = random.randint(-80, 80)
        
        return Mission(id, jourDeLaSemaine, horaireDebut, horaireFin, posX, posY, specilaite, competence)

        
centre = CentreSESSAD(10, 10)
