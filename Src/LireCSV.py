import csv
from Mission import Mission
from Constants import *

def lectureMission():
    fileMission = open('../include/Missions.csv')
    fichierMission = csv.reader(fileMission)
    i = 0
    for ligne in fichierMission:
        #id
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


    return Mission(id, jourDeLaSemaine, heureDebut, minuteDebut, heureFin, minuteFin, specialite, competence)

lectureMission().printMission()