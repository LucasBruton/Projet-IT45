#Créé par Sébastien Doutreluingne
#le 25/05/2022

import sys
from AlgorithmeGenetique import AlgorithmeGenetique

class Start:

    # paramètres algo
    def __init__(self, nbrGeneration: int, nbrMissions: int, nbrIntervenant: int, taillePopulation: int, tauxCroisement: float, coefContraintesSoft: float, tauxMutation: float, penalite: int):
        algo = AlgorithmeGenetique(nbrGeneration, nbrMissions, nbrIntervenant, taillePopulation, tauxCroisement, coefContraintesSoft, tauxMutation, penalite)
        algo.lancerAlgo()

Start(int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5]), float(sys.argv[6]), float(sys.argv[7]), int(sys.argv[8]))
print('Welcome to Real Python!')









