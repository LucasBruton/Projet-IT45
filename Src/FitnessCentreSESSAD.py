from CentreSESSAD import CentreSESSAD
from Constants import QUOTA_DE_TRAVAIL, VITESSE_PAR_HEURE
import math

# Cette class permet d'assigner une fitness et une probabilité à un centre SESSAD
class FitnessCentreSESSAD:
    def __init__(self, centreSESSAD: CentreSESSAD):
        self.centreSESSAD = centreSESSAD
        self.fitness = 0
        self.proba = 0
    
    # Calcul l'écart type d'une liste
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
        
        # Calcul gamma
        gamma = 0
        for i in range(len(self.centreSESSAD.intervenants)):
            if(self.centreSESSAD.intervenants[i].quotaTravail == QUOTA_DE_TRAVAIL.TempsPlein):
                gamma += 35
            elif(self.centreSESSAD.intervenants[i].quotaTravail == QUOTA_DE_TRAVAIL.TempsPartiel):
                gamma += 24
        gamma /= len(self.centreSESSAD.intervenants)
        gamma = 100 / gamma
        
        # Calcul kappa
        kappa = 0
        for mission in self.centreSESSAD.missions:
            kappa += mission.distances[0] + self.centreSESSAD.distances[mission.id + 1]
        kappa /= len(self.centreSESSAD.intervenants)
        kappa = 100 / kappa
        
        # Calcul des heures non travaillées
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
                    else:
                        wastedHours.append(0)
                elif(self.centreSESSAD.intervenants[i].quotaTravail == QUOTA_DE_TRAVAIL.TempsPartiel):
                    if(heuresTravailleParJour < 6):
                        wastedHours.append(6 - heuresTravailleParJour)
                    else:
                        wastedHours.append(0)
        # Ecart types des heures non travaillées
        ecartTypeWastedHours = self.calculEcartType(wastedHours)
        
        # Calcul des heures sup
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
                    else:
                        heuresSup.append(0)
                elif(self.centreSESSAD.intervenants[i].quotaTravail == QUOTA_DE_TRAVAIL.TempsPartiel):
                    if(heuresTravailleParJour > 6):
                        heuresSup.append(heuresTravailleParJour - 6)
                    else:
                        heuresSup.append(0)
        # Ecart type des heures sup            
        ecartTypeHeuresSup = self.calculEcartType(heuresSup)
        
        # Calcul des distances parcourus par les intervants  
        distancesIntervenants = []
        for i in range(len(self.centreSESSAD.intervenants)):
            distanceIntervenant = 0
            for missionsDuJour in self.centreSESSAD.intervenants[i].missions:
                distanceJour = 0
                for mission in self.centreSESSAD.intervenants[i].missions[missionsDuJour]:
                    distanceJour += mission.distances[mission.id - 1]
                distanceJour += mission.distances[0]
                distanceIntervenant += distanceJour
            distancesIntervenants.append(distanceIntervenant)
        # Ecart type des distances parcourus par les intervants         
        ecartTypeDistancesIntervenants = self.calculEcartType(distancesIntervenants)
        
        # Calcul Fitness
        self.fitness = (zeta * ecartTypeWastedHours + gamma * ecartTypeHeuresSup + kappa * ecartTypeDistancesIntervenants) / 3
        
    
    # Calcul le fitness du centreSESSAD en fonction de la 2e fonction objective
    def calculFitnessObjectif2(self, nbMissions):
        self.fitness = 0
        for mission in self.centreSESSAD.missions:
            if(mission.specialite != mission.intervenant.specialite):
                self.fitness += 1
        self.fitness *= (100/nbMissions)
    
    # Calcul le fitness du centreSESSAD en fonction de la 3e fonction objective
    def calculFitnessObjectif3(self): 
        beta = 100/45
         
        kappa = 0
        for mission in self.centreSESSAD.missions:
            kappa += mission.distances[0] + self.centreSESSAD.distances[mission.id + 1]
        kappa /= len(self.centreSESSAD.intervenants)
        kappa = 100 / kappa
        
        sumWoh = 0
        for i in range(len(self.centreSESSAD.intervenants)):
            for missionsDuJour in self.centreSESSAD.intervenants[i].missions:
                heuresTravailleParJour = 0
                for mission in self.centreSESSAD.intervenants[i].missions[missionsDuJour]:
                    heuresTravailleParJour += (mission.heureFin + mission.minuteFin/60) - (mission.heureDebut + mission.minuteDebut/60)
                    heuresTravailleParJour += mission.distances[mission.id - 1] / VITESSE_PAR_HEURE
                heuresTravailleParJour += mission.distances[0] / VITESSE_PAR_HEURE
                if(self.centreSESSAD.intervenants[i].quotaTravail == QUOTA_DE_TRAVAIL.TempsPlein): 
                        sumWoh += abs(8 - heuresTravailleParJour)
                        
                elif(self.centreSESSAD.intervenants[i].quotaTravail == QUOTA_DE_TRAVAIL.TempsPartiel):
                    sumWoh += abs(8 - heuresTravailleParJour)
        
        distanceMoyenne = 0
        distanceMax = 0
        for i in range(len(self.centreSESSAD.intervenants)):
            for missionsDuJour in self.centreSESSAD.intervenants[i].missions:
                distanceJour = 0
                for mission in self.centreSESSAD.intervenants[i].missions[missionsDuJour]:
                    distanceJour += mission.distances[mission.id - 1]
                distanceJour += mission.distances[0]
                if(distanceMax < distanceJour):
                    distancsMax = distanceJour
                distanceMoyenne += distanceJour
        distanceMoyenne /= len(self.centreSESSAD.intervenants)
        
        
        self.fitness = (beta * sumWoh + kappa * distanceMoyenne + kappa * distanceMax) / 3

        
    # Calcul la probabilité qu'un individu soit sélectionné en fonction de son fitness
    def calculProba(self, sommeUnSurFi):
        self.proba = (1/self.fitness)/sommeUnSurFi

