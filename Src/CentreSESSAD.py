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
- des missions triées par jour de la semaine
- des distances par rapport aux autres missions
"""
class CentreSESSAD:
    # Constructeur de la classe
    def __init__(self, missions, intervenants, distances):
        self.intervenants = intervenants
        self.missions = missions
        self.distances = distances
        # self.printSolution()
    
    # Attribue à chaque mission un intervenant
    def attributionMissions(self):
        self.missions.sort(key=sortMissionsParHoraire) 
        testAttribution = True   
        for mission in self.missions:
            testAttribution = self.attributionMission(mission)
            if(not testAttribution):
                for mission in self.missions:
                    mission.printMission()
                self.printSolution()
                return False
        self.missions.sort(key=sortMissionsParId)        
        return True
    
    """ 
    Test les contraintes hard sur les intervenants
    Renvoie vrai si toutes les contraintes sont repectées pour chaque intervenant.
    Sinon renvoie faux
    """
    def testContraintesHard(self):
        for intervenant in self.intervenants:
            if(not Contraintes.verifAllContraintesHard(intervenant)):
                return False
        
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
            testReussi = Contraintes.verifAllContraintesHard(intervenant)
            
            if(not testReussi):
                mission.intervenant = None
                intervenant.removeMission(mission)
                
        return testReussi
            
    # print les données du centre SESSAD        
    def printSolution(self):
        for intervenant in self.intervenants:
            intervenant.printIntervenant() 
        

# Cette fonction permet de trier le tableau des missions d'un jour par heure de début
def sortMissionsParHoraire(mission):
    return mission.heureDebut + mission.minuteDebut/60

# Cette fonction permet de trier le tableau des missions d'un jour par heure de début
def sortMissionsParId(mission):
    return mission.id     
