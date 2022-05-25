from Intervenant import Intervenant
from Constants import COMPETENCE, SPECIALITE, JOUR_DE_LA_SEMAINE

class Mission:
    def __init__(self, id: int, jour: JOUR_DE_LA_SEMAINE, heureDebut: int, heureFin: int, posX: int, posY: int, competence: COMPETENCE, specialite: SPECIALITE):
        self.id = id
        self.jour = jour
        self.heureDebut = heureDebut
        self.heureFin = heureFin
        self.posX = posX
        self.posY = posY
        self.intervenant = None  
        self.specialite = specialite
        self.competence = competence   
    
  