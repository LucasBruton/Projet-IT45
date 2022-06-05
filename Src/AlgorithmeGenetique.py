from tokenize import Number
from unicodedata import numeric
from CentreSESSAD import CentreSESSAD
from FitnessCentreSESSAD import FitnessCentreSESSAD
import random

"""
Cette classe est utilisée pour lancer l'algorithme génétique du projet
"""
class AlgorithmeGenetique:
    # Constructeur de la classe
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
        
    # Cette fonction lance l'algorithme
    def lancerAlgo(self):
        self.creationIndividus()
        self.evaluationPopulation(2)
        self.calculProbaIndividus()
        self.croisementParents()
        
    # Cette fonction crée la 1e génération d'indivdus
    def creationIndividus(self):
        for i in range(self.taillePopulation):
            fitnessCentreSESSAD = FitnessCentreSESSAD(CentreSESSAD(self.nbrMissions, self.nbrIntervenant))
            while(not fitnessCentreSESSAD.centreSESSAD.attributionMissions()):
                fitnessCentreSESSAD = FitnessCentreSESSAD(CentreSESSAD(self.nbrMissions, self.nbrIntervenant))
            self.individus.append(fitnessCentreSESSAD)
    
    # Evalue la population en fonction de numFonctionObjectif
    # numFonctionObjectif correspond à une fonctione objective
    def evaluationPopulation(self, numFonctionObjectif: Number):
        if(numFonctionObjectif == 1):
            pass
        elif(numFonctionObjectif == 2):
            pass
        elif(numFonctionObjectif == 3):
            pass
        self.fonctionObjectif2()
        self.individus.sort(key=sortFitnessCentreSESSAD)
        for i in range(len(self.individus)):
            print(self.individus[i].fitness)
    
    """ 
    Calcul les fitness de tous les individus en fonction: 
    L’équité et l’égalité entre les employés en harmonisant la charge de travail et la distance
    parcourue
    """
    def fonctionObjectif1(self):
        pass
    
    """ 
    Calcul les fitness detous les individus en fonction: 
    Minimiser le nombre d’affectations dont la spécialité est insatisfaite
    """
    def fonctionObjectif2(self):
        for i in range(self.taillePopulation):
           self.individus[i].calculFitnessObjectif2(self.nbrMissions)
            
    """ 
    Calcul les fitness detous les individus en fonction: 
    Minimiser le nombre d'heures non travaillées et d’heures supplémentaires et la distance
    parcourue
    """         
    def fonctionObjectif3(self):
        pass
    
    """ 
    Calcul une probabilité pour chaque individu en fonction de leur fitness
    Une probabilité détermine la chance qu'un individu soit sélectionné comme parent pour les croisements 
    """
    def calculProbaIndividus(self):
        nombreDeCroisement = self.taillePopulation if(self.taillePopulation %2 == 0) else (self.taillePopulation - 1)
        sommeUnsurFitness = 0
        for i in range(self.taillePopulation):
            sommeUnsurFitness += 1/self.individus[i].fitness
        
        for i in range(self.taillePopulation):
           self.individus[i].calculProba(sommeUnsurFitness)
           print(self.individus[i].proba)
        
    # Cette fonction croise les indivis pour créer des enfants
    def croisementParents(self):
        for i in range(self.taillePopulation):
            parent1 = self.choixParentRoulette()
            parent2 = self.choixParentRoulette()
            while(parent2 is parent1):
                parent2 = self.choixParentRoulette()
            
    
    # Selectionne un parent en utilisant la méthode de la roulette
    def choixParentRoulette(self):
        randomProba = random.random()
        somme = 0
        indivusSelectionne = None
        for i in range(self.taillePopulation):
            somme += self.individus[i].proba
            if(randomProba <= somme):
                return self.individus[i]
        
        return self.individus[self.taillePopulation - 1]
        
        
# Cette fonction est utilisé pour trier les individus par leur fitness    
def sortFitnessCentreSESSAD(fitnessCentreSESSAD: FitnessCentreSESSAD):
    return fitnessCentreSESSAD.fitness     