#Fichier en python pour la vérification du respect des contraintes
#Créé par Sébastien Doutreluingne
#le 25/25/2022

#import
from Mission import *
from Constants import *


#Constraintes du projet
class Contraintes:
    # Une mission ne peut être assignée qu'à une intervenant ayant la même compétence
    def verifCompetenceInter(intervenant):
        for jour in JOUR_DE_LA_SEMAINE:
            missionsDuJour = intervenant.missions[jour]
            # pour chaque mission dans les missions de l'intervenant
            """Pour chaque compétence de mission, vérifier si elle correspond à l'intervenant"""
            for mission in missionsDuJour:
                #si la compétence de la mission correspond à la compétence de l'intervenant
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
                        prochaine mission de la journée alors l'intervenant effectue plusieurs missions à la fois"""
                if(iMission < len(missionsDuJour)-1):
                    if ((mission.heureFin*60 + mission.minuteFin) >= (missionsDuJour[iMission+1].heureDebut*60
                                                                      +missionsDuJour[iMission+1].minuteDebut)):
                        return False
                iMission +=1
        return True

    #Accorder à chaque intervenant au moins une heure de pause midi par jour entre midi et 14h
    def verifPauseMidi(missionIntervenant, penalite: float):
        penaliteTotal = 0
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
                            penaliteTotal += penalite

                #Si la mission commence à 12h et termine après 14h
                if (720>MinDebutMiss and MinFinMiss > 840):
                    penaliteTotal += penalite

                #Si l'heure de debut commence entre 12 et 14 et que l'heure de début commence entre 12 et 13h
                if (720 <= MinDebutMiss <= 840 and 0 < MinDebutMiss - 720 < 60):
                        penaliteTotal += penalite

                # Si l'heure de fin est entre 12 et 14 et que l'heure de début commence entre 13 et 14h car la durée min est 1h
                if (720 <= MinFinMiss <= 840 and 0 < 840 - MinFinMiss < 60):
                        penaliteTotal += penalite
                i+=1
                
        return penaliteTotal



    #Respecter les heures maximales à travailler par jour
    def verifHeureMaxi(intervenant):
        nbrHeureTravSem = 0
        for jour in JOUR_DE_LA_SEMAINE:
            nombreHeureTravaille = 0
            missionsDuJour = intervenant.missions[jour]
            for mission in missionsDuJour:
                #le nombre d'heures travaillées est en minutes
                nombreHeureTravaille += (mission.heureFin*60+mission.minuteFin - mission.heureDebut*60+mission.minuteDebut)/60
            if(intervenant.quotaTravail == QUOTA_DE_TRAVAIL.TempsPlein):
                if(nombreHeureTravaille > 10):
                    # print("Intervenant", intervenant.id, jour, "False")
                    return False
            else:
                if(nombreHeureTravaille > 8):
                    # print("Intervenant ", intervenant.id, jour, "False")
                    return False
            nbrHeureTravSem  += nombreHeureTravaille
        #Vérification heures travaillées par semaine
        if (intervenant.quotaTravail == QUOTA_DE_TRAVAIL.TempsPlein):
            if (nbrHeureTravSem > 45):
                # print("Intervenant", intervenant.id, jour, "False")
                return False
        else:
            if (nombreHeureTravaille > 35):
                # print("Intervenant ", intervenant.id, jour, "False")
                return False

        return True
    """Fonction permettant de vérifier une amplitude de 12h pour chaque intervenant"""
    def verifAmpliJour(missionIntervenant):
        for jour in JOUR_DE_LA_SEMAINE:
            missionsDuJour = missionIntervenant[jour]

            """"L'amplitude de la journée correspond à l'heure de fin de la dernière mission de la journée
            moins l'heure de début de la première mission de la journée"""
            #S'il y a au moins une mission dans la journée
            if(len(missionsDuJour) > 0):
                """l'amplitude correspond à la différence entre l'heure de fin de la dernière mission et l'heure de début de la première mission"""
                amplitude = ((missionsDuJour[len(missionsDuJour)-1].heureFin*60 + missionsDuJour[len(missionsDuJour)-1].minuteFin)/60\
                            - (missionsDuJour[0].heureDebut*60 + missionsDuJour[0].minuteDebut)/60)
                if(amplitude > 12):
                    # print("Amplitude dépassé jour", jour, amplitude)
                    return False
        return True
            
    #Verification du temps de déplacement, il va vérifier la distance entre la mission actuel et la mission précédente
    def verifTempsDeplacement(intervenant):
        nbrHeureTravSem = 0
        for jour in JOUR_DE_LA_SEMAINE:
            iMission = 0
            nombreHeureTravaille = 0
            missionsDuJour = intervenant.missions[jour]
            for i in range(1, len(missionsDuJour)):
                tempsEntreMission = 0
                tempsEntreMission = missionsDuJour[i].distances[missionsDuJour[i - 1].id + 1] / VITESSE_PAR_HEURE

                nombreHeureTravaille += (missionsDuJour[i].heureFin * 60 + missionsDuJour[i].minuteFin -
                                         missionsDuJour[i].heureDebut * 60 + missionsDuJour[i].minuteDebut) / 60 \
                                        + tempsEntreMission


                #vérification du temps entre 2 missions
                if ((missionsDuJour[i].heureDebut*60+missionsDuJour[i].minuteDebut - tempsEntreMission*60) <
                        (missionsDuJour[i-1].heureFin * 60 + missionsDuJour[i-1].minuteFin)):
                    #print(missionsDuJour[i], missionsDuJour[i - 1].id, tempsEntreMission)
                    return False

                #Vérification du quota de travail
                if (intervenant.quotaTravail == QUOTA_DE_TRAVAIL.TempsPlein):
                    if (nombreHeureTravaille > 10):
                        #print("Intervenant", intervenant.id, jour, "False")
                        return False
                else:
                    if (nombreHeureTravaille > 8):
                        #print("Intervenant ", intervenant.id, jour, "False")
                        return False
            #Vérification de l'amplitude
            # S'il y a au moins une mission dans la journée
            if (len(missionsDuJour) > 1):
                #Rajout de la disntance entre le centre SESSAD(i = 0) et la première mission(missionsDuJour[1].id)
                heureFinDernieremission = missionsDuJour[len(missionsDuJour) - 1].heureFin + missionsDuJour[
                    len(missionsDuJour) - 1].minuteFin/60
                heureDebutPremieremission = (missionsDuJour[0].heureDebut + missionsDuJour[0].minuteDebut/60)
                tempsEntreSessadMission0 = missionsDuJour[0].distances[0] / VITESSE_PAR_HEURE
                tempsEntreSessadDerniereMission = missionsDuJour[len(missionsDuJour) - 1].distances[0] / VITESSE_PAR_HEURE
                amplitude = ((heureFinDernieremission + tempsEntreSessadDerniereMission) - (heureDebutPremieremission - tempsEntreSessadMission0))
                if (amplitude > 12):
                    #print("Amplitude dépassé jour", jour, amplitude)
                    return False
        # Vérification heures travaillées par semaine
        if (intervenant.quotaTravail == QUOTA_DE_TRAVAIL.TempsPlein):
            if (nbrHeureTravSem > 45):
                # print("Intervenant", intervenant.id, jour, "False")
                return False
        else:
            if (nombreHeureTravaille > 35):
                # print("Intervenant ", intervenant.id, jour, "False")
                return False
        return True




    # Vérifie toutes les contraintes hard pour un intervenant
    def verifAllContraintesHard(intervenant):
        #print("\nContraintes n°1 : Respect du quota de travail :")
        if(not Contraintes.verifHeureMaxi(intervenant)):
            return False
        
        #print("\nContraintes n°2 : Respect de l'amplitude de toutes les journées")
        if(not Contraintes.verifAmpliJour(intervenant.missions)):
            return False
            
        #print("\nContraintes n°3 : Respect de la compétence de toutes les missions")
        if(not Contraintes.verifCompetenceInter(intervenant)):
            return False

        #print("\nContraintes n°4 : Respect de la non superposition des missions")
        if(not Contraintes.verifNonSuperpoMiss(intervenant.missions)):
            return False
        
        #print("\nContraintes n°6 : Respect de la distance entre chaque mission")
        if (not Contraintes.verifTempsDeplacement(intervenant)):
            return False
        return True
    
    # Calcule les pénalités pour les contraintes soft
    def verifAllContraintesSoft(intervenants, penalite: float):
        penaliteTotal = 0
        for intervenant in intervenants:
            penaliteTotal += Contraintes.verifPauseMidi(intervenant.missions, penalite)
         
        print("PenaliteTotal ", penaliteTotal)   
        return penaliteTotal
