#Fichier en python pour la vérification du respect des contraintes
#Créé par Sébastien Doutreluingne
#le 25/25/2022

#import
from Mission import *
from Constants import COMPETENCE, SPECIALITE, JOUR_DE_LA_SEMAINE, QUOTA_DE_TRAVAIL

class Contraintes:

    def verifCompetenceInter(intervenant):
        for jour in JOUR_DE_LA_SEMAINE:
            missionsDuJour = intervenant.missions[jour]
            # pour chaque mission dans les missions de l'intervenant
            """Pour chaque compétence de mission, vérifier si elle correspond à l'intervenant"""
            for mission in missionsDuJour:
                if mission.competence != intervenant.competence:
                    return False
        return True

    def verifNonSuperpoMiss(missionIntervenant):

        for jour in JOUR_DE_LA_SEMAINE:
            iMission = 0
            missionsDuJour = missionIntervenant[jour]
            # pour chaque mission dans les missions de l'intervenant
            for mission in missionsDuJour:
                """Vérification que l'heure de fin d'une mission et plus grand ou égal à l'heure de début de la
                        prochaine mission de la journée alors l'intervenant effectue pls missions à la fois"""
                if(iMission < len(missionsDuJour)-1):
                    if mission.heureFin >= missionsDuJour[iMission+1].heureDebut:
                        return False
                iMission +=1
        return True

    def verif1MissParInter(intervenants):

        """Création d'une double boucle pour vérifier si l'id d'une mission de l'intervenant1
            correspond à l'id d'une mission de l'intervenant2 """
        for intervenant1 in intervenants:
            for intervenant2 in intervenants:
                """si l'intervenant 1 correspond à l'intervenant 2, c'est évidant qu'ils ont le même emplois du temps
                #on va donc éviter ce genre de situation"""
                if intervenant1 == intervenant2:
                    continue
                for jour in JOUR_DE_LA_SEMAINE:
                    for missionInter1 in intervenant1.missions[jour]:
                        for missionInter2 in intervenant2.missions[jour]:
                            if missionInter1.id == missionInter2.id:
                                return False
        return True



    def verifPauseMidi(missionIntervenant):
        #missionPauseMidi = 0
        for jour in JOUR_DE_LA_SEMAINE:
            i = 0
            missionsDuJour = missionIntervenant[jour]
            #pour chaque mission dans les missions de l'intervenant
            for mission in missionsDuJour:
                dureeMission = mission.heureFin - mission.heureDebut

                """Si une mission commence à 13h, il faut vérifier que la mission d'avant ne se termine pas à 13h
                vérification effectué si les deux missions sont effectuées le même jour
                 verification que l'heure de fin de la mission d'avant est inférieure à 13h"""
                if(mission.heureDebut == 13 and i !=0):     #Si ce n'est pas le première mission
                    if(mission.jourDeLaSemaine == missionsDuJour[i-1].jourDeLaSemaine \
                            and missionsDuJour[i-1].heureFin >= 13):
                        print("Probleme avec une mission:", mission.id)
                        return False

                """Si une mission termine à 13h, il faut vérifier que la prochaine ne commence pas à 13h
                vérification effectué si les deux missions sont effectuées le même jour
                verification que l'heure de fin de la mission d'avant est inférieure à 13h"""
                if (mission.heureFin == 13 and i < len(missionsDuJour)-1):
                    if(mission.jourDeLaSemaine == missionsDuJour[i + 1].jourDeLaSemaine \
                            and missionsDuJour[i + 1].heureDebut <= 13):
                        print("Probleme avec une mission:", mission.id)
                        return False
                """Si une mission commence entre 10h et 12h et que la duree de la mission n'est inférieure à la 
                 difference entre l'heure de fin max de la pause repas et l'heure de debut de la mission"""
                if (mission.heureDebut >= 10 and mission.heureDebut <= 12 and not(14-mission.heureDebut > dureeMission)):
                    print("Probleme avec une mission:", mission.id)
                    return False
                i+=1
        return True




    def verifHeureMaxi(intervenant):
        for jour in JOUR_DE_LA_SEMAINE:
            nombreHeureTravaille = 0
            for mission in intervenant.missions[jour]:
                nombreHeureTravaille += (mission.heureFin - mission.heureDebut)
            if(intervenant.quotaTravail == QUOTA_DE_TRAVAIL.TempsPlein):
                if(nombreHeureTravaille > 8):
                    print("Intervenant", intervenant.id, jour, "False")
                    #return False
                else:
                    print("Intervenant ", intervenant.id, jour, "True")
                   # return True

            else:
                if(nombreHeureTravaille > 6):
                    print("Intervenant ", intervenant.id, jour, "False")
                   # return False
                else:
                    print("Intervenant ", intervenant.id, jour, "True")
                   # return True


    def verifLimHeureSupp(self):

        pass
    def verifAmpliJour(missionIntervenant):
        for jour in JOUR_DE_LA_SEMAINE:
            missionsDuJour = missionIntervenant[jour]

            """"L'amplitude de la journée correspond à l'heure de fin de la dernière mission de la journée
            moins l'heure de début de la première mission de la journée"""
            #S'il y a au moins une mission dans la journée
            if(len(missionsDuJour) > 0):
                amplitude = missionsDuJour[len(missionsDuJour)-1].heureFin - missionsDuJour[0].heureDebut
                if(amplitude > 12):
                    print("Amplitude dépassé jour", jour, amplitude)
                    return False
        return True
            
            
    def verifTempsDeplacement(self):
        pass




    def verifAllContraintes(intervenants):
        for intervenant in intervenants:
            print("\nContraintes n'6 : Respect du quota de travail :")
            Contraintes.verifHeureMaxi(intervenant)
            print("\nContraintes n'5 : Respect de la pause midi")
            Verif = Contraintes.verifPauseMidi(intervenant.missions)
            print("Respecter ?", Verif)
            print("\nContraintes n'8 : Respect de l'amplitude de toutes les journées")
            Verif = Contraintes.verifAmpliJour(intervenant.missions)
            print("Respecter ?", Verif)
            print("\nContraintes n'2 : Respect de la compétence de toutes les missions")
            Verif = Contraintes.verifCompetenceInter(intervenant)
            print("Respecter ?", Verif)
            print("\nContraintes n'3 : Respect de la non superposition des missions")
            Verif = Contraintes.verifNonSuperpoMiss(intervenant.missions)
            print("Respecter ?", Verif)

        print("\n\n\nContraintes n'4 : Respect que chaque mission soit faite par 1 seul et 1 seul intervenant")
        Verif = Contraintes.verif1MissParInter(intervenants)
        print("Respecter ?", Verif)

#paramètres






