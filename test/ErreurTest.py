# -*- coding: utf-8 -*-
"""
Tests pour les erreurs
"""
import sys
import os

# Ajoute le dossier parent au PATH
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from Erreur import Erreur
from Logger import logger

class ErreurTestTrue(Erreur):
    def __init__(self, manoire):
        super().__init__(manoire)
        logger.info(f"Création de: {self}")
        
    def condition(self):
        logger.info("Vérification si l'erreur est présente et c'est le cas")
        self.conditionExecuter = True
        
    def run(self):
        logger.info("Exécution de la correction")
        return True
        
        
class ErreurTestFalse(Erreur):
    def __init__(self, manoire):
        super().__init__(manoire)
        logger.info(f"Création de: {self}")
        
    def condition(self):
        logger.info("Vérification si l'erreur est présente et ce n'est pas le cas")
        self.conditionExecuter = False
        
    def run(self):
        logger.error("ERREUR: Exécution d'une correction qui ne devrait pas être faite!")
        return True
