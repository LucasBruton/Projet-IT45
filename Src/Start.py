#Créé par Sébastien Doutreluingne
#le 25/05/2022

import sys

class Start:

    # paramètres algo
    def __init__(self, nbrGeneration, nbrMissions, nbrIntervenant, taillePopulation, tauxCroisement,
                 coefContraintesSoft, tauxMutation, penalite):
        self.nbrGeneration = nbrGeneration
        self.nbrMissions = nbrMissions
        self.nbrIntervenant = nbrIntervenant
        self.taillePopulation = taillePopulation
        self.tauxCroisement = tauxCroisement
        self.coefContraintesSoft = coefContraintesSoft
        self.tauxMutation = tauxMutation
        self.penalite = penalite



Start(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5], sys.argv[6], sys.argv[7], sys.argv[8])
print('Welcome to Real Python!')









