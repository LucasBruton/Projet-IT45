import copy
from pydoc import doc
from tokenize import Number
from CentreSESSAD import CentreSESSAD
from FitnessCentreSESSAD import FitnessCentreSESSAD
from Constants import *
import random, math
from Mission import Mission
from Intervenant import Intervenant
from Contraintes import Contraintes
from LireCSV import *

"""
Cette classe est utilisée pour lancer l'algorithme génétique du projet
"""
class AlgorithmeGenetique:
    # Constructeur de la classe
    def __init__(self, nbrGeneration, fichierMissions, fichierDistances, fichierIntervenants, taillePopulation: int, penaliteContraintesSoft: float, tauxImpactMutation: float, tauxMutation: float):
        self.nbrGeneration = nbrGeneration
        self.taillePopulation = taillePopulation
        self.penaliteContraintesSoft = penaliteContraintesSoft
        self.tauxImpactMutation = tauxImpactMutation
        self.tauxMutation = tauxMutation
        self.missions, self.distancesCentreSESSAD = lectureMission(fichierMissions, fichierDistances)[0], lectureMission(fichierMissions, fichierDistances)[1]
        self.intervenants = lectureIntervenant(fichierIntervenants)
        self.individus = []   
        
    # Cette fonction lance l'algorithme
    def lancerAlgo(self):
        self.creationIndividus()
        self.evaluationPopulation(1)
        for i in range(self.nbrGeneration):
            if(self.individus[0].fitness == 0):
                break
            self.calculProbaIndividus()
            enfants = self.croisementParents()
            self.mutationEnfants(enfants)
            self.evaluationEnfants(enfants, 1)
            self.creationNouvelleGeneration(enfants)
        self.individus = self.individus[0: math.ceil(len(self.individus)/2)]  
        self.evaluationPopulation(2)
        self.individus = self.individus[0: math.ceil(len(self.individus)/2)]  
        self.evaluationPopulation(3)
        
        # Print la meilleur solution
        print("Meilleur solution:\n")
        self.individus[0].centreSESSAD.printSolution()
        self.individus[0].calculFitnessObjectif1()
        penaliteSoft = 1 + Contraintes.verifAllContraintesSoft(self.individus[0].centreSESSAD.intervenants, self.penaliteContraintesSoft)
        self.individus[0].fitness = self.individus[0].fitness * penaliteSoft
        print("Fitnness 1 ", self.individus[0].fitness)
        self.individus[0].calculFitnessObjectif2(len(self.missions))
        self.individus[0].fitness = self.individus[0].fitness * penaliteSoft
        print("Fitnness 2 ", self.individus[0].fitness)
        self.individus[0].calculFitnessObjectif3()
        self.individus[0].fitness = self.individus[0].fitness * penaliteSoft
        print("Fitnness 3 ", self.individus[0].fitness)
        
    # Cette fonction crée la 1e génération d'indivdus
    def creationIndividus(self):
        for i in range(self.taillePopulation):
            fitnessCentreSESSAD = FitnessCentreSESSAD(CentreSESSAD(copy.deepcopy(self.missions), copy.deepcopy(self.intervenants), self.distancesCentreSESSAD))
            while(not fitnessCentreSESSAD.centreSESSAD.attributionMissions()):
                fitnessCentreSESSAD = FitnessCentreSESSAD(CentreSESSAD(copy.deepcopy(self.missions), copy.deepcopy(self.intervenants), self.distancesCentreSESSAD))
            self.individus.append(fitnessCentreSESSAD)
    
    # Evalue la population en fonction de numFonctionObjectif
    # numFonctionObjectif correspond à une fonctione objective
    def evaluationPopulation(self, numFonctionObjectif: Number):
        if(numFonctionObjectif == 1):
            self.fonctionObjectif1()
        elif(numFonctionObjectif == 2):
            self.fonctionObjectif2()
        elif(numFonctionObjectif == 3):
            self.fonctionObjectif3()
        
        for i in range(len(self.individus)):
            self.individus[i].fitness = self.individus[i].fitness * (1 + Contraintes.verifAllContraintesSoft(self.individus[i].centreSESSAD.intervenants, self.penaliteContraintesSoft))
            
        self.individus.sort(key=sortFitnessCentreSESSAD)
    
    """ 
    Calcul les fitness de tous les individus en fonction: 
    L’équité et l’égalité entre les employés en harmonisant la charge de travail et la distance parcourue
    """
    def fonctionObjectif1(self):
        for i in range(len(self.individus)):
           self.individus[i].calculFitnessObjectif1()
    
    """ 
    Calcul les fitness detous les individus en fonction: 
    Minimiser le nombre d’affectations dont la spécialité est insatisfaite
    """
    def fonctionObjectif2(self):
        for i in range(len(self.individus)):
           self.individus[i].calculFitnessObjectif2(len(self.missions))
            
    """ 
    Calcul les fitness detous les individus en fonction: 
    Minimiser le nombre d'heures non travaillées et d’heures supplémentaires et la distance parcourue
    """         
    def fonctionObjectif3(self):
        for i in range(len(self.individus)):
           self.individus[i].calculFitnessObjectif3()
    
    """ 
    Calcul une probabilité pour chaque individu en fonction de leur fitness
    Une probabilité détermine la chance qu'un individu soit sélectionné comme parent pour les croisements 
    """
    def calculProbaIndividus(self):
        sommeUnsurFitness = 0
        for i in range(self.taillePopulation):
            sommeUnsurFitness += 1/self.individus[i].fitness
        
        for i in range(self.taillePopulation):
           self.individus[i].calculProba(sommeUnsurFitness)
        
    # Cette fonction croise les indivis pour créer des enfants
    def croisementParents(self):
        enfants = []
        for i in range(math.floor(self.taillePopulation/2)):
            parent1 = self.choixParentRoulette()
            parent2 = self.choixParentRoulette()
            while(parent2 is parent1):
                parent2 = self.choixParentRoulette()
            for centre in self.generationEnfants(parent1, parent2):
                if(centre.testContraintesHard()):
                    enfants.append(FitnessCentreSESSAD(centre))
        
        return enfants
            
    
    # Selectionne un parent en utilisant la méthode de la roulette
    def choixParentRoulette(self):
        randomProba = random.random()
        somme = 0
        for i in range(self.taillePopulation):
            somme += self.individus[i].proba
            if(randomProba <= somme):
                return self.individus[i]
        
        return self.individus[self.taillePopulation - 1]
    
    # Génère deux centreSESSAD
    def generationEnfants(self, parent1, parent2):
        missionsParent1 = copy.deepcopy(parent1.centreSESSAD.missions)
        missionsParent2 = copy.deepcopy(parent2.centreSESSAD.missions)

        if(len(missionsParent1)%2 == 0):     
            moitie1Parent1 = missionsParent1[0: int(len(missionsParent1)/2)]
            moitie2Parent1 = missionsParent1[int(len(missionsParent1)/2): int(len(missionsParent1))]
            moitie1Parent2 = missionsParent2[0: int(len(missionsParent2)/2)]
            moitie2Parent2 = missionsParent2[int(len(missionsParent2)/2): int(len(missionsParent2))]
        else:
            moitie1Parent1 = missionsParent1[0: math.floor(len(missionsParent1)/2)]
            moitie2Parent1 = missionsParent1[math.floor(len(missionsParent1)/2): int(len(missionsParent1))]
            moitie1Parent2 = missionsParent2[0: math.floor(len(missionsParent2)/2)]
            moitie2Parent2 = missionsParent2[math.floor(len(missionsParent2)/2): int(len(missionsParent2))]
            
        missionsEnfant1 = moitie1Parent1 + moitie2Parent2
        missionsEnfant2 = moitie1Parent2 + moitie2Parent1
        intervenantsEnfant1 = copy.deepcopy(self.intervenants)
        intervenantsEnfant2 = copy.deepcopy(self.intervenants)
        
        for i in range(int(len(missionsEnfant1))):
            intervenantsEnfant1[missionsEnfant1[i].intervenant.id].setMission(missionsEnfant1[i])
            missionsEnfant1[i].intervenant = intervenantsEnfant1[missionsEnfant1[i].intervenant.id]
        
        for i in range(int(len(missionsEnfant2))):
            intervenantsEnfant2[missionsEnfant2[i].intervenant.id].setMission(missionsEnfant2[i])
            missionsEnfant2[i].intervenant = intervenantsEnfant2[missionsEnfant2[i].intervenant.id]
        
        return [CentreSESSAD(missionsEnfant1, intervenantsEnfant1, self.distancesCentreSESSAD), CentreSESSAD(missionsEnfant2, intervenantsEnfant2, self.distancesCentreSESSAD)]
    
    # Applique des mutations sur les enfants
    def mutationEnfants(self, enfants):
        enfantsMutation = copy.copy(enfants)
        nombreMutation = math.floor(len(enfants) * self.tauxMutation)
        for i in range(nombreMutation):
            enfantAMuter = enfantsMutation[random.randint(0, len(enfantsMutation)-1)]
            if(0.5 < random.random()):
                self.mutationChangementIntervenantMission(enfantAMuter)
            else :
                self.mutationCroisements(enfantAMuter)
            enfantsMutation.remove(enfantAMuter)
        return enfants
        
    """
    Tente de modifier les intervenants d'un certain nombre missions.
    Le nombre de missions affectées dépend de self.tauxImpactMutation
    """
    def mutationChangementIntervenantMission(self, enfant):
        nombreChangements = math.floor(len(enfant.centreSESSAD.missions) * self.tauxImpactMutation)
        missionsEnfant = copy.copy(enfant.centreSESSAD.missions)
        for i in range(nombreChangements):
            randomMission = missionsEnfant[random.randint(0, len(missionsEnfant) - 1)]
            previousIntervenant = randomMission.intervenant
            previousIntervenant.removeMission(randomMission)
            listIntervenants = copy.copy(enfant.centreSESSAD.intervenants)
            listIntervenants.remove(previousIntervenant)

            testMutationReussi = False
            while(not testMutationReussi and len(listIntervenants) > 0):
                randomIntervenant = listIntervenants.pop(random.randint(0, len(listIntervenants) - 1)) 
                randomMission.intervenant = randomIntervenant
                randomIntervenant.setMission(randomMission)
                testMutationReussi = Contraintes.verifAllContraintesHard(randomIntervenant)
                
                if(not testMutationReussi):
                    randomIntervenant.intervenant = None
                    randomIntervenant.removeMission(randomMission)
            
            if(randomMission.intervenant == None):
                randomMission.intervenant = previousIntervenant
                previousIntervenant.addMission(randomMission)
    
            missionsEnfant.remove(randomMission)
    
    """
    Tente de modifier croiser les intervenants entre 2 missions
    Le nombre de missions affectées dépend de self.tauxImpactMutation
    """ 
    def mutationCroisements(self, enfant):
        nombreCroisements = math.floor(len(enfant.centreSESSAD.missions) * self.tauxImpactMutation / 2)
        missionsEnfant = copy.copy(enfant.centreSESSAD.missions)
        for i in range(nombreCroisements):
            randomMission1 = missionsEnfant[random.randint(0, len(missionsEnfant) - 1)]
            missionsEnfant.remove(randomMission1)
            randomMission2 = missionsEnfant[random.randint(0, len(missionsEnfant) - 1)]
            missionsEnfant.remove(randomMission2)
            
            if(randomMission1.intervenant == randomMission2.intervenant or randomMission1.competence != randomMission2.competence):
                continue

            previousIntervenantMission1 = randomMission1.intervenant
            previousIntervenantMission2 = randomMission2.intervenant
            
            randomMission1.intervenant = previousIntervenantMission2
            randomMission2.intervenant = previousIntervenantMission1
            previousIntervenantMission1.setMission(randomMission2)
            previousIntervenantMission2.setMission(randomMission1)
            previousIntervenantMission1.removeMission(randomMission1)
            previousIntervenantMission2.removeMission(randomMission2)
            
            if(not Contraintes.verifAllContraintesHard(previousIntervenantMission1) 
               or not Contraintes.verifAllContraintesHard(previousIntervenantMission2)):
                randomMission1.intervenant = previousIntervenantMission1
                randomMission2.intervenant = previousIntervenantMission2
                previousIntervenantMission1.setMission(randomMission1)
                previousIntervenantMission2.setMission(randomMission2)
                previousIntervenantMission1.removeMission(randomMission2)
                previousIntervenantMission2.removeMission(randomMission1)
    
    # Evalue les enfants en fonction de la fonction objective choisie
    def evaluationEnfants(self, enfants, numFonctionObjective: Number):
        if(numFonctionObjective == 1):
            self.fitnessEnfantFonctionObjectif1(enfants)
        elif(numFonctionObjective == 2):
            self.fitnessEnfantFonctionObjectif2(enfants)
        elif(numFonctionObjective == 3):
            self.fitnessEnfantFonctionObjectif3(enfants)
            
        for i in range(len(enfants)):
            enfants[i].fitness = enfants[i].fitness * (1 + Contraintes.verifAllContraintesSoft(enfants[i].centreSESSAD.intervenants, self.penaliteContraintesSoft))
         
    # Calcul le fitness des enfants en fonction de la 1e fonction objective
    def fitnessEnfantFonctionObjectif1(self, enfants):            
        for i in range(len(enfants)):
           enfants[i].calculFitnessObjectif1() 
    
    # Calcul le fitness des enfants en fonction de la 2e fonction objective
    def fitnessEnfantFonctionObjectif2(self, enfants):            
        for i in range(len(enfants)):
           enfants[i].calculFitnessObjectif2(len(self.missions))
    
    # Calcul le fitness des enfants en fonction de la 3e fonction objective
    def fitnessEnfantFonctionObjectif3(self, enfants):            
        for i in range(len(enfants)):
           enfants[i].calculFitnessObjectif3()   
    
    # Créée une nouvelle génération à partir de la génération précédente et des enfants créés
    def creationNouvelleGeneration(self, enfants):
        self.individus.extend(enfants)
        self.individus.sort(key=sortFitnessCentreSESSAD)
        self.individus = self.individus[0: self.taillePopulation]  
        
# Cette fonction est utilisé pour trier les individus par leur fitness    
def sortFitnessCentreSESSAD(fitnessCentreSESSAD: FitnessCentreSESSAD):
    return fitnessCentreSESSAD.fitness     