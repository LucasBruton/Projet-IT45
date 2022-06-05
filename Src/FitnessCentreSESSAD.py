from CentreSESSAD import CentreSESSAD

# Cette class permet d'assigner une fitness et une probabilité à un centre SESSAD
class FitnessCentreSESSAD:
    def __init__(self, centreSESSAD: CentreSESSAD):
        self.centreSESSAD = centreSESSAD
        self.fitness = 0
        self.proba = 0
        
    def calculFitnessObjectif2(self, nbMissions):
        self.fitness = 0
        for mission in self.centreSESSAD.missions:
            if(mission.specialite != mission.intervenant.specialite):
                self.fitness += 1
        self.fitness *= (100/nbMissions)
    
    def calculProba(self, sommeUnSurFi):
        self.proba = (1/self.fitness)/sommeUnSurFi
