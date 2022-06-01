from CentreSESSAD import CentreSESSAD
from FitnessCentreSESSAD import FitnessCentreSESSAD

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
        self.fonctionObjectif = 1
        
    def lancerAlgo(self):
        self.creationIndividus()
        self.evaluationPopulation()
        self.calculProbaIndividus()
        self.croisementParents()
        
    
    def creationIndividus(self):
        for i in range(self.taillePopulation):
            fitnessCentreSESSAD = FitnessCentreSESSAD(CentreSESSAD(self.nbrMissions, self.nbrIntervenant))
            while(not fitnessCentreSESSAD.centreSESSAD.attributionMissions()):
                fitnessCentreSESSAD = FitnessCentreSESSAD(CentreSESSAD(self.nbrMissions, self.nbrIntervenant))
            self.individus.append(fitnessCentreSESSAD)
    
    def evaluationPopulation(self):
        if(self.fonctionObjectif == 1):
            pass
        elif(self.functionObjectif == 2):
            pass
        elif(self.functionObjectif == 3):
            pass
        self.fonctionObjectif2()
        self.individus.sort(key=sortFitnessCentreSESSAD, reverse=True)
        for i in range(len(self.individus)):
            print(self.individus[i].fitness)
    
    def fonctionObjectif1(self):
        pass
    
    def fonctionObjectif2(self):
        for i in range(self.taillePopulation):
           self.individus[i].calculFitnessObjectif2(self.nbrMissions)
            
            
    def fonctionObjectif3(self):
        pass
    
    def calculProbaIndividus(self):
        nombreDeCroisement = self.taillePopulation if(self.taillePopulation %2 == 0) else (self.taillePopulation - 1)
        sommeUnsurFitness = 0
        for i in range(self.taillePopulation):
            sommeUnsurFitness += 1/self.individus[i].fitness
        
        for i in range(self.taillePopulation):
           self.individus[i].calculProba(sommeUnsurFitness)
        
    def croisementParents():
        pass
        
        
        
def sortFitnessCentreSESSAD(fitnessCentreSESSAD: FitnessCentreSESSAD):
    return fitnessCentreSESSAD.fitness     