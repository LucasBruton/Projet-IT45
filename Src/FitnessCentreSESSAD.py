import CentreSESSAD

class FitnessCentreSESSAD:
    def __init__(self, centreSESSAD: CentreSESSAD):
        self.centreSESSAD = centreSESSAD
        self.fitness = 0
        
    def calculFitnessObjectif2(self):
        self.fitness = 0
        for missionsDuJour in self.centreSESSAD.missions:
            for mission in self.missions[missionsDuJour]:
                if(mission.specialite != mission.intervenant.specialite):
                    self.fitness += 1
    