import csv
from Mission import Mission
from Constants import *





def lectureMission():
    fileMission = open('../include/45-4/Missions.csv', 'r')
    fichierMission = csv.reader(fileMission)
    NombreMission = 0
    missions = {
        JOUR_DE_LA_SEMAINE.Lundi: [],
        JOUR_DE_LA_SEMAINE.Mardi: [],
        JOUR_DE_LA_SEMAINE.Mercredi: [],
        JOUR_DE_LA_SEMAINE.Jeudi: [],
        JOUR_DE_LA_SEMAINE.Vendredi: []
    }
    for ligne in fichierMission:
        #id
        NombreMission += 1
        id = int(ligne[0])-1

        #Jour de la semaine
        if ligne[1] == 1:
            jourDeLaSemaine = JOUR_DE_LA_SEMAINE.Lundi
        elif ligne[1] == 2:
            jourDeLaSemaine = JOUR_DE_LA_SEMAINE.Mardi
        elif ligne[1] == 3:
            jourDeLaSemaine = JOUR_DE_LA_SEMAINE.Mercredi
        elif ligne[1] == 4:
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
        if(ligne[5] == "Menuiserie"):
            specialite = SPECIALITE.Menuiserie
        elif(ligne[5] == "Electricite"):
            specialite = SPECIALITE.Electricite
        elif (ligne[5] == "Mecanique"):
            specialite = SPECIALITE.Mecanique
        elif (ligne[5] == "Jardinage"):
            specialite = SPECIALITE.Jardinage
        else:
            specialite = SPECIALITE.Musique


        missions[jourDeLaSemaine].append(Mission(id, jourDeLaSemaine, heureDebut, minuteDebut, heureFin, minuteFin, specialite, competence))
    fileMission.close()
    return missions, NombreMission

def lectureIntervenant():
    


def testPrint():
    missions, nombreMission = lectureMission()[0], lectureMission()[1]
    for jour in JOUR_DE_LA_SEMAINE:
        for mission in missions[jour]:
            Mission.printMission(mission)
            #print(mission.id)

testPrint()