from CentreSESSAD import CentreSESSAD
import FitnessCentreSESSAD

class AlgorithmeGenetique:
    def __init__(self, nbrGeneration: int, nbrMissions: int, nbrIntervenant: int, taillePopulation: int, tauxCroisement: float, coefContraintesSoft: float, tauxMutation: float, penalite: int):
        self.nbrGeneration = nbrGeneration
        self.nbrMissions = nbrMissions
        self.nbrIntervenant = nbrIntervenant
        self.taillePopulation = taillePopulation
        self.tauxCroisement = tauxCroisement
        self.coefContraintesSoft = coefContraintesSoft
        self.tauxMutation = tauxMutation
        self.penalite = penalite
        self.individus = []
        
    def lancerAlgo(self):
        self.creationIndividus()
    
    def creationIndividus(self):
        for i in range(self.taillePopulation):
            centreSESSAD = FitnessCentreSESSAD(CentreSESSAD(self.nbrMissions, self.nbrIntervenant))
            while(not centreSESSAD.attributionMissions()):
                centreSESSAD = CentreSESSAD(self.nbrMissions, self.nbrIntervenant)
            self.individus.append(centreSESSAD)
            