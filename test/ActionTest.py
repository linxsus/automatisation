# -*- coding: utf-8 -*-
"""
Tests pour les actions
"""
import sys
import os

# Ajoute le dossier parent au PATH
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from Action import Action
from Logger import logger

class TestActionTrue(Action):
    def __init__(self, manoire, erreursAGerer=None):
        super().__init__(manoire, erreursAGerer)
        logger.info(f"Création de: {self}")
        
    def condition(self):
        logger.info("Vérification si c'est possible")
        self.conditionExecuter = True
        
    def run(self):
        logger.info("Exécution de l'action")
        return True
        
class TestActionFalse(Action):
    def __init__(self, manoire, erreursAGerer=None):
        super().__init__(manoire, erreursAGerer)
        logger.info(f"Création de: {self}")
        
    def condition(self):
        logger.info("Vérification si c'est possible")
        self.conditionExecuter = False
        logger.warning("Ce n'est pas possible")
        
    def run(self):
        logger.error("ERREUR: On exécute une action impossible!")
        return False
