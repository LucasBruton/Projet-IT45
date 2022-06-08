import csv
from Mission import Mission
from Constants import *
from Intervenant import Intervenant




def lectureMission():
    fileMission = open('../include/45-4/Missions.csv', 'r')
    fileDistance = open('../include/45-4/Distances.csv', 'r')
    fichierMission = csv.reader(fileMission)
    fichierDistance = csv.reader(fileDistance)
    NombreMission = 0
    distances = []
    missionsParJour = {
        JOUR_DE_LA_SEMAINE.Lundi: [],
        JOUR_DE_LA_SEMAINE.Mardi: [],
        JOUR_DE_LA_SEMAINE.Mercredi: [],
        JOUR_DE_LA_SEMAINE.Jeudi: [],
        JOUR_DE_LA_SEMAINE.Vendredi: []
    }
    #Récupère la distance
    for ligne in fichierDistance:
        distances.append(ligne)

    for ligne in fichierMission:
        #id
        NombreMission += 1
        id = int(ligne[0])-1
        print(ligne[1])
        #Jour de la semaine
        jourDeLaSemaineInt = int(ligne[1])
        if jourDeLaSemaineInt == 1:
            jourDeLaSemaine = JOUR_DE_LA_SEMAINE.Lundi
        elif jourDeLaSemaineInt == 2:
            jourDeLaSemaine = JOUR_DE_LA_SEMAINE.Mardi
        elif jourDeLaSemaineInt == 3:
            jourDeLaSemaine = JOUR_DE_LA_SEMAINE.Mercredi
        elif jourDeLaSemaineInt == 4:
            jourDeLaSemaine = JOUR_DE_LA_SEMAINE.Jeudi
        else:
            jourDeLaSemaine = JOUR_DE_LA_SEMAINE.Vendredi
        #Heure debut et fin
        heureDebut = int(ligne[2])//60
        minuteDebut = int(ligne[2])%60
        heureFin = int(ligne[3])// 60
        minuteFin = int(ligne[3]) % 60
        #Competence
        if ligne[4] == "LPC":
            competence = COMPETENCE.LanguageDesSignes
        else:
            competence = COMPETENCE.CodageLPC
        #Specialite
        specialite = ligne[5]
        if(specialite == "Menuiserie"):
            specialite = SPECIALITE.Menuiserie
        elif(specialite == "Electricite"):
            specialite = SPECIALITE.Electricite
        elif (specialite == "Mecanique"):
            specialite = SPECIALITE.Mecanique
        elif (specialite == "Jardinage"):
            specialite = SPECIALITE.Jardinage
        else:
            specialite = SPECIALITE.Musique


        missionsParJour[jourDeLaSemaine].append(Mission(id, jourDeLaSemaine, heureDebut, minuteDebut, heureFin, minuteFin, specialite, competence, distances[NombreMission]))
    fileMission.close()
    return missionsParJour, NombreMission

#fonction qui lit le fichier Intervenant.csv
def lectureIntervenant():
    #lecture du fichier Intervenant
    fileIntervenant = open('../include/45-4/Intervenants.csv', 'r')
    fichierIntervenant = csv.reader(fileIntervenant)
    intervenants = []
    NombreIntervenants = 0
    for ligne in fichierIntervenant:
        NombreIntervenants += 1
        #ID de l'intervenant
        id = int(ligne[0])-1
        #compétence de l'intervenant
        if ligne[1] == "LPC":
            competence = COMPETENCE.LanguageDesSignes
        else:
            competence = COMPETENCE.CodageLPC

        # Specialite
        specialite = ligne[2]
        if (ligne[2] == "Menuiserie"):
            specialite = SPECIALITE.Menuiserie
        elif (ligne[2] == "Electricite"):
            specialite = SPECIALITE.Electricite
        elif (ligne[2] == "Mecanique"):
            specialite = SPECIALITE.Mecanique
        elif (ligne[2] == "Jardinage"):
            specialite = SPECIALITE.Jardinage
        else:
            specialite = SPECIALITE.Musique

        # Quota de travail
        quotaTravail = int(ligne[3])
        if quotaTravail == 24:
            quotaTravail = QUOTA_DE_TRAVAIL.TempsPartiel
        else:
            quotaTravail = QUOTA_DE_TRAVAIL.TempsPlein

        intervenants.append(Intervenant(id, specialite, competence, quotaTravail))
    fileIntervenant.close()
    return intervenants, NombreIntervenants


def testPrint():
    missions, nombreMission = lectureMission()[0], lectureMission()[1]
    intervenants, nombreIntervenants = lectureIntervenant()[0], lectureIntervenant()[1]
    for jour in JOUR_DE_LA_SEMAINE:
        for mission in missions[jour]:
            Mission.printMission(mission)
            print(mission.distances[0])
            i = 0
    for intervenant in intervenants:
        Intervenant.printIntervenant(intervenant)


testPrint()