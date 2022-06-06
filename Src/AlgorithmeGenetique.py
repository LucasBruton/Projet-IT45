import copy
from tokenize import Number
from CentreSESSAD import CentreSESSAD
from FitnessCentreSESSAD import FitnessCentreSESSAD
from Constants import *
import random, math
from Mission import Mission
from Intervenant import Intervenant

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
        self.missions = []
        self.individus = []
        self.intervenants = []
        self.generateMissionsAndIntervenants()
        
    def generateMissionsAndIntervenants(self):
        self.intervenants = []
        for i in range(self.nbrIntervenant):
            self.intervenants.append(self.generateIntervenant(i))
            
        self.missions = []
        for i in range(self.nbrMissions):
            self.missions.append(self.generateMission(i))
        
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
        
    # Cette fonction lance l'algorithme
    def lancerAlgo(self):
        self.creationIndividus()
        self.evaluationPopulation(2)
        self.calculProbaIndividus()
        enfants = self.croisementParents()
        
        
    # Cette fonction crée la 1e génération d'indivdus
    def creationIndividus(self):
        for i in range(self.taillePopulation):
            fitnessCentreSESSAD = FitnessCentreSESSAD(CentreSESSAD(copy.deepcopy(self.missions), copy.deepcopy(self.intervenants)))
            while(not fitnessCentreSESSAD.centreSESSAD.attributionMissions()):
                # self.generateMissionsAndIntervenants()
                fitnessCentreSESSAD = FitnessCentreSESSAD(CentreSESSAD(copy.deepcopy(self.missions), copy.deepcopy(self.intervenants)))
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
        sommeUnsurFitness = 0
        for i in range(self.taillePopulation):
            sommeUnsurFitness += 1/self.individus[i].fitness
        
        for i in range(self.taillePopulation):
           self.individus[i].calculProba(sommeUnsurFitness)
           print(self.individus[i].proba)
        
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
        indivusSelectionne = None
        for i in range(self.taillePopulation):
            somme += self.individus[i].proba
            if(randomProba <= somme):
                return self.individus[i]
        
        return self.individus[self.taillePopulation - 1]
    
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
        
        for i in range(int(len(missionsEnfant2))):
            intervenantsEnfant2[missionsEnfant2[i].intervenant.id].setMission(missionsEnfant2[i])
        
        return [CentreSESSAD(missionsEnfant1, intervenantsEnfant1), CentreSESSAD(missionsEnfant2, intervenantsEnfant2)]
        
        
        
# Cette fonction est utilisé pour trier les individus par leur fitness    
def sortFitnessCentreSESSAD(fitnessCentreSESSAD: FitnessCentreSESSAD):
    return fitnessCentreSESSAD.fitness     