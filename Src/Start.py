#Créé par Sébastien Doutreluingne
#le 25/05/2022

import sys
from AlgorithmeGenetique import AlgorithmeGenetique

class Start:
    # paramètres algo
    def __init__(self, nbrGeneration: int, fichierMissions, fichierDistances, fichierIntervenants, taillePopulation: int, penaliteContraintesSoft: float, tauxImpactMutation: float, tauxMutation: float):
        algo = AlgorithmeGenetique(nbrGeneration, fichierMissions, fichierDistances, fichierIntervenants, taillePopulation, penaliteContraintesSoft, tauxImpactMutation, tauxMutation)
        algo.lancerAlgo()

"""
argv[1]: nombre de générations
argv[2]: fichier csv des missions
argv[3]: fichier csv des distances
argv[4]: fichier csv des intervenants
argv[5]: taille de la population
argv[6]: penalite pour les contraintes soft
argv[7]: taux de l'impact d'une mutation sur un enfant
argv[8]: taux de mutation
"""
Start(int(sys.argv[1]), sys.argv[2], sys.argv[3], sys.argv[4], int(sys.argv[5]), float(sys.argv[6]), float(sys.argv[7]), float(sys.argv[8]))









