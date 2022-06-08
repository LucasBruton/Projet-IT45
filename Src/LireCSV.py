import csv
from Mission import Mission
from Constants import *
from Intervenant import Intervenant


# Génère une liste de missions + les distances du centre SESSAD à partir d'un fichier mission csv et un fichier distance csv 
def lectureMission(nomFichierMission, nomFichierDistance):
    fileMission = open(nomFichierMission, 'r')
    fileDistance = open(nomFichierDistance, 'r')
    fichierMission = csv.reader(fileMission)
    fichierDistance = csv.reader(fileDistance)
    distances = []
    missions = []
    
    #Récupère la distance
    for ligne in fichierDistance:
        distanceLigne = []
        for i in range(len(ligne)):
            distanceLigne.append(float(ligne[i]))
        distances.append(distanceLigne)

    for ligne in fichierMission:
        #id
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

        missions.append(Mission(id, jourDeLaSemaine, heureDebut, minuteDebut, heureFin, minuteFin, specialite, competence, distances[id + 1]))
    fileMission.close()
    return missions, distances[0]

# Génère une liste d'intervenant à partir d'un fichier intervenant csv
def lectureIntervenant(nomFichierIntervenant):
    #lecture du fichier Intervenant
    fileIntervenant = open(nomFichierIntervenant, 'r')
    fichierIntervenant = csv.reader(fileIntervenant)
    intervenants = []
    for ligne in fichierIntervenant:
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
    return intervenants
