# Ce fichier contient les constantes du projet

from enum import Enum

JOUR_DE_LA_SEMAINE = Enum("JOUR_DE_LA_SEMAINE", ["Lundi", "Mardi", "Mercredi", "Jeudi", "Vendredi"])
SPECIALITE = Enum("SPECIALITE", ["Menuiserie", "Electricite", "Mecanique", "Jardinage", "Musique"])
QUOTA_DE_TRAVAIL = Enum("QUOTA_DE_TRAVAIL", ["TempsPlein", "TempsPartiel"])
COMPETENCE = Enum("COMPETENCE", ["LanguageDesSignes", "CodageLPC"])
VITESSE_PAR_HEURE = 50000