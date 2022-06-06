#Fichier en python pour la vérification du respect des contraintes
#Créé par Sébastien Doutreluingne
#le 25/25/2022

#import
from Mission import *
from Constants import COMPETENCE, SPECIALITE, JOUR_DE_LA_SEMAINE, QUOTA_DE_TRAVAIL


# Constraintes du projet
class Contraintes:

    # Une mission ne peut être assignée qu'à une intervenant ayant la même compétence
    def verifCompetenceInter(intervenant):
        for jour in JOUR_DE_LA_SEMAINE:
            missionsDuJour = intervenant.missions[jour]
            # pour chaque mission dans les missions de l'intervenant
            """Pour chaque compétence de mission, vérifier si elle correspond à l'intervenant"""
            for mission in missionsDuJour:
                
                if mission.competence != intervenant.competence:
                    return False
        return True

    # Chaque intervenant ne peut réaliser qu'une mission à la fois
    def verifNonSuperpoMiss(missionIntervenant):

        for jour in JOUR_DE_LA_SEMAINE:
            iMission = 0
            missionsDuJour = missionIntervenant[jour]
            # pour chaque mission dans les missions de l'intervenant
            for mission in missionsDuJour:
                """Vérification que l'heure de fin d'une mission et plus grand ou égal à l'heure de début de la
                        prochaine mission de la journée alors l'intervenant effectue pls missions à la fois"""
                if(iMission < len(missionsDuJour)-1):
                    if ((mission.heureFin*60 + mission.minuteFin) >= (missionsDuJour[iMission+1].heureDebut*60
                                                                      +missionsDuJour[iMission+1].minuteDebut)):
                        return False
                iMission +=1
        return True

    #Accorder à chaque intervenant au moins une heure de pause midi par jour entre midi et 14h
    def verifPauseMidi(missionIntervenant):
        #missionPauseMidi = 0
        for jour in JOUR_DE_LA_SEMAINE:
            i = 0
            missionsDuJour = missionIntervenant[jour]
            #pour chaque mission dans les missions de l'intervenant
            for mission in missionsDuJour:
                MinDebutMiss = mission.heureDebut*60+mission.minuteDebut
                MinFinMiss =mission.heureFin*60+mission.minuteFin
                #Si une mission commence entre 12 et 14h et que ce n'est pas la première mission
                if (720 <= MinDebutMiss <= 840 and i !=0):
                    # Si la mission d'avant est entre 12 et 14h
                    if(720 <= missionsDuJour[i - 1].heureFin*60+missionsDuJour[i - 1].minuteFin <= 840):
                        """Si la différence entre l'heure début de la mission et l'heure de fin de celle d'avant
                        est inférieur à 1h(60 minutes)"""
                        if(MinDebutMiss - missionsDuJour[i-1].heureFin*60+missionsDuJour[i-1].minuteFin) < 60:
                            return False

                if (720<MinDebutMiss and MinFinMiss > 840):
                    return False
                #Si l'heure de debut ou l'heure de fin est entre 12h et 14h
                if ((720 <= MinDebutMiss <= 840) or (720 <= MinFinMiss <= 840)):
                    if(840-MinFinMiss < 60 or MinDebutMiss-720 < 60):
                        return False
                i+=1
        return True



    #Respecter les heures maximales à travailler par jour
    def verifHeureMaxi(intervenant):
        for jour in JOUR_DE_LA_SEMAINE:
            nombreHeureTravaille = 0
            for mission in intervenant.missions[jour]:
                nombreHeureTravaille += (mission.heureFin*60+mission.minuteFin - mission.heureDebut*60+mission.minuteDebut)/60
            if(intervenant.quotaTravail == QUOTA_DE_TRAVAIL.TempsPlein):
                if(nombreHeureTravaille > 10):
                    # print("Intervenant", intervenant.id, jour, "False")
                    return False
                else:
                    # print("Intervenant ", intervenant.id, jour, "True")
                    return True

            else:
                if(nombreHeureTravaille > 8):
                    # print("Intervenant ", intervenant.id, jour, "False")
                    return False
                else:
                    # print("Intervenant ", intervenant.id, jour, "True")
                    return True

    """Fonction permettant de vérifier une aplitude de 12h pour chaque intervenant"""
    def verifAmpliJour(missionIntervenant):
        for jour in JOUR_DE_LA_SEMAINE:
            missionsDuJour = missionIntervenant[jour]

            """"L'amplitude de la journée correspond à l'heure de fin de la dernière mission de la journée
            moins l'heure de début de la première mission de la journée"""
            #S'il y a au moins une mission dans la journée
            if(len(missionsDuJour) > 0):
                amplitude = ((missionsDuJour[len(missionsDuJour)-1].heureFin*60 + missionsDuJour[len(missionsDuJour)-1].minuteFin)/60\
                            - (missionsDuJour[0].heureDebut*60 + missionsDuJour[0].minuteDebut)/60)
                if(amplitude > 12):
                    # print("Amplitude dépassé jour", jour, amplitude)
                    return False
        return True
            
            
    def verifTempsDeplacement(self):
        pass


    # Vérifie toutes les contraintes hard pour un intervenant
    def verifAllContraintes(intervenant):
        # print("\nContraintes n°1 : Respect du quota de travail :")
        if(not Contraintes.verifHeureMaxi(intervenant)):
            return False
        
        # print("\nContraintes n°2 : Respect du quota de travail")
        if(not Contraintes.verifHeureMaxi(intervenant)):
            return False
        
        # print("\nContraintes n°3 : Respect de l'amplitude de toutes les journées")
        if(not Contraintes.verifAmpliJour(intervenant.missions)):
            return False
            
        # print("\nContraintes n°4 : Respect de la compétence de toutes les missions")
        if(not Contraintes.verifCompetenceInter(intervenant)):
            return False

        # print("\nContraintes n°5 : Respect de la non superposition des missions")
        if(not Contraintes.verifNonSuperpoMiss(intervenant.missions)):
            return False
        
        return True







