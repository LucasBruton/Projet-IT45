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
"""
class CentreSESSAD:
    # Constructeur de la classe
    def __init__(self, missions, intervenants):
        self.posX = 0
        self.posY = 0
        self.intervenants = intervenants
        self.missions = missions
    
    # Attribue à chaque mission un intervenant
    def attributionMissions(self):
        testAttribution = True   
        for mission in self.missions:
            testAttribution = self.attributionMission(mission)
            if(not testAttribution):
                return False
                
        # for intervenant in self.intervenants:
        #     intervenant.printIntervenant() 
                
        return True
    
    """ 
    Test les contraintes hard sur les intervenants
    Renvoie vrai si toutes les contraintes sont repectées pour chaque intervenant.
    Sinon renvoie faux
    """
    def testContraintesHard(self):
        for intervenant in self.intervenants:
            if(not Contraintes.verifAllContraintes(intervenant)):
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
            testReussi = Contraintes.verifAllContraintes(intervenant)
            
            if(not testReussi):
                mission.intervenant = None
                intervenant.removeMission(mission)
                
        return testReussi
            
            
        
        

# Cette fonction permet de trier le tableau des missions d'un jour par heure de début
def sortMissions(mission):
    return mission.heureDebut
        
