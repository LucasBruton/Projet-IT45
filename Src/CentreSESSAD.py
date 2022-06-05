from asyncio import constants
from code import interact
from Mission import Mission
from Intervenant import Intervenant
from Constants import *
import random
import copy
from Contraintes import Contraintes

"""
Cette classe représente le centre SESSAD.
La classe génère les missions et les intervenants d'une solution.
Un centre est caractérisé par:
- une liste d'intervenants
- des missions trier par hour de la semaine
"""
class CentreSESSAD:
    # Constructeur de la classe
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
        
        for i in range(nbIntervenants):
            self.intervenants.append(self.generateIntervenant(i))
            # self.intervenants[i].printIntervenant()
            
        for i in range(nbMissions):
            mission = self.generateMission(i)
            self.missions[mission.jourDeLaSemaine].append(mission)
            # mission.printMission()
                
        
    # Génère une mission    
    def generateMission(self, id: int):
        jourDeLaSemaine = JOUR_DE_LA_SEMAINE(random.randint(1, 5))
        horaireDebut = random.randint(6, 17)
        horaireFin = horaireDebut + random.randint(1, 4)
        if(horaireFin > 18):
            horaireFin = 18
        specialite = SPECIALITE(random.randint(1, 5))
        competence = COMPETENCE(random.randint(1, 2))
        posX = random.randint(-80, 80)
        posY = random.randint(-80, 80)
        
        return Mission(id, jourDeLaSemaine, horaireDebut, horaireFin, posX, posY, specialite, competence)

    # Génère un intervenant
    def generateIntervenant(self, id):
        specialite = SPECIALITE(random.randint(1, 5))
        competence = COMPETENCE(random.randint(1, 2))
        quotaTravail = QUOTA_DE_TRAVAIL(random.randint(1, 2))
        return Intervenant(id, specialite, competence, quotaTravail)
    
    # Attribue à chaque mission un intervenant
    def attributionMissions(self):
        testAttribution = True
        for missionsDuJour in self.missions:
            self.missions[missionsDuJour].sort(key=sortMissions)
            
            for mission in self.missions[missionsDuJour]:
                testAttribution = self.attributionMission(mission)
                if(not testAttribution):
                    return False
                
        for intervenant in self.intervenants:
                intervenant.printIntervenant() 
        return True
    
    """
    Attribut un intervenant à une mission de manière aléatoire
    Tant qu'il reste des intervenants non testé, on essaye d'attribué un intervenant à la mission
    Renvoie vrai si un intervenant a été attribué à la mission.
    Sinon, renvoie faux
    """
    def attributionMission(self, mission):
        listIntervenants = copy.copy(self.intervenants)

        testReussi = False
        while(not testReussi and len(listIntervenants) > 0):
            intervenant = listIntervenants.pop(random.randint(0, len(listIntervenants) - 1)) 
            mission.intervenant = intervenant
            intervenant.setMission(mission)
            testReussi = Contraintes.verifAllContraintes(intervenant)
            
            if(not testReussi):
                mission.intervenant = None
                intervenant.removeMission(mission)
                
        return testReussi
            
            
        
        

# Cette fonction permet de trier le tableau des missions d'un jour par heure de début
def sortMissions(mission):
    return mission.heureDebut
        
