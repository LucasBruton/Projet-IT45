from CentreSESSAD import CentreSESSAD
from Constants import QUOTA_DE_TRAVAIL, VITESSE_PAR_HEURE
import math

# Cette class permet d'assigner une fitness et une probabilité à un centre SESSAD
class FitnessCentreSESSAD:
    def __init__(self, centreSESSAD: CentreSESSAD):
        self.centreSESSAD = centreSESSAD
        self.fitness = 0
        self.proba = 0
    
    def calculEcartType(self, liste):
        moyenne = 0
        for i in range(len(liste)):
            moyenne += liste[i]
        moyenne /= len(liste)
        ecartType = 0
        for i in range(len(liste)):
            ecartType += (liste[i] - moyenne) * (liste[i] - moyenne)
        ecartType = math.sqrt(ecartType/len(liste))
        return ecartType
    
    # Calcul le fitness du centreSESSAD en fonction de la 1e fonction objective
    def calculFitnessObjectif1(self):
        zeta = 100 / (10 * len(self.centreSESSAD.intervenants))
        
        gamma = 0
        for i in range(len(self.centreSESSAD.intervenants)):
            if(self.centreSESSAD.intervenants[i].quotaTravail == QUOTA_DE_TRAVAIL.TempsPlein):
                gamma += 35
            elif(self.centreSESSAD.intervenants[i].quotaTravail == QUOTA_DE_TRAVAIL.TempsPartiel):
                gamma += 24
        gamma /= len(self.centreSESSAD.intervenants)
        gamma = 100 / gamma
        
        kappa = 0
        for mission in self.centreSESSAD.missions:
            kappa += mission.distances[0] + self.centreSESSAD.distances[mission.id + 1]
        kappa /= len(self.centreSESSAD.intervenants)
        kappa = 100 / kappa
        
        wastedHours = []
        for i in range(len(self.centreSESSAD.intervenants)):
            for missionsDuJour in self.centreSESSAD.intervenants[i].missions:
                heuresTravailleParJour = 0
                for mission in self.centreSESSAD.intervenants[i].missions[missionsDuJour]:
                    heuresTravailleParJour += (mission.heureFin + mission.minuteFin/60) - (mission.heureDebut + mission.minuteDebut/60)
                    heuresTravailleParJour += mission.distances[mission.id - 1] / VITESSE_PAR_HEURE
                heuresTravailleParJour += mission.distances[0] / VITESSE_PAR_HEURE
                if(self.centreSESSAD.intervenants[i].quotaTravail == QUOTA_DE_TRAVAIL.TempsPlein): 
                    if(heuresTravailleParJour < 8):
                        wastedHours.append(8 - heuresTravailleParJour)
                elif(self.centreSESSAD.intervenants[i].quotaTravail == QUOTA_DE_TRAVAIL.TempsPartiel):
                    if(heuresTravailleParJour < 6):
                        wastedHours.append(6 - heuresTravailleParJour)
        
        ecartTypeWastedHours = 0
        if(len(wastedHours) > 0):
            ecartTypeWastedHours = self.calculEcartType(wastedHours)
        
        
        
        heuresSup = []
        for i in range(len(self.centreSESSAD.intervenants)):
            for missionsDuJour in self.centreSESSAD.intervenants[i].missions:
                heuresTravailleParJour = 0
                for mission in self.centreSESSAD.intervenants[i].missions[missionsDuJour]:
                    heuresTravailleParJour += (mission.heureFin + mission.minuteFin/60) - (mission.heureDebut + mission.minuteDebut/60)
                    heuresTravailleParJour += mission.distances[mission.id - 1] / VITESSE_PAR_HEURE
                heuresTravailleParJour += mission.distances[0] / VITESSE_PAR_HEURE
                if(self.centreSESSAD.intervenants[i].quotaTravail == QUOTA_DE_TRAVAIL.TempsPlein): 
                    if(heuresTravailleParJour > 8):
                        heuresSup.append(heuresTravailleParJour - 8)
                elif(self.centreSESSAD.intervenants[i].quotaTravail == QUOTA_DE_TRAVAIL.TempsPartiel):
                    if(heuresTravailleParJour > 6):
                        heuresSup.append(heuresTravailleParJour - 6)
                        
        ecartTypeHeuresSup = 0
        if(len(heuresSup) > 0):
            ecartTypeHeuresSup = self.calculEcartType(heuresSup)
        
        distancesIntervenants = []
        for i in range(len(self.centreSESSAD.intervenants)):
            for missionsDuJour in self.centreSESSAD.intervenants[i].missions:
                distanceJour = 0
                for mission in self.centreSESSAD.intervenants[i].missions[missionsDuJour]:
                    distanceJour += mission.distances[mission.id - 1]
                distanceJour += mission.distances[0]
                distancesIntervenants.append(distanceJour)
                
        ecartTypeDistancesIntervenants = 0
        if(len(distancesIntervenants) > 0):
            ecartTypeDistancesIntervenants = self.calculEcartType(distancesIntervenants)
        
        self.fitness = (zeta * ecartTypeWastedHours + gamma * ecartTypeHeuresSup + kappa * ecartTypeDistancesIntervenants) / 3
        
    
    # Calcul le fitness du centreSESSAD en fonction de la 2e fonction objective
    def calculFitnessObjectif2(self, nbMissions):
        self.fitness = 0
        for mission in self.centreSESSAD.missions:
            if(mission.specialite != mission.intervenant.specialite):
                self.fitness += 1
        self.fitness *= (100/nbMissions)
    
    # Calcul la probabilité qu'un individu soit sélectionné en fonction de son fitness
    def calculProba(self, sommeUnSurFi):
        self.proba = (1/self.fitness)/sommeUnSurFi

