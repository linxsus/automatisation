# -*- coding: utf-8 -*-
"""
Classe principale du système de manoir
"""
import time
from Logger import logger
from SequenceAction import SequenceActions
from manoire.initManoire import Carte
from Fenetre import init_fenetre
from Bouton import Bouton

class Manoire:
    def __init__(self):
        self.nom_fenetre = ""
        self.max = "max troupe.png"
        self.fin = False
        self.bouton = Bouton()
        self.sequenceActions = SequenceActions()
        self.index = 0
        self.grandActionEnCour = None
        
        # Gestion multi-manoirs
        self.manoireNext = True  # Boolean : True = passer au suivant, False = rester
        self.temps_alloue = 300  # Temps alloué en secondes (5 min par défaut)
        self.heure_debut = None  # Timestamp du début d'exécution
        
        # Fonction déportée
        self.emplacementCarte = Carte
    
    def __repr__(self):
        return f"<Manoire {self.nom_fenetre} fin={self.fin}>"
    
    def reset(self):
        """Réinitialise le manoir"""
        logger.info("Réinitialisation du manoir")
        self.sequenceActions.raz()
        self.index = 0
    
    def run(self):
        """
        Exécute l'action en cours ou en choisit une nouvelle
        """
        if self.grandActionEnCour is not None:
            self.executeGrandeAction()
    
    def activeFenetre(self):
        """Active la fenêtre du jeu et marque fin=True si non trouvée"""
        init_fenetre(self.nom_fenetre, manoire=self)
    
    def executeGrandeAction(self):
        """Exécute une grande action avec gestion du cycle de vie"""
        if self.grandActionEnCour is None:
            return
        
        # Initialisation si nécessaire
        if hasattr(self.grandActionEnCour, 'isInit'):
            if not self.grandActionEnCour.isInit():
                self.grandActionEnCour.init()
        
        # Vérifier si possible
        if hasattr(self.grandActionEnCour, 'isPossible'):
            if not self.grandActionEnCour.isPossible():
                logger.warning("Grande action impossible à exécuter")
                return
        
        # Exécuter
        self.grandActionEnCour.execute()
        
        # Vérifier la fin
        if hasattr(self.grandActionEnCour, 'testEnd'):
            if self.grandActionEnCour.testEnd():
                logger.info("Grande action terminée")
                self.grandActionEnCour = None
