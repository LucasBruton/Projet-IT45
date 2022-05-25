#Fichier en python pour la vérification du respect des contraintes
#Créé par Sébastien Doutreluingne
#le 25/25/2022

#import
from Mission import *


class Contraintes:


    def verifCompetInter(self):
        pass
    def verifNonSupperpoMiss(self):
        pass


    def verif1MissParInter(self):
        pass
    def verifPauseMidi(missionIntervenant):
        #missionPauseMidi = 0
        i = 0
        #pour chaque mission dans les missions de l'intervenant
        for mission in missionIntervenant:
            dureeMission = mission.heureFin - mission.heureDebut

            """Si une mission commence à 13h, il faut vérifier que la mission d'avant ne se termine pas à 13h
            vérification effectué si les deux missions sont effectuées le même jour
             verification que l'heure de fin de la mission d'avant est inférieure à 13h"""
            if not(mission.heureDebut == 13 and mission.jourDeLaSemaine == missionIntervenant[i-1].jourDeLaSemaine \
                    and missionIntervenant[i-1].heureFin < 13):
                        return False

            """Si une mission termine à 13h, il faut vérifier que la prochaine ne commence pas à 13h
            vérification effectué si les deux missions sont effectuées le même jour
            verification que l'heure de fin de la mission d'avant est inférieure à 13h"""
            if not(mission.heureFin == 13 and mission.jourDeLaSemaine == missionIntervenant[i + 1].jourDeLaSemaine \
                and missionIntervenant[i + 1].heureDebut > 13):
                        return True
            """Si une mission commence entre 10h et 12h et que la duree de la mission doit être inférieure à la 
             difference entre l'heure de fin max de la pause repas et l'heure de debut de la mission"""
            if not(mission.heureDebut >= 10 and mission.heureDebut <= 12 and (14-mission.heureDebut > dureeMission)):
                return True
            i+=1




    def verifHeureMaxi(intervenant):
        for jour in missionIntervenant:
            nombreHeureTravaille = 0
            for mission in missionIntervenant[jour]:
                nombreHeureTravaille += (mission.heureFin - mission.heureDebut)
            if(intervenant.quotaTravail == QUOTA_DE_TRAVAIL.TempsPlein):
                if(nombreHeureTravaille >= ):


    def verifLimHeureSupp(self):
        pass
    def verifAmpliJour(self):
        pass
    def verifTempsDeplacement(self):
        pass



#paramètres






